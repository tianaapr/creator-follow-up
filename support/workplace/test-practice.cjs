const fs = require('node:fs'), vm = require('node:vm'), assert = require('node:assert/strict');
const page = fs.readFileSync(__dirname + '/practice.html','utf8');
const code = page.split('<script>')[1].split('</script>')[0];
const el = () => ({children:[],textContent:'',append(b){this.children.push(b)},replaceChildren(){this.children=[]},focus(){}});
const nodes = Object.fromEntries([...page.matchAll(/id="([^"]+)"/g)].map(m=>[m[1],el()]));
const progress = el();
let tick, now=0;
const ctx = vm.createContext({
 document:{getElementById:id=>nodes[id],createElement:el,querySelector:()=>progress},
 Date:{now:()=>now},setInterval(fn){tick=fn;return 1},clearInterval(){tick=null}
});
vm.runInContext(code,ctx);
const key=[1,0,2,1,0,2,1,2,0,1,2,0];
assert.equal(progress.value,0);
nodes.timer.onclick();now=46000;tick();
assert.match(nodes.timer.textContent,/Time up/);
for (const delta of [0,1,2]) {
 nodes.reset.onclick();
 assert.equal(progress.value,0);
 for(let i=0;i<key.length;i++){
  const choices=nodes.answers.children;
  assert.equal(choices.length,3);
  choices[(key[i]+delta)%3].onclick();
  assert.ok(choices.every(c=>c.disabled));
  assert.equal(choices[key[i]].className,'good');
  assert.equal(progress.value,i+1);
  assert.ok(nodes.why.textContent.length>20);
  choices[key[i]].onclick();
  nodes.next.onclick();
 }
 assert.equal(nodes.case.textContent,(delta===0?12:0)+' of 12 correct');
 assert.equal(nodes.next.hidden,true);
}
console.log('All 36 choices, timer expiry, scoring, double answers and reset passed in a DOM stub');
