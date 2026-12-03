import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

p = argparse.ArgumentParser()
p.add_argument('stage')
a = p.parse_args()
root = Path(__file__).resolve().parents[2]
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome', headless=True)
    page = browser.new_page(viewport={'width': 1280, 'height': 850}, device_scale_factor=1)
    page.goto('http://127.0.0.1:8080', wait_until='networkidle')
    page.locator('#duration').fill('121')
    page.locator('#check').click()
    result = {'stage': a.stage, 'url': page.url, 'visible_text': page.locator('#result').inner_text(), 'code': page.locator('#result').get_attribute('data-code')}
    expected = 'Invalid input: ' + ('Duration must be a whole number from 1 to 120 minutes.' if a.stage == 'before' else 'Booking duration must not exceed 120 minutes.')
    assert result['visible_text'] == expected, result
    page.screenshot(path=str(root / f'evidence/screenshots/validation-{a.stage}-desktop.png'), full_page=True)
    page.set_viewport_size({'width': 375, 'height': 812})
    page.screenshot(path=str(root / f'evidence/screenshots/validation-{a.stage}-mobile.png'), full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert page.locator('#check').is_visible() and page.locator('#result').is_visible()
    result['mobile_no_horizontal_overflow'] = True
    if a.stage == 'after':
        page.set_viewport_size({'width': 1280, 'height': 850})
        page.locator('#duration').fill('120')
        page.locator('#start').fill('11:00')
        page.locator('#check').click()
        assert page.locator('#result').get_attribute('data-code') == 'AVAILABLE'
        assert page.locator('#bookings-body tr').count() == 2
        page.screenshot(path=str(root / 'evidence/screenshots/running-application.png'), full_page=True)
        result['adjacent_120_minutes'] = page.locator('#result').inner_text()
    (root / f'evidence/logs/browser-{a.stage}.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result))
    browser.close()
