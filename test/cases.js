// The eight shared acceptance tests (T1-T8), two security inputs (S1, S2) and three boundary cases (B1-B3).
export const CASES = [
  { id: 'T1', start: '11:30', duration: '60',  blocked: false, available: true,  code: 'AVAILABLE',        note: 'valid free interval' },
  { id: 'T2', start: '10:30', duration: '60',  blocked: false, available: false, code: 'OVERLAP',          note: 'overlap with Robotics Team 10:00-11:00' },
  { id: 'T3', start: '11:30', duration: '60',  blocked: true,  available: false, code: 'BLOCKED',          note: 'blocked room' },
  { id: 'T4', start: '11:30', duration: '0',   blocked: false, available: false, code: 'INVALID_DURATION', note: 'duration = 0' },
  { id: 'T5', start: '11:30', duration: '121', blocked: false, available: false, code: 'INVALID_DURATION', note: 'duration = 121' },
  { id: 'T6', start: '08:00', duration: '60',  blocked: false, available: false, code: 'PAST_START',       note: 'past start time' },
  { id: 'T7', start: '11:00', duration: '120', blocked: false, available: true,  code: 'AVAILABLE',        note: 'adjacent to 10-11 and 13-14' },
  { id: 'S1', start: '<script>alert(1)</script>', duration: '120', blocked: false, available: false, code: 'INVALID_START',    note: 'script text as start time' },
  { id: 'S2', start: '11:30', duration: '60abc', blocked: false, available: false, code: 'INVALID_DURATION', note: 'non-numeric duration' },
  { id: 'B1', start: '09:00', duration: '60', blocked: false, available: false, code: 'PAST_START', note: 'boundary: start equals current time' },
  { id: 'B2', start: '23:30', duration: '30', blocked: false, available: true, code: 'AVAILABLE', note: 'boundary: ends exactly at 24:00' },
  { id: 'B3', start: '23:30', duration: '31', blocked: false, available: false, code: 'INVALID_DURATION', note: 'boundary: ends after 24:00' },
];
