"""Capture actual public GitHub pages and raw local logs; never create mock pages."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[2]
base = 'https://github.com/1he0den/smart-campus-practice-14'
targets = [
    ('github-repository.png', base, False),
    ('github-baseline-commit.png', base + '/commit/d6d5994970248bbf9241dd5f509132b750922ee0', False),
    ('github-issue-1.png', base + '/issues/1', False),
    ('github-issue-2.png', base + '/issues/2', False),
    ('github-issue-list.png', base + '/issues?q=is%3Aissue', False),
    ('github-feature-branch.png', base + '/tree/fix/duration-feedback', False),
    ('github-pull-request.png', base + '/pull/3', False),
    ('github-code-diff.png', base + '/pull/3/files', False),
    ('github-merge-status.png', base + '/pull/3', False),
    ('github-documentation-pr.png', base + '/pull/4', False),
    ('github-final-history.png', base + '/commits/docs/practice14-submission/', False),
    ('ai-review-log.png', base + '/blob/docs/practice14-submission/docs/ai-review-log.md', False),
    ('baseline-test-log.png', 'http://127.0.0.1:8080/evidence/logs/baseline-tests.txt', True),
    ('final-test-log.png', 'http://127.0.0.1:8080/evidence/logs/submission-tests.txt', True),
]
results = []
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 1050}, device_scale_factor=1)
    for filename, url, bottom in targets:
        try:
            response = page.goto(url, wait_until='domcontentloaded', timeout=45000)
            if response is None or response.status >= 400:
                raise RuntimeError(f'HTTP {response.status if response else "no response"}')
            page.wait_for_timeout(1200)
            if bottom:
                page.evaluate('window.scrollTo(0, document.body.scrollHeight)')
            elif filename == 'github-merge-status.png':
                badge = page.get_by_text('merged commit', exact=False).first
                if badge.count():
                    badge.scroll_into_view_if_needed()
            page.screenshot(path=str(root / 'evidence/screenshots' / filename), full_page=False)
            record = {'file': filename, 'url': page.url, 'http_status': response.status, 'title': page.title(), 'status': 'captured'}
        except Exception as error:
            record = {'file': filename, 'url': url, 'status': 'unavailable', 'reason': str(error)}
        results.append(record)
        print(json.dumps(record), flush=True)
    browser.close()
(root / 'evidence/logs/screenshot-capture.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
lines = ['# Screenshot inventory', '', 'These are genuine application and page captures. No GitHub or terminal mockups were generated.', '', '| Screenshot | Status | Source |', '|---|---|---|']
for record in results:
    lines.append(f'| [{record["file"]}](../evidence/screenshots/{record["file"]}) | {record["status"]} | {record["url"]} |')
for path in sorted((root / 'evidence/screenshots').glob('*.png')):
    if path.name not in [r['file'] for r in results]:
        lines.append(f'| [{path.name}](../evidence/screenshots/{path.name}) | captured | Real local application; see browser-before.json / browser-after.json |')
lines.extend(['', 'Human review conversation/approval: unavailable at inspection; no such screenshot was fabricated.', '', 'Raw test log screenshots show browser-rendered output files, not a terminal window. The complete raw output is retained in evidence/logs/.'])
(root / 'docs/screenshot-inventory.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
