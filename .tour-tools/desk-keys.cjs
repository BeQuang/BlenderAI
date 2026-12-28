const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={pose(){
 const u=fan.position.x,v=-fan.position.z
 x=u-.06;y=v+1.13;pitch=-.64;yaw=-Math.PI+.08
 if(blocked(x,y,rects))throw Error('camera')
},point(i){
 const point=deskKeys[i].localToWorld(new T.Vector3(0,.0045,0)).project(c)
 return [(1+point.x)*innerWidth/2,(1-point.y)*innerHeight/2]
},state(){
 return [fanMode,keysMoving,...deskKeys.map(k=>Math.round(k.position.y*10000)/10)]
},zoom(fov=12){
 c.fov=fov;c.updateProjectionMatrix();pitch=-.61
}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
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
 const verify=async n=>{
  await p.waitForTimeout(320)
  const v=await p.evaluate(()=>qa.state())
  if(v[0]!==n||v[1]||v.slice(2).some((y,i)=>y!==(i&&i===n?35:40)))throw Error('mode '+n+': '+v)
 }
 await floor(1)
 await verify(0)
 const point=k=>p.evaluate(i=>qa.point(i),k)
 const [x,y]=await point(1)
 await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x+22,y);await p.mouse.move(x,y);await p.mouse.up()
 await verify(0)
 for(const k of [3,1,2,0]){
  const xy=await point(k)
  if(i===2)await p.touchscreen.tap(...xy)
  else await p.mouse.click(...xy)
  if(!k)await p.waitForFunction(()=>qa.state()[2]<40)
  await verify(k)
 }
 await p.keyboard.press('q')
 await verify(1)
 await floor(0)
 await floor(1)
 await verify(1)
 await p.evaluate(()=>qa.zoom())
 await p.waitForTimeout(200)
 await p.screenshot({path:'.tour-tools/desk-keys-'+i+'.png'})
 await p.evaluate(()=>qa.zoom(70))
 console.log(i,'OK')
 }
 }finally{await b.close()}
})()
