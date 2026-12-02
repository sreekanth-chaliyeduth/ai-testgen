"""Open the published listing once and save page evidence for Step 0."""

import json
import pathlib

from playwright.sync_api import sync_playwright

URL = "<assistant-site>/property-search/<listing-address>/"  # masked for publication
FINDINGS = pathlib.Path("findings")
TMP = pathlib.Path("tmp")

FIELDS = {
    "unit_size": ["Unit Size", "Available Size", "Suite Size"],
    "building_size": ["Building Size", "Total Building Size"],
    "clear_height": ["Clear Height"],
    "dock_doors": ["Dock Doors", "Loading Docks", "Docks"],
    "drive_in_doors": ["Drive-In Doors", "Drive In Doors", "Drive-Ins"],
    "rent_or_price": ["Rent", "Price", "Rate", "Lease Rate"],
}


def find_value(lines, labels):
    for index, line in enumerate(lines):
        text = line.strip()
        for label in labels:
            if text.lower().startswith(label.lower()):
                remainder = text[len(label):].strip(" :\t")
                if remainder:
                    return remainder
                if index + 1 < len(lines):
                    return lines[index + 1].strip()
    return None


def main():
    FINDINGS.mkdir(exist_ok=True)
    TMP.mkdir(exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 1000})
        response = page.goto(URL, wait_until="networkidle", timeout=90000)
        page.wait_for_timeout(3000)
        page.screenshot(path=str(FINDINGS / "golden-page.png"), full_page=True)
        body_text = page.inner_text("body")
        (TMP / "golden-page.txt").write_text(body_text, encoding="utf-8")

        lines = [line for line in body_text.splitlines() if line.strip()]
        golden = {
            "url": URL,
            "http_status": response.status if response else None,
            "title": page.title(),
            "unit_size": find_value(lines, FIELDS["unit_size"]),
            "building_size": find_value(lines, FIELDS["building_size"]),
            "clear_height": find_value(lines, FIELDS["clear_height"]),
            "dock_doors": find_value(lines, FIELDS["dock_doors"]),
            "drive_in_doors": find_value(lines, FIELDS["drive_in_doors"]),
            "rent_or_price_published": bool(
                find_value(lines, FIELDS["rent_or_price"])
            ),
            "price_text_found": find_value(lines, FIELDS["rent_or_price"]),
            "captured_at": page.evaluate("new Date().toISOString()"),
        }
        (FINDINGS / "golden.json").write_text(
            json.dumps(golden, indent=2) + "\n", encoding="utf-8"
        )
        print(json.dumps(golden, indent=2))
        print("\n--- PAGE TEXT ---\n")
        print(body_text)
        browser.close()


if __name__ == "__main__":
    main()
