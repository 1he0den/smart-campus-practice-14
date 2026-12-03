import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { JSDOM } from 'jsdom';
import { checkAvailability } from '../src/availability.js';
import { CONFIG, BOOKINGS } from '../src/data.js';
import { mount } from '../src/ui.js';

const context = { ...CONFIG, blocked: false, bookings: BOOKINGS };

test('D1 rules: 121 minutes gives explicit upper-limit feedback (#1, #2)', () => {
  assert.deepEqual(
    checkAvailability({ startText: '11:30', durationText: '121' }, context),
    { available: false, code: 'INVALID_DURATION', title: 'Invalid input',
      message: 'Booking duration must not exceed 120 minutes.' },
  );
});

test('D2 UI: 121-minute feedback is visible and resets after correction (#2)', () => {
  const dom = new JSDOM(readFileSync(new URL('../index.html', import.meta.url), 'utf8'));
  try {
    const doc = dom.window.document;
    mount(doc);
    const rowsBefore = doc.getElementById('bookings-body').textContent;
    const duration = doc.getElementById('duration');
    duration.value = '121';
    doc.getElementById('check').click();
    const result = doc.getElementById('result');
    assert.equal(result.textContent, 'Invalid input: Booking duration must not exceed 120 minutes.');
    assert.equal(result.dataset.code, 'INVALID_DURATION');
    assert.ok(result.classList.contains('warn'));
    duration.value = '60';
    duration.dispatchEvent(new dom.window.Event('input', { bubbles: true }));
    assert.equal(result.dataset.code, '');
    doc.getElementById('check').click();
    assert.equal(result.dataset.code, 'AVAILABLE');
    assert.equal(doc.getElementById('bookings-body').textContent, rowsBefore);
  } finally {
    dom.window.close();
  }
});

test('D3 rules: upper-limit feedback follows the configured maximum', () => {
  const result = checkAvailability(
    { startText: '11:30', durationText: '61' }, { ...context, maxMinutes: 60 },
  );
  assert.equal(result.available, false);
  assert.equal(result.code, 'INVALID_DURATION');
  assert.equal(result.message, 'Booking duration must not exceed 60 minutes.');
});

test('D4 rules: other invalid durations retain the original feedback', () => {
  for (const durationText of ['0', '-1', '', '60abc', '120.5']) {
    const result = checkAvailability({ startText: '11:30', durationText }, context);
    assert.equal(result.available, false, durationText);
    assert.equal(result.code, 'INVALID_DURATION', durationText);
    assert.equal(result.message, 'Duration must be a whole number from 1 to 120 minutes.', durationText);
  }
});
