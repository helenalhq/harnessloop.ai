// Calendar labels at the terminal, never instants in the visitor's time zone.
export const releases = ['carrier', 'customs', 'terminal'];
export const DAY = 86400000;

export function calendarDate(value) {
  if (!/^[1-9]\d{3}-\d\d-\d\d$/.test(value)) return null;
  const ms = Date.parse(value + 'T00:00:00Z');
  return Number.isFinite(ms) && new Date(ms).toISOString().slice(0, 10) === value ? ms : null;
}

// Both the standalone checker and the morning brief edit one container at a time.
export function updateField(record, key, value) {
  if (record[key] === value) return record;
  if (key === 'pickup') record.slot = 'unknown';
  if (key === 'original' || key === 'notice') record.source = 'unknown';
  record[key] = value;
  return record;
}

export function review(record) {
  const day = calendarDate(record.review);
  const pickup = calendarDate(record.pickup);
  const original = calendarDate(record.original);
  const notice = calendarDate(record.notice);
  const conflict = original !== null && notice !== null && original !== notice;
  // A later date must never silently replace a prior deadline.
  const confirmed = record.source === 'original' ? original :
    record.source === 'notice' ? notice : null;
  const unconfirmedPast = confirmed === null && day !== null &&
    [original, notice].some(date => date !== null && date < day);
  const blocked = releases.filter(k => record[k] === 'hold');
  const missing = releases.filter(k => record[k] !== 'clear' && record[k] !== 'hold');
  const days = confirmed !== null && day !== null ? (confirmed - day) / DAY : null;
  const gap = confirmed !== null && pickup !== null ? (confirmed - pickup) / DAY : null;
  const pastPickup = day !== null && pickup !== null && pickup < day;
  const pendingSlot = !['booked','exempt'].includes(record.slot);
  const expired = days !== null && days < 0;
  const late = gap !== null && gap < 0;
  const unresolved = confirmed === null || day === null || pickup === null ||
    pastPickup || missing.length > 0 || pendingSlot;
  const state = blocked.length ? 'hold' : expired ? 'expired' : late ? 'late' :
    unresolved ? 'incomplete' : days === 0 || gap === 0 ? 'cutoff' : 'review';
  return {state, blocked, missing, conflict, confirmed, days, gap, pastPickup, pendingSlot, unconfirmedPast};
}
