const {chromium}=require('playwright-core'),{pathToFileURL}=require('url')
;(async()=>{
const b=await chromium.launch({channel:'msedge'})
try{
const p=await b.newPage({viewport:{width:1280,height:800}})
p.on('pageerror',console.log);p.setDefaultTimeout(9000)
await p.goto(pathToFileURL(process.cwd()+'/trang-xem/tham-quan/index.html').href)
const wait=t=>p.waitForFunction(t=>document.querySelector('#msg').textContent.includes(t),t)
await wait('Trước cửa')
await p.keyboard.down('w');await p.waitForSelector('#action:visible');await p.waitForTimeout(1050);await p.keyboard.up('w')
for(let name of ['closed','open']){
 await p.screenshot({path:'.tour-tools/'+name+'.png'})
 if(name==='closed'){await p.keyboard.press('e');await p.waitForTimeout(900)}
}
await p.keyboard.down('w');await wait('Bên trong');await p.waitForTimeout(560);await p.keyboard.up('w')
await p.screenshot({path:'.tour-tools/inside.png'})
await p.keyboard.down('a');await p.waitForTimeout(820);await p.keyboard.up('a')
await p.keyboard.down('w');await wait('Cầu thang');await wait('Tầng 2');await p.keyboard.up('w')
await p.keyboard.down('s');await wait('Tầng 1');await p.keyboard.up('s');console.log('W E A W S OK')
}finally{await b.close()}
})()
