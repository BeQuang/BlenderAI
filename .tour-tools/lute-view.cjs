const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={blend(){return viewBlend},measure(){
 const center=wallLute.position.clone()
 center.y+=.488
 const edge=center.clone();edge.y+=.488
 for(const button of document.querySelectorAll('#seatViews button:not([hidden])')){
  const rect=button.getBoundingClientRect()
  if(rect.left<0||rect.right>innerWidth)throw Error('offscreen')
 }
 if(viewBlend===1){
  for(const h of [0,.976]){
   const v=wallLute.position.clone()
   v.y+=h
   const py=(1-v.project(c).y)*innerHeight/2
   if(py<document.querySelector('header').getBoundingClientRect().bottom||py>document.querySelector('#seatViews').getBoundingClientRect().top)throw Error('occlusion '+py)
  }
  const b=new T.Box3().setFromObject(wallLute,true)
  b.min.x+=.001
  model.traverse(o=>{
   if(!o.isMesh)return
   const g=o.geometry,p=g.attributes.position,idx=g.index,tri=new T.Triangle()
   for(let i=0;i<(idx?idx.count:p.count);i+=3){
    ;[tri.a,tri.b,tri.c].forEach((v,k)=>v.fromBufferAttribute(p,idx?idx.getX(i+k):i+k).applyMatrix4(o.matrixWorld))
    if(b.intersectsTriangle(tri))throw Error('intersection '+o.name)
   }
  })
  const btn=document.querySelector('#luteView').getBoundingClientRect()
  if(btn.left<0||btn.right>innerWidth)throw Error('overflow')
 }
 c.updateMatrixWorld()
 center.project(c);edge.project(c)
 return [Math.round((edge.y-center.y)*innerHeight),center.x,center.y,c.fov,x,y]
},approach(sign){
 const z=-wallLute.position.z
 for(let v=z-.3;v<z+.3;v+=.04){
  if(blocked(-a.w/2+.68,v,rects)||blocked(-a.w/2+.68,v,luteBounds))throw Error('aisle')
 }
 if(!blocked(-a.w/2+.34,z,luteBounds))throw Error('guard')
 const u=sofa.u-.85,v=sofa.v+sign*.92
 if(blocked(u,v,rects))throw Error('blocked '+a.key+' '+level)
 x=u;y=v;yaw=-Math.PI/2;pitch=0
 return [x,y]
},state(){return [x,y,seat?.t??-1,c.position.y-a.levels[level]]}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:950,height:600}})
 p.setDefaultTimeout(15000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 await p.setViewportSize(i===2?{width:360,height:740}:{width:950,height:600});if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')
 for(let f=0;f<=0;f++){
 if(await p.inputValue('#floor')!=='0')throw Error('floor')
 await p.click('#go')
 for(const sign of [1,-1]){
 const start=await p.evaluate(d=>qa.approach(d),sign)
 await p.waitForSelector('#action:text("Ngồi sofa")')
 await p.keyboard.press('e')
 await p.waitForSelector('#action:text("Đứng dậy")')

 const before=await p.evaluate(()=>qa.measure())
 console.log('before',i,sign,before.slice(0,3))
 await p.waitForSelector('#luteView')
 if(sign===1){await p.screenshot({path:'.tour-tools/lute-room-'+i+'.png'});await p.click('#luteView')}
 else await p.click('#luteView')
 await p.waitForFunction(()=>qa.blend()===1)
 const close=await p.evaluate(()=>qa.measure())
 console.log('close',i,sign,close.slice(0,3))
 if(close[0]<200||Math.hypot(close[1],close[2])>.001||before[4]!==close[4]||before[5]!==close[5])throw Error('focus')
 if(sign===1)await p.screenshot({path:'.tour-tools/lute-view-'+i+'.png'})
 await p.keyboard.press('ArrowLeft')
 if(sign===1)await p.keyboard.press('Escape')
 else await p.click('#luteView')
 await p.waitForFunction(()=>qa.blend()===0)
 const after=await p.evaluate(()=>qa.measure())
 if(after.some((v,j)=>Math.abs(v-before[j])>.0001))throw Error('restore')
 await p.click('#luteView')
 await p.waitForFunction(()=>qa.blend()===1)
 await p.click('#action')
 await p.waitForFunction(()=>qa.state()[2]===-1&&qa.blend()===0);if(await p.isVisible("#luteView"))throw Error("standing")
 }
 }
 }
 }finally{await b.close()}
})()
