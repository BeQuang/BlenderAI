const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={
 pose(distance=1.1,fov=70){
  const pos=studySwitch.getWorldPosition(new T.Vector3())
  x=1.13;y=-pos.z+distance
  if(blocked(x,y,rects))throw Error('blocked')
  yaw=Math.atan2(x-pos.x,-distance)
  pitch=-Math.atan2(a.levels[level]+1.6-pos.y,Math.hypot(distance,x-pos.x))
  c.fov=fov;c.updateProjectionMatrix()
 },
 point(){
  const pos=studySwitch.localToWorld(new T.Vector3(0,.005,0))
  const d=pos.distanceTo(c.position)
  pos.project(c)
  return [(1+pos.x)*innerWidth/2,(1-pos.y)*innerHeight/2,d]
 },
 state(){return [studySpot.visible,studySwitch.position.y,switchMoving,studyButton.getAttribute('aria-pressed'),fanMode]}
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
 const check=async on=>{
  await p.waitForFunction(()=>!qa.state()[2])
  const [lit,y,moving,pressed,fan]=await p.evaluate(()=>qa.state())
  if(lit!==on||moving||pressed!==String(on)||fan||Math.abs(y-(on ? .027 : .030))>.00001)throw Error([on,lit,y,moving,pressed,fan])
 }
 const aim=async(d,fov=70)=>{
  await p.evaluate(([d,f])=>qa.pose(d,f),[d,fov])
  await p.waitForTimeout(150)
  return p.evaluate(()=>qa.point())
 }
 for(let f=1;f<=i;f++){
  await floor(f)
  await check(false)
  const [fx,fy,far]=await aim(1.53)
  if(far<=1.6)throw Error('distance')
  await p.mouse.click(fx,fy)
  await check(false)
  const [x,y,near]=await aim(.94)
  if(near>=1.6)throw Error('reach')
  await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x+20,y);await p.mouse.move(x,y);await p.mouse.up()
  await check(false)
  if(i===2)await p.touchscreen.tap(x,y)
  else await p.mouse.click(x,y)
  await check(true)
  await p.keyboard.press('j')
  await check(false)
  await p.click('text=J · Bật đèn học')
  await check(true)
  console.log(i,f,near,far)
 }
 await floor(0)
 await floor(1)
 await check(true)
 await aim(.94,8)
 await p.screenshot({path:'.tour-tools/study-switch-'+i+'.png'})
 await aim(.94)
 }
 }finally{await b.close()}
})()
