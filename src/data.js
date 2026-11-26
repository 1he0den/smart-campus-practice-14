// Fictional campus data only. Frozen so that no check can change it (AC5).
function deepFreeze(value) {
  Object.values(value).forEach((v) => typeof v === 'object' && v !== null && deepFreeze(v));
  return Object.freeze(value);
}

export const CONFIG = Object.freeze({
  now: 540, // campus clock fixed at 09:00
  maxMinutes: 120,
  dayMinutes: 1440,
  roomName: 'Lab B204',
});

export const BOOKINGS = deepFreeze([
  { start: 600, end: 660, bookedBy: 'Robotics Team' },
  { start: 780, end: 840, bookedBy: 'Physics Lab' },
]);
