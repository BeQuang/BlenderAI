const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={
 wipe(){
  if(!eraser)return [0,true]
  const t=eraseTime,g=sketch?.line.geometry
  if(t>1.6&&t<4){
   const point=sketch.points[sketch.wipeOrder[g.drawRange.start]/4]
   const x=eraser.position.x+studyBook.position.x-pencilCase.position.x
   if(Math.abs(eraser.position.y-.0157)>.00001)throw Error('height')
   if(point&&sketch.times[g.drawRange.start/6]-(t-1.6)<.01&&
      (Math.abs(point.x-x)>.020||Math.abs(point.z-eraser.position.z)>.009))throw Error('miss')
  }
  return [t,eraser.position.equals(eraserHome),lidProgress,g?.drawRange.count]
 },
 ink(){
  if(!sketch?.line.parent)return -1
  const step=sketch.line.geometry.drawRange.count/6
  const tip=new T.Vector3(-.0189,0,.0505845).applyQuaternion(pencil.quaternion).add(pencil.position)
  if(strokeTime&&step>0&&step<480&&tip.distanceTo(sketch.points[step])>.00001)throw Error('tip mismatch')
  return step
 },
 pose(distance=1.1,fov=70){
  const pos=studyBook.getWorldPosition(new T.Vector3())
  x=1.13;y=-pos.z+distance
  if(blocked(x,y,rects))throw Error('blocked')
  yaw=Math.atan2(x-pos.x,-distance)
  pitch=-Math.atan2(a.levels[level]+1.6-pos.y,Math.hypot(distance,x-pos.x))
  c.fov=fov;c.updateProjectionMatrix()
 },
 point(){
  const pos=studyBook.localToWorld(new T.Vector3(.076,.012,0))
  const d=pos.distanceTo(c.position)
  pos.project(c)
  return [(1+pos.x)*innerWidth/2,(1-pos.y)*innerHeight/2,d]
 },
 pen(){
  if(!pencil)return {hidden:pencilButton.hidden}
  const pos=pencil.getWorldPosition(new T.Vector3()).project(c)
  const bounds=new T.Box3().setFromObject(pencil,true)
  return {x:(pos.x+1)*innerWidth/2,y:(1-pos.y)*innerHeight/2,time:pencilTime,
   bottom:bounds.min.y-studyBook.position.y,hidden:pencilButton.hidden,
   home:pencil.position.equals(studyBook.getObjectByName('PencilGrip').position)&&pencil.quaternion.angleTo(new T.Quaternion())<1e-6}
 },
 state(){return [viewBlend,viewActive,bookBack.hidden,c.fov,...c.position.toArray(),...c.quaternion.toArray()]},
 fits(){return [-1,1].every(i=>[-1,1].every(j=>{
 const v=studyBook.localToWorld(new T.Vector3(.139*i,.01,.10*j)).project(c)
 return Math.abs(v.x)<1&&Math.abs(v.y)<1&&Math.abs(v.z)<1
 }))}
}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({hasTouch:true,viewport:{width:1140,height:780}})
 p.setDefaultTimeout(11000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')
 const floor=async n=>{
  await p.selectOption('#floor',''+n)
  await p.click('#go')
  if(n)await p.evaluate(()=>qa.pose())
  await p.waitForTimeout(160)
 }

 const state=()=>p.evaluate(()=>qa.state())
 for(let f=1;f<=i;f++){
  await floor(f)
  await p.setViewportSize(i===2?{width:410,height:860}:{width:1140,height:780})
  await p.evaluate(()=>qa.pose(1.55))
  await p.waitForTimeout(200)
  const [fx,fy]=await p.evaluate(()=>qa.point())
  await p.mouse.click(fx,fy)
  if((await state())[1])throw Error('far')
  await p.evaluate(()=>qa.pose(.85))
  await p.waitForTimeout(200)
  const [x,y]=await p.evaluate(()=>qa.point())
  const before=await state()
  if(i===2)await p.touchscreen.tap(x,y)
  else await p.mouse.click(x,y)
  await p.waitForFunction(()=>qa.state()[0]===1)
  if(!await p.evaluate(()=>qa.fits())||(await state())[2])throw Error('crop')
  await p.keyboard.down('w');await p.waitForTimeout(150);await p.keyboard.up('w')
  await p.waitForSelector('text=Esc')
  if(f===1)await p.screenshot({path:'.tour-tools/book-view-'+i+'.png'})
  const pen=()=>p.evaluate(()=>qa.pen())
  const tapPen=async()=>{
   const {x,y}=await pen()
   if(i===2)await p.touchscreen.tap(x,y)
   else await p.mouse.click(x,y)
  }
  if(!(await pen()).home)throw Error('initial grip')
  await tapPen()
  await p.waitForFunction(()=>qa.pen().time===1)
  if((await pen()).bottom<.02)throw Error('clearance')
  await p.click('#sketchLeaf')
  await p.waitForFunction(()=>qa.ink()>20)
  if(f===1){
   await p.waitForFunction(()=>qa.ink()>170)
   await p.waitForFunction(()=>qa.ink()>320)
   await p.waitForSelector('#sketchLeaf')
   if(await p.evaluate(()=>qa.ink())!==480)throw Error('incomplete')
   await p.screenshot({path:'.tour-tools/leaf-'+i+'.png'})
   await p.click('#sketchLeaf')
   await p.waitForFunction(()=>qa.wipe()[0]>.65)
   if(i===1)await p.screenshot({path:'.tour-tools/eraser-pick.png'})
   await p.waitForFunction(()=>qa.wipe()[0]>2.7)
   const [time,home,open,count]=await p.evaluate(()=>qa.wipe())
   if(home||open!==1||count<=0||count>=2880)throw Error('wipe')
   await p.screenshot({path:'.tour-tools/eraser-'+i+'.png'})
   await p.waitForFunction(()=>qa.wipe()[0]===0&&qa.wipe()[2]===0)
   if(await p.evaluate(()=>qa.ink())!==-1||!(await p.evaluate(()=>qa.wipe()))[1])throw Error('erase')
  }
  if(i===1)await p.keyboard.press('Escape')
  if(i===2)await p.touchscreen.tap(205,430)
  if(i===3)await p.click('text=Esc')
  await p.waitForFunction(()=>qa.state()[0]===0)
  if(!(await pen()).home||!(await pen()).hidden)throw Error('reset')
  const after=await state()
  if(before.some((v,k)=>v!==after[k]))throw Error(JSON.stringify({before,after}))
  await p.setViewportSize({width:1140,height:780})
  await p.waitForTimeout(250)
  console.log(i,f,'OK')
 }
 await p.mouse.click(...(await p.evaluate(()=>qa.point())).slice(0,2))
 await p.waitForFunction(()=>qa.state()[0]===1)
 await p.click('#seatViews button[aria-pressed=false]:visible')
 await p.waitForFunction(()=>qa.pen().time===1)
 await p.click('#sketchLeaf')
 await p.waitForFunction(()=>qa.ink()>0)
 await floor(0)
 if(await p.evaluate(()=>qa.ink())!==-1)throw Error('leak')
 if(!await p.evaluate(()=>qa.pen().hidden))throw Error('floor leak')
 if((await state())[0]||!(await state())[2])throw Error('floor')
 }
 }finally{await b.close()}
})()
