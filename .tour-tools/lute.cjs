const {chromium}=require('playwright-core')
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:1150,height:900}})
 p.setDefaultTimeout(7000)
 p.on('pageerror',console.error)
 await p.goto('http://127.0.0.1:5180/viet-nam-26/index.html?model=vat-pham/dan-nguyet-kham-sen')
 for(const id of ['near','far']){
  if(id==='far')await p.click('#far')
  await p.waitForFunction(id=>document.querySelector('#status').textContent.includes(id==='near'?'2.712':'552'),id)
  console.log(await p.innerText('#name'),await p.innerText('#status'))
  await p.locator('#stage').screenshot({path:'.tour-tools/lute-'+id+'.png'})
 }
 await p.click('#close')
 await p.fill('#query','dan nguyet')
 if(await p.locator('#cards button').count()!==1)throw Error('search')
 }finally{await b.close()}
})()
