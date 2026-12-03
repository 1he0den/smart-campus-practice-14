import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { checkAvailability } from '../../src/availability.js';
import { CONFIG, BOOKINGS } from '../../src/data.js';

const baseline = 'd6d5994970248bbf9241dd5f509132b750922ee0';
const original = (file) => execFileSync('git', ['show', `${baseline}:${file}`], { encoding: 'utf8' });
const uri = (text) => `data:text/javascript;base64,${Buffer.from(text).toString('base64')}`;
const validation = uri(original('src/validation.js'));
const previous = await import(uri(original('src/availability.js').replace("'./validation.js'", JSON.stringify(validation))));
const before = JSON.stringify(BOOKINGS);
let count = 0;
for (const startText of ['00:00', '08:00', '09:00', '09:01', '10:30', '11:00', '11:30', '13:00', '23:30', '23:59', '24:00', '<script>alert(1)</script>']) {
  for (const durationText of ['0', '1', '30', '60', '119', '120', '121', '999', '', '-1', '60abc', '120.5']) {
    for (const blocked of [false, true]) {
      const request = { startText, durationText };
      const context = { ...CONFIG, blocked, bookings: BOOKINGS };
      const old = previous.checkAvailability(request, context);
      const current = checkAvailability(request, context);
      assert.deepEqual(
        { available: current.available, code: current.code, title: current.title },
        { available: old.available, code: old.code, title: old.title },
      );
      if (current.message !== old.message) {
        assert.equal(old.message, 'Duration must be a whole number from 1 to 120 minutes.');
        assert.equal(current.message, 'Booking duration must not exceed 120 minutes.');
        assert.ok(['121', '999'].includes(durationText));
      }
      count++;
    }
  }
}
assert.equal(JSON.stringify(BOOKINGS), before);
assert.ok(Object.isFrozen(BOOKINGS) && BOOKINGS.every(Object.isFrozen));
const protectedFiles = ['src/data.js', 'src/availability.js', 'src/ui.js', 'src/main.js', 'index.html', 'package.json', 'package-lock.json', 'test/cases.js', 'test/rules.test.js', 'test/ui.test.js'];
execFileSync('git', ['diff', '--exit-code', baseline, '--', ...protectedFiles]);
console.log(JSON.stringify({ baseline, comparedRequests: count, decisionsUnchanged: true, dataUnchanged: true, protectedFilesUnchanged: protectedFiles, status: 'PASS' }, null, 2));
