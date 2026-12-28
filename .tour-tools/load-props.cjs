const {chromium}=require('playwright-core'),fs=require('fs'),assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url')
const path=require('path')
const base=path.resolve('trang-xem/tham-quan')
const url=pathToFileURL(path.join(base,'index.html')).href
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({offline:true})
 const errors=[],files=[]
 p.on('pageerror',e=>errors.push(String(e)))
 p.on('request',r=>files.push(r.url().split('/').pop()))
 const ready=()=>p.waitForSelector('text=Trước cửa',{timeout:25000})
 const count=()=>files.filter(f=>f==='kitchen-props.js').length
 const baseline=process.argv.includes('--baseline')
 for(const key of baseline?['']:['','nha-o/nha-ton-hien','nha-o/nha-ong-3-tang','unknown']){
  files.length=0
  await p.goto(url+(key?'?place='+key:''))
  await ready()
  const index=await p.inputValue('#place')
  console.log(key||'default',index,Math.round(await p.evaluate(()=>performance.now()))+' ms',count())
  if(baseline)continue
  assert.equal(index,key==='nha-o/nha-ton-hien'?'0':key==='nha-o/nha-ong-3-tang'?'2':'1')
  if(index==='0'){
   assert.equal(count(),0)
   await p.selectOption('#place','4')
   await ready()
   assert.equal(count(),0)
   await p.selectOption('#place','1')
   await ready()
   await p.selectOption('#place','3')
   await ready()
  }
  assert.equal(count(),1)
 }
 assert.deepEqual(errors,[])
 }finally{await b.close()}
})()
