const {chromium}=require('playwright-core')
;(async()=>{
const b=await chromium.launch({channel:'msedge'})
try{
const p=await b.newPage({viewport:{width:1050,height:700}})
p.setDefaultTimeout(5000)
await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
for(const i of [1,24]){
 if(i===24)await p.selectOption('#place','24')
 await p.waitForSelector('text=Trước cửa')
 await p.click('#go')
 await p.mouse.move(250,300);await p.mouse.down()
 await p.mouse.move(i===1?551:714,340);await p.mouse.up()
 await p.waitForSelector('#action:text("Tắt đèn")')
 await p.keyboard.press('e');await p.waitForSelector('#lamp:text("Bật đèn")')
 await p.click('#action');await p.waitForSelector('#lamp:text("Tắt đèn")')
 console.log(i,'OK')
}
}finally{await b.close()}
})()
