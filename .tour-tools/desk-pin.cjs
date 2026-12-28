const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={pose(){
 const u=fan.position.x,v=-fan.position.z
 x=u-.39;y=v+.74
 if(blocked(x,y,rects))throw Error('camera')
 const aim=swingPin.getWorldPosition(new T.Vector3())
 yaw=Math.atan2(x-aim.x,-y-aim.z)
 pitch=-Math.atan2(a.levels[level]+1.6-aim.y,Math.hypot(x-aim.x,-y-aim.z))
},point(){
 const point=swingPin.localToWorld(new T.Vector3(0,.01,0)).project(c)
 return [(1+point.x)*innerWidth/2,(1-point.y)*innerHeight/2]
},state(){
 if(swingPin.parent!==fanHead)throw Error('parent')
 return [swing.enabled,keysMoving,Math.round(swingPin.position.y*1e5)/100,fanHead.rotation.y,fanMode]
},zoom(fov){c.fov=fov;c.updateProjectionMatrix()}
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
 const verify=async on=>{
  await p.waitForTimeout(260)
  const v=await state()
  if(v[0]!==on||v[1]||v[2]!== (on?49:57))throw Error('pin '+v)
  return v
 }
 const tap=async()=>{
  const xy=await p.evaluate(()=>qa.point())
  if(i===2)await p.touchscreen.tap(...xy)
  else await p.mouse.click(...xy)
 }
 await floor(1)
 await verify(true)
 await tap()
 await verify(true)
 await p.keyboard.press('q')
 await p.keyboard.press('o')
 const held=await verify(false)
 await p.evaluate(()=>qa.pose())
 await p.waitForTimeout(160)
 if((await state())[3]!==held[3])throw Error('drift')
 await tap()
 const moving=await verify(true)
 if(moving[3]===held[3])throw Error('stuck')
 await tap()
 await verify(false)
 await floor(0)
 await floor(1)
 await verify(false)
 await p.evaluate(()=>qa.zoom(17))
 await p.waitForTimeout(160)
 await p.screenshot({path:'.tour-tools/pin-'+i+'.png'})
 await p.evaluate(()=>qa.zoom(70))
 await p.keyboard.press('o')
 await verify(true)
 console.log(i,'OK')
 }
 }finally{await b.close()}
})()
