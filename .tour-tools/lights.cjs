const {chromium}=require('playwright-core')
;(async()=>{
const b=await chromium.launch({channel:'msedge'})
try{
const p=await b.newPage({viewport:{width:900,height:600}})
p.setDefaultTimeout(6000)
const errors=[]
p.on('pageerror',e=>errors.push(e.message))
await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
await p.waitForSelector('text=Trước cửa')
await p.click('#go');await p.keyboard.press('n');await p.waitForTimeout(1100)
await p.screenshot({path:'.tour-tools/night.png'})
await p.keyboard.press('l');await p.waitForSelector('text=Bật đèn')
await p.selectOption('#floor','1');await p.waitForSelector('text=Tắt đèn')
await p.selectOption('#floor','0');await p.waitForSelector('text=Bật đèn')
if(errors.length)throw Error(errors.join())
console.log('OK')
}finally{await b.close()}
})()
