'use strict';
// Independent checks on all IDs. The separate Newman run exercises actual HTTP.
const assert = require('node:assert/strict');
const run = require('./server.cjs')();
const audit = () => run('GET','/audit')[1];
const original = audit();
assert.equal(original.issues.length, 5);
for (let pass=0;pass<2;pass++) {
  let modified = 0;
  for (let n=24;n>0;n--) {
    const url='/bookings/B'+String(n).padStart(3,'0');
    const [code, row] = run('PUT',url+'/sync');
    assert.equal(code,200);
    modified += Number(row.changed);
    assert.equal(row.issue,null);
    assert.equal(row.events.length, Number(row.status==='confirmed'));
    assert.deepEqual(run('GET',url)[1].events,row.events);
  }
  assert.equal(modified, pass ? 0 : 5);
  assert.deepEqual(audit(),{...original,issues:[]});
}
assert.deepEqual(run('POST','/reset')[1],original);
console.log('PASS 24 IDs, 5 repairs, 24 no-op retries, rollback');
