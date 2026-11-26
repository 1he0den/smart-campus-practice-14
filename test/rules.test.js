import test from 'node:test';
import assert from 'node:assert/strict';
import { checkAvailability } from '../src/availability.js';
import { CONFIG, BOOKINGS } from '../src/data.js';
import { CASES } from './cases.js';

for (const c of CASES) {
  test(`${c.id} rules: ${c.note}`, () => {
    const r = checkAvailability(
      { startText: c.start, durationText: c.duration },
      { ...CONFIG, blocked: c.blocked, bookings: BOOKINGS },
    );
    assert.equal(r.available, c.available);
    assert.equal(r.code, c.code);
    assert.ok(r.message.length > 0);
  });
}

test('T8 rules: booking data unchanged after all checks', () => {
  const before = JSON.stringify(BOOKINGS);
  for (const c of CASES) {
    checkAvailability({ startText: c.start, durationText: c.duration }, { ...CONFIG, blocked: c.blocked, bookings: BOOKINGS });
  }
  assert.equal(JSON.stringify(BOOKINGS), before);
  assert.ok(Object.isFrozen(BOOKINGS) && BOOKINGS.every(Object.isFrozen));
});
