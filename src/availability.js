// Deterministic booking rules, reused from the Smart Campus checkAvailability engine
// (touching endpoints are allowed, so the overlap test uses strict inequalities).
import { validateInput, formatTime } from './validation.js';

export function overlaps(a, b) {
  return a.start < b.end && b.start < a.end;
}

export function checkAvailability(request, ctx) {
  const v = validateInput(request, ctx);
  if (!v.ok) return { available: false, code: v.code, title: 'Invalid input', message: v.message };

  if (ctx.blocked) {
    return { available: false, code: 'BLOCKED', title: 'Unavailable',
      message: `${ctx.roomName} is currently blocked and unavailable for booking.` };
  }

  const hit = ctx.bookings.find((b) => overlaps({ start: v.start, end: v.end }, b));
  if (hit) {
    return { available: false, code: 'OVERLAP', title: 'Unavailable',
      message: `Overlaps an existing booking (${formatTime(hit.start)}–${formatTime(hit.end)} by ${hit.bookedBy}).` };
  }

  return { available: true, code: 'AVAILABLE', title: 'Available',
    message: `${ctx.roomName} is free from ${formatTime(v.start)} to ${formatTime(v.end)}. Existing bookings are unchanged.` };
}
