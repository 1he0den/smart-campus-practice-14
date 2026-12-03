// Validation layer: turns raw text into numbers or a clear error. No booking rules here.
const TIME_PATTERN = /^([01]\d|2[0-3]):([0-5]\d)$/;

export function parseTime(text) {
  const m = TIME_PATTERN.exec(String(text ?? '').trim());
  return m ? Number(m[1]) * 60 + Number(m[2]) : null;
}

export function parseDuration(text) {
  const raw = String(text ?? '').trim();
  return /^\d+$/.test(raw) ? Number(raw) : null;
}

export function formatTime(minutes) {
  const pad = (n) => String(n).padStart(2, '0');
  return `${pad(Math.floor(minutes / 60))}:${pad(minutes % 60)}`;
}

const fail = (code, message) => ({ ok: false, code, message });

export function validateInput({ startText, durationText }, { now, maxMinutes, dayMinutes }) {
  const start = parseTime(startText);
  if (start === null) return fail('INVALID_START', 'Enter the start time as HH:MM (for example 11:30).');
  const duration = parseDuration(durationText);
  if (duration === null || duration < 1) {
    return fail('INVALID_DURATION', `Duration must be a whole number from 1 to ${maxMinutes} minutes.`);
  }
  if (duration > maxMinutes) {
    return fail('INVALID_DURATION', `Booking duration must not exceed ${maxMinutes} minutes.`);
  }
  if (start <= now) {
    return fail('PAST_START', `Start time must be after the current time (${formatTime(now)}).`);
  }
  if (start + duration > dayMinutes) return fail('INVALID_DURATION', 'The booking must end by 24:00.');
  return { ok: true, start, duration, end: start + duration };
}
