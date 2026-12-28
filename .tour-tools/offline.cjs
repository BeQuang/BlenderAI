const {chromium}=require('playwright-core'),fs=require('fs'),path=require('path'),assert=require('assert/strict')
const {pathToFileURL,fileURLToPath}=require('url')
;(async()=>{
 const root=path.resolve(process.argv[2]),errors=[]
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({offline:true,viewport:{width:1150,height:720}})
 p.setDefaultTimeout(8000)
 p.on('pageerror',e=>{console.error(e);errors.push(e.message)})
 p.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url())})
 p.on('requestfailed',r=>errors.push(r.url().slice(0,100)))
 await p.goto(pathToFileURL(path.join(root,'MO-THAM-QUAN.html')).href)
 await p.waitForURL('**/tham-quan/index.html')
 let slowest=0
 const ready=async()=>{
  const start=Date.now()
  try{
   await p.waitForSelector('text=Trước cửa',{timeout:30000})
  }finally{
   const elapsed=Date.now()-start
   slowest=Math.max(slowest,elapsed)
   if(elapsed>8000)console.warn('Slow load',await p.inputValue('#place'),elapsed,await p.textContent('#msg'))
  }
 }
 await ready()
 assert.equal(await p.evaluate(()=>navigator.onLine),false)
 assert.equal(await p.locator('#place option').count(),38)
 const seen=new Set()
 for(const i of [1,...Array.from({length:38},(_,i)=>i).filter(i=>i!==1)]){
  if(i!==1)await p.selectOption('#place',String(i))
  await ready()
  const [blend,glb]=await p.evaluate(()=>['blend','glb'].map(id=>document.getElementById(id).href))
  for(const link of [blend,glb]){
   const f=fileURLToPath(link)
   assert.ok(f.startsWith(root+path.sep)&&fs.statSync(f).size>0,f)
   seen.add(f)
  }
  await p.click('#go')
  await p.waitForSelector('text=Bên trong')
  if(i>=1&&i<=3){
   assert.ok(glb.includes('tham-quan-bep/'))
   await p.keyboard.press('q')
   await p.waitForSelector('text=Quạt 1')
   await p.keyboard.press('o')
   await p.waitForSelector('text=Đảo gió')
   await p.selectOption('#floor','1')
   await p.keyboard.press('b')
   await p.waitForSelector('text=Tắt đèn ngủ')
   await p.keyboard.press('n')
   await p.waitForSelector('text=Ban ngày')
   await p.keyboard.press('n')
  }
 }
 console.log('Longest ready wait (ms)',slowest)
 assert.equal(seen.size,76)
 assert.deepEqual(errors,[])
 console.log('38 offline tours, 76 local files, 3 kitchen variants OK')
 }finally{await b.close()}
})()
