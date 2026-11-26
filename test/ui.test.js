import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { JSDOM } from 'jsdom';
import { mount } from '../src/ui.js';
import { BOOKINGS } from '../src/data.js';
import { CASES } from './cases.js';

const html = readFileSync(new URL('../index.html', import.meta.url), 'utf8');

function page() {
  const dom = new JSDOM(html);
  const doc = dom.window.document;
  mount(doc);
  return { doc, win: dom.window };
}
function run(doc, c) {
  doc.getElementById('start').value = c.start;
  doc.getElementById('duration').value = c.duration;
  doc.getElementById('blocked').checked = c.blocked;
  doc.getElementById('check').click();
  return doc.getElementById('result');
}

for (const c of CASES) {
  test(`${c.id} UI: ${c.note}`, () => {
    const { doc } = page();
    const result = run(doc, c);
    assert.equal(result.dataset.code, c.code);
    const expectedClass = c.available ? 'ok' : c.code.startsWith('INVALID') || c.code === 'PAST_START' ? 'warn' : 'bad';
    assert.ok(result.className.includes(expectedClass));
    assert.ok(result.textContent.length > 10);
  });
}

test('T8 UI: bookings table unchanged after all checks', () => {
  const { doc } = page();
  const rowsText = () => [...doc.querySelectorAll('#bookings-body tr')].map((tr) => tr.textContent).join('|');
  const before = rowsText();
  for (const c of CASES) run(doc, c);
  assert.equal(rowsText(), before);
  assert.equal(doc.querySelectorAll('#bookings-body tr').length, BOOKINGS.length);
});

test('S1 UI: script text is not injected as markup', () => {
  const { doc } = page();
  run(doc, CASES.find((c) => c.id === 'S1'));
  assert.equal(doc.querySelectorAll('#result script, #result img').length, 0);
  assert.equal(doc.querySelectorAll('script[src]').length, 1); // only the module entry from index.html
});

test('Result resets when an input changes (no stale decision)', () => {
  const { doc, win } = page();
  run(doc, CASES[0]);
  doc.getElementById('duration').dispatchEvent(new win.Event('input', { bubbles: true }));
  assert.equal(doc.getElementById('result').dataset.code, '');
});
