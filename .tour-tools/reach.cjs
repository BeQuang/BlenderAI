const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
let checks=0
const oldSet=reachRay.set.bind(reachRay)
reachRay.set=(...args)=>{checks++;return oldSet(...args)}
window.qa={idle(){
 const count=checks
 for(let i=0;i<100;i++)bowlTarget()
 return checks-count
},setup(){
 riceState.served=true;riceState.atTable=true;riceState.bites=3
 bowl.position.copy(tableSpot);showPortion()
 $('eye').value='1.2'
},position(offset){
 x=1.68;y=-tableSpot.z+offset
 if(blocked(x,y,rects))throw Error('invalid standing point')
 yaw=Math.atan2(x-tableSpot.x,-tableSpot.z-y);pitch=-.42
},test(){
 const center=tableSpot.clone();center.y+=.04
 const delta=center.sub(c.position),length=delta.length()
 const ray=new T.Raycaster(c.position,delta.normalize(),.01,length-.015)
 const hits=ray.intersectObject(model)
 return [hits.length,spotMarker.visible,carrying]
}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:950,height:600}})
 p.setDefaultTimeout(5000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')

 


 await p.evaluate(()=>qa.setup())
 for(const offset of [-.95,-.7,-.55,-.4,0,.7]){
  await p.evaluate(d=>qa.position(d),offset)
  await p.waitForTimeout(130)
  const [hits,visible]=await p.evaluate(()=>qa.test())
  if(visible!==!hits)throw Error('visibility '+offset)
  if(await p.evaluate(()=>qa.idle()))throw Error('uncached')
  if(hits){
   await p.keyboard.press('m')
   if((await p.evaluate(()=>qa.test()))[2])throw Error('through obstacle')
  }
 }
 await p.keyboard.press('m')
 await p.waitForFunction(()=>qa.test()[2])
 console.log(i,'OK')
 }
 }finally{await b.close()}
})()

