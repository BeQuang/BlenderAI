const {chromium}=require('playwright-core'),assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url')
const path=require('path')
const url=pathToFileURL(path.resolve('trang-xem/tham-quan/index.html')).href
;(async()=>{
 const browser=await chromium.launch({channel:'msedge'})
 try{
 const p=await browser.newPage({offline:true,viewport:{width:950,height:600}})
 const errors=[]
 p.on('pageerror',e=>errors.push(e.message))
 await p.addInitScript(fallback=>{
  if(fallback)Uint8Array.fromBase64=undefined
  window.stats={buffers:0,tex:0,decode:0}
  for(const [kind,key] of [['Buffer','buffers'],['Texture','tex']]){
   for(const [op,delta] of [['create',1],['delete',-1]]){
    const proto=WebGL2RenderingContext.prototype,name=op+kind,original=proto[name]
    proto[name]=function(...args){stats[key]+=delta;return original.apply(this,args)}
   }
  }
  for(const name of ['from','fromBase64']){
   const original=Uint8Array[name]
   if(!original)continue
   Uint8Array[name]=function(...args){
    if(typeof args[0]!=='string')return original.apply(this,args)
    const t=performance.now(),result=original.apply(this,args)
    stats.decode+=performance.now()-t
    return result
   }
  }
 },process.argv.includes('--fallback'))
 await p.goto(url)
 await p.waitForSelector('text=Trước cửa',{timeout:30000})
 console.log('native',await p.evaluate(()=>typeof Uint8Array.fromBase64))
 const times=[],decode=[]
 for(let round=0;round<3;round++){
  for(const index of [6,11,16,1]){
   const result=await p.evaluate(async index=>{
    const el=document.querySelector('#place')
    stats.decode=0
    const t=performance.now()
    el.value=index
    el.dispatchEvent(new Event('change'))
    while(!document.querySelector('#msg').textContent.includes('Trước cửa')){
     if(performance.now()-t>30000)throw Error('timeout '+index)
     await new Promise(requestAnimationFrame)
    }
    return [Math.round(performance.now()-t),Math.round(stats.decode),stats.buffers,stats.tex]
   },index)
   console.log(round,index,...result)
   times.push(result[0]);decode.push(result[1])
  }
 }
 const median=a=>{a.sort((x,y)=>x-y);return (a[5]+a[6])/2}
 console.log('median ms, decode',median(times),process.argv.includes('--fallback')?'unmeasured':median(decode))
 await p.evaluate(()=>{
  const sel=document.querySelector('#place')
  for(const id of [6,11,16,0,3]){
   sel.value=id
   sel.dispatchEvent(new Event('change'))
  }
 })
 await p.waitForSelector('text=Trước cửa',{timeout:30000})
 await p.waitForFunction(()=>!document.querySelector('script[src^="data/"]'))
 assert.equal(await p.evaluate(()=>window.data),null)
 assert.match(await p.getAttribute('#glb','href'),/nha-ong-4-tang/)
 await p.click('#go')
 await p.waitForSelector('text=Bên trong')
 console.log('rapid switch OK')
 assert.deepEqual(errors,[])
 }finally{await browser.close()}
})()
