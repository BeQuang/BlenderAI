const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={fan(){return [handOn,handLift,wovenFan.position.distanceTo(handHome),wovenFan.quaternion.angleTo(handRest),remoteLift]},sweep(){
 const grip=wovenFan.getObjectByName('FanGrip')
 const vertices=wovenFan.getObjectByProperty('isMesh',true)
 const start=grip.getWorldPosition(new T.Vector3())
 const box=new T.Box3().setFromObject(screen).applyMatrix4(c.matrixWorldInverse).applyMatrix4(c.projectionMatrix)
 const pos=vertices.geometry.attributes.position,v=new T.Vector3(),bounds=new T.Box3()
 let error=0,covered=0
 for(let i=0;i<20;i++){
  handPhase=i*Math.PI/10
  updateHandFan(0)
  wovenFan.updateMatrixWorld()
  error=Math.max(error,start.distanceTo(grip.getWorldPosition(v)))
  for(let j=0;j<pos.count;j++){
   v.fromBufferAttribute(pos,j).applyMatrix4(vertices.matrixWorld).project(c)
   bounds.expandByPoint(v)
   if(v.x>box.min.x&&v.x<box.max.x&&v.y>box.min.y&&v.y<box.max.y)covered++
  }
 }
 return [error,covered,bounds.min.toArray(),bounds.max.toArray()]
},pose(){const v=remote.position.clone().project(c);return [remoteLift,remote.position.distanceTo(remoteHome),remote.quaternion.angleTo(remoteRest),v.x,v.y,remoteFlash.visible,remote.parent===s]}, channel(){return [screen.userData.channel,screen.material.map.uuid,screen.material.map.version]},approach(sign){
 const u=sofa.u-.85,v=sofa.v+sign*.92
 if(blocked(u,v,rects))throw Error('blocked '+a.key+' '+level)
 x=u;y=v;yaw=-Math.PI/2;pitch=0
 return [x,y]
},state(){return [x,y,seat?.t??-1,c.position.y-a.levels[level]]}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:950,height:600}})
 p.setDefaultTimeout(30000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=2;i<=3;i++){
 if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')
 for(let f=0;f<=0;f++){
 await p.setViewportSize(i===2?{width:360,height:740}:{width:950,height:600})
 await p.click('#go')
 for(const sign of [1,-1]){
 const start=await p.evaluate(d=>qa.approach(d),sign)
 await p.waitForSelector('#action:text("Ngồi sofa")')
 await p.keyboard.press('e')
 await p.waitForSelector('#action:text("Đứng dậy")')



 await p.waitForSelector('#handFan')
 console.log(await p.evaluate(()=>[...document.querySelectorAll('#seatViews,#seatViews button')].map(o=>{const b=o.getBoundingClientRect(),cs=getComputedStyle(o);return [o.id,b.left,b.width,cs.transform,cs.left,cs.margin,cs.display,cs.position]})))
 return
 }
 }
 }
 }finally{await b.close()}
})()
