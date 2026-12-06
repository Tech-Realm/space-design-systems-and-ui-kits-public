#!/usr/bin/env python3
"""Check a single-file UI template in headless Chromium (Python Playwright).

usage: ui_check.py <index.html> <flow.json> [--shots DIR]
At 390 px and 1280 px: page loads, no console errors, no horizontal scroll, every form control has a label.
Core flow (1280 px): add a record from flow.json "fill" -> it appears in the list/board -> (board) move it one stage ->
KPIs match flow.json "kpis_after" -> Export CSV downloads a file that holds the new record. Prints UI OK.
MIT, our own code.
"""
import csv
import io
import json
import os
import sys

from playwright.sync_api import sync_playwright


def fail(msg):
    sys.exit("UI FAIL: " + msg)


def main(a):
    page_p, flow = os.path.abspath(a[0]), json.load(open(a[1]))
    shots = a[a.index("--shots") + 1] if "--shots" in a else None
    url = "file://" + page_p
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w in (390, 1280):
            pg = b.new_page(viewport={"width": w, "height": 900}, accept_downloads=True)
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(url)
            if errs:
                fail("console errors at %dpx: %s" % (w, errs[:3]))
            sw = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            if sw > 1:
                fail("horizontal scroll %dpx at %dpx" % (sw, w))
            unlabeled = pg.evaluate("[...document.querySelectorAll('input,select')].filter(e=>!e.closest('label')&&!e.getAttribute('aria-label')).length")
            if unlabeled:
                fail("%d form control(s) without a label" % unlabeled)
            if shots:
                os.makedirs(shots, exist_ok=True)
                pg.screenshot(path=os.path.join(shots, "w%d.png" % w), full_page=True)
            if w != 1280:
                pg.close()
                continue
            sel = "[data-id]"
            before = pg.locator(sel).count()
            for k, v in flow["fill"].items():
                el = pg.locator("[name='%s']" % k)
                if el.evaluate("e=>e.tagName") == "SELECT":
                    el.select_option(str(v))
                else:
                    el.fill(str(v))
            pg.locator("#add button[type=submit]").click()
            after = pg.locator(sel).count()
            if after != before + 1:
                fail("add: %d -> %d records" % (before, after))
            title = str(flow["fill"][flow["title_field"]])
            if not pg.get_by_text(title, exact=False).count():
                fail("new record %r not visible" % title)
            if flow.get("move_to"):
                pg.locator("[data-id]").filter(has_text=title).locator("button[data-move]").click()
                col = pg.locator("[data-stage='%s']" % flow["move_to"])
                if not col.get_by_text(title).count():
                    fail("record not in stage %s after move" % flow["move_to"])
            for kid, want in (flow.get("kpis_after") or {}).items():
                got = pg.locator("[data-kpi='%s'] b" % kid).inner_text().strip()
                if got != str(want):
                    fail("kpi %s = %r, expected %r" % (kid, got, want))
            with pg.expect_download() as dl:
                pg.locator("#export").click()
            data = open(dl.value.path(), encoding="utf-8").read()
            rows = list(csv.DictReader(io.StringIO(data)))
            if len(rows) != after:
                fail("export has %d rows, page has %d" % (len(rows), after))
            if not any(title in r.values() for r in rows):
                fail("export lacks the new record")
            pg.close()
        b.close()
    print("UI OK (390/1280 px, add, %sexport %d rows)" % ("move, " if flow.get("move_to") else "", after))


if __name__ == "__main__":
    main(sys.argv[1:])
