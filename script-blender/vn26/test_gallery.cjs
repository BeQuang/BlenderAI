const {chromium}=require('playwright-core'),path=require('path'),{pathToFileURL}=require('url'),assert=require('assert')
;(async()=>{
const b=await chromium.launch({channel:'msedge',headless:true})
try{
const p=await b.newPage(),errors=[]
p.on('pageerror',e=>errors.push(String(e)))
p.on('console',e=>{if(e.type()==='error')errors.push(e.text())})
await p.goto(pathToFileURL(path.resolve(__dirname,'../../trang-xem/viet-nam-26/index.html')).href)
const count=await p.locator('#cards button').count()
assert.equal(count,235)
for(const q of ['nha ruong','bo vang','truong thpt','thap rua','tau cau muc','dieu duong']){
 await p.fill('#query',q)
 await p.locator('#cards button').first().click()
 await p.waitForFunction(()=>document.getElementById('status').textContent.includes('tam giác'),null,{timeout:6000})
 await p.click('#night');await p.click('#collision')
 await p.click('#far')
 await p.waitForFunction(()=>document.getElementById('status').textContent.includes('tam giác'),null,{timeout:6000})
 console.log(q,await p.textContent('#status'))
 await p.click('#close')
}
assert.deepEqual(errors,[])
console.log(count,'OK')
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
