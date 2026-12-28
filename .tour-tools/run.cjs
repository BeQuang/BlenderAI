const {chromium}=require('playwright-core'),{pathToFileURL}=require('url')
;(async()=>{
let b=await chromium.launch({channel:'msedge'});try{
let p=await b.newPage({viewport:{width:980,height:640}})
p.on('pageerror',console.log);p.setDefaultTimeout(8000)
await p.goto(pathToFileURL(process.cwd()+'/trang-xem/tham-quan/index.html').href)
await p.waitForSelector('text=Trước cửa',{state:'visible'})
await p.keyboard.down('w');await p.waitForFunction(()=>document.querySelector('#msg').textContent.includes('Bên trong'));await p.keyboard.up('w')
for(let i=0;i<38;i++){
 await p.selectOption('#place',''+i)
 await p.waitForFunction(()=>document.querySelector('#msg').textContent.includes('Trước cửa'))
 await p.click('#go')
 await p.waitForFunction(()=>document.querySelector('#msg').textContent.includes('Bên trong'))
 if([1,7,11,13,18,32,35].includes(i))await p.screenshot({path:'.tour-tools/'+i+'.png'})
 if(i===1){await p.selectOption('#floor','1');await p.waitForFunction(()=>document.querySelector('#msg').textContent.includes('Tầng 2'));await p.screenshot({path:'.tour-tools/upper.png'})}
 console.log(i)
}
}finally{await b.close()}
})()
