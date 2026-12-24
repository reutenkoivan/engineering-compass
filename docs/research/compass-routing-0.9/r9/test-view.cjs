const fs=require("fs"), vm=require("vm"),assert=require("assert");
const html=fs.readFileSync("budget.html","utf8"), code=html.split("<script>")[1].split("</script>")[0], el={};
for(const m of html.matchAll(/ id="(\w+)"/g))el[m[1]]={value:0};
vm.runInNewContext(code,{document:{getElementById:id=>el[id]}});
for(let w=-60;w<=60;w+=1) for(const m of [-60,-1,0,1,2,60]){
 el.w.value=w;el.m.value=m;el.w.oninput();
 const numbers = [...el.table.innerHTML.replace(/[\u00A0\u202F\s]/g,"").matchAll(/<tdclass="num">(-?\d+)<\/td>/g)].map(m=>Number(m[1]));
 assert.deepEqual(numbers,[5-3*(w+m),4387-3*(w+m),14957-13*w-9*m]);assert.equal(el.table.innerHTML.includes('Дефіцит'),w+m>=2)
}
el.reset.onclick();assert.equal(el.w.value,0);assert.equal(el.m.value,0);
console.log('726 scenarios, threshold and reset verified');
