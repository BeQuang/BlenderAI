const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={
 pose(distance=1.1,fov=70){
  const pos=pencilCase.getWorldPosition(new T.Vector3())
  x=1.13;y=-pos.z+distance
  if(blocked(x,y,rects))throw Error('blocked')
  yaw=Math.atan2(x-pos.x,-distance)
  pitch=-Math.atan2(a.levels[level]+1.6-pos.y,Math.hypot(distance,x-pos.x))
  c.fov=fov;c.updateProjectionMatrix()
 },
 point(){
  const pos=pencilCase.localToWorld(new T.Vector3(0,.029,0))
  const d=pos.distanceTo(c.position)
  pos.project(c)
  return [(1+pos.x)*innerWidth/2,(1-pos.y)*innerHeight/2,d]
 },
 progress(){return [lidProgress,lidButton.hidden,pencilButton.hidden,caseView]},
 check(){
  const base=pencilCase.position
  const b=new T.Box3().setFromObject(pencilCase,true)
  if(Math.abs(b.min.y-base.y)>.0001||b.max.z>a.d/2-0.9||b.min.z<a.d/2-1.49||b.max.x>1.49||b.min.x<fan.position.x+.14)throw Error('desk bounds')
  for(let k=0;k<16;k++){
   const t=k*Math.PI/8
   const ray=new T.Raycaster(base.clone().add(new T.Vector3(.101*Math.cos(t),.015,.037*Math.sin(t))),new T.Vector3(0,-1,0))
   const hit=ray.intersectObject(model)[0]
   if(!hit||Math.abs(hit.point.y-base.y)>.0005)throw Error('foot')
  }
  b.min.y+=.001
  for(const root of [model,studyLamp,fan,studyBook])root.traverse(o=>{
   if(!o.isMesh)return
   const g=o.geometry,p=g.attributes.position,idx=g.index,tri=new T.Triangle()
   for(let i=0;i<(idx?idx.count:p.count);i+=3){
    ;[tri.a,tri.b,tri.c].forEach((v,k)=>v.fromBufferAttribute(p,idx?idx.getX(i+k):i+k).applyMatrix4(o.matrixWorld))
    if(b.intersectsTriangle(tri))throw Error('intersection '+o.name)
   }
  })
 },
 state(){return [viewBlend,viewActive,bookBack.hidden,c.fov,...c.position.toArray(),...c.quaternion.toArray()]},
 fits(){return [-1,1].every(i=>[-1,1].every(j=>{
 const v=pencilCase.localToWorld(new T.Vector3((.103+lid.position.x/2)*i+lid.position.x/2,.03,.038*j)).project(c)
 return Math.abs(v.x)<1&&Math.abs(v.y)<1&&Math.abs(v.z)<1
 }))}
}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({hasTouch:true,viewport:{width:1140,height:780}})
 p.setDefaultTimeout(5000)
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

  await p.waitForSelector('#caseLid')
  await p.evaluate(()=>qa.check())
  if(f===1)await p.screenshot({path:'.tour-tools/case-closed-'+i+'.png'})
  const [cx,cy]=await p.evaluate(()=>qa.point())
  if(i===2)await p.touchscreen.tap(cx,cy)
  else await p.mouse.click(cx,cy)
  await p.waitForFunction(()=>qa.progress()[0]===1)
  await p.evaluate(()=>qa.check())
  if(!await p.evaluate(()=>qa.fits()))throw Error('open crop')
  if(!(await p.evaluate(()=>qa.progress()))[2])throw Error('pencil')
  if(f===1)await p.screenshot({path:'.tour-tools/case-open-'+i+'.png'})
  await p.click('#caseLid')
  await p.waitForFunction(()=>qa.progress()[0]===0)
  await p.keyboard.press('Escape')
  await p.waitForFunction(()=>qa.state()[0]===0)
  const after=await state()
  if(before.some((v,k)=>v!==after[k]))throw Error('camera')
  await p.setViewportSize({width:1140,height:780})
  await p.waitForTimeout(250)
  console.log(i,f,'OK')
 }
 await p.mouse.click(...(await p.evaluate(()=>qa.point())).slice(0,2))
 await p.click('#caseLid')
 await floor(0)
 if(!(await p.evaluate(()=>qa.progress()))[1])throw Error('floor')
 }
 }finally{await b.close()}
})()
