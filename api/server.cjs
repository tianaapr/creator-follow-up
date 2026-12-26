'use strict';
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');

// The two committed fixtures use plain values without quoted fields.
function fixture(name) {
  const file = path.join(__dirname, '../booking/evidence', name + '.csv');
  const [keys, ...rows] = fs.readFileSync(file, 'utf8').trim().split(/\r?\n/).map(r => r.split(','));
  return rows.map(row => {
    if (keys.length !== row.length || row.some(v => v.includes('"'))) throw Error('Check fixture');
    return Object.fromEntries(keys.map((key, i) => [key, row[i]]));
  });
}

function lab() {
  const bookings = fixture('bookings');
  const original = fixture('calendar');
  let events = original.slice();
  const get = id => events.filter(e => e.booking_id === id);
  function problem(b) {
    const rows = get(b.booking_id);
    if (b.status !== 'confirmed') return rows.length ? 'stale' : null;
    if (!rows.length) return 'missing';
    if (rows.length > 1) return 'duplicate';
    return rows[0].starts_at === b.starts_at ? null : 'wrong_time';
  }
  function audit() {
    const issues = bookings.map(b => ({id:b.booking_id, reason:problem(b)})).filter(i => i.reason);
    const orphans = events.filter(e => !bookings.some(b => b.booking_id === e.booking_id));
    return {bookings:bookings.length, confirmed:bookings.filter(b => b.status === 'confirmed').length,
      events:events.length, issues, orphans:orphans.length, release:'HOLD'};
  }
  return (method, url) => {
    if (url === '/reset' && method === 'POST') {
      events = original.slice();
      return [200, audit()];
    }
    if (url === '/audit' && method === 'GET') return [200, audit()];
    const match = /^\/bookings\/(B\d{3})(\/sync)?$/.exec(url);
    if (!match) return [400, {error:'invalid_path'}];
    const [, id, sync] = match;
    if (method !== (sync ? 'PUT' : 'GET')) return [405, {error:'method_not_allowed'}];
    const b = bookings.find(row => row.booking_id === id);
    if (!b) return [404, {error:'unknown_booking'}];
    const changed = Boolean(sync && problem(b));
    if (changed) {
      // The fixture's first event is the original. Retain its ID across moves and retries.
      const event_id = get(id)[0]?.event_id ?? 'E' + id.slice(1);
      events = events.filter(e => e.booking_id !== id);
      if (b.status === 'confirmed') events.push({event_id, booking_id:id, starts_at:b.starts_at});
    }
    return [200, {id, status:b.status, changed, events:get(id), issue:problem(b)}];
  };
}

module.exports = lab;
if (require.main === module) {
  const run = lab();
  http.createServer((req,res) => {
    const [code, data] = run(req.method, req.url);
    res.writeHead(code, {'Content-Type':'application/json', 'Cache-Control':'no-store'});
    res.end(JSON.stringify(data));
  }).listen(4317, '127.0.0.1', () => console.log('Fictional booking lab ready'));
}
