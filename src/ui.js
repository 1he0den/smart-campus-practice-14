// Presentation layer. Text is always written with textContent, never innerHTML (XSS-safe).
import { checkAvailability } from './availability.js';
import { formatTime } from './validation.js';
import { CONFIG, BOOKINGS } from './data.js';

export function mount(doc, deps = {}) {
  const config = deps.config ?? CONFIG;
  const bookings = deps.bookings ?? BOOKINGS;
  const $ = (id) => doc.getElementById(id);
  const startEl = $('start');
  const durationEl = $('duration');
  const blockedEl = $('blocked');
  const checkEl = $('check');
  const resultEl = $('result');
  const tbody = $('bookings-body');

  for (const b of bookings) {
    const tr = doc.createElement('tr');
    for (const text of [formatTime(b.start), formatTime(b.end), b.bookedBy]) {
      const td = doc.createElement('td');
      td.textContent = text;
      tr.appendChild(td);
    }
    tbody.appendChild(tr);
  }

  const reset = () => {
    resultEl.textContent = 'Enter a start time and duration, then press Check.';
    resultEl.dataset.code = '';
    resultEl.className = 'result';
  };

  const show = (r) => {
    resultEl.textContent = `${r.title}: ${r.message}`;
    resultEl.dataset.code = r.code;
    resultEl.className = 'result ' + (r.available ? 'ok' : r.title === 'Invalid input' ? 'warn' : 'bad');
  };

  checkEl.addEventListener('click', () => {
    show(checkAvailability(
      { startText: startEl.value, durationText: durationEl.value },
      { ...config, blocked: blockedEl.checked, bookings },
    ));
  });
  for (const el of [startEl, durationEl, blockedEl]) el.addEventListener('input', reset);
  reset();
}
