const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
let blocker
window.qa={
 pose(d){
  const v=wallLute.position
  x=v.x+d;y=-v.z
  if(blocked(x,y,rects))throw Error('blocked '+d)
  yaw=Math.PI/2;pitch=0
 },
 point(){
  const t=wallLute.position.clone();t.y+=.16
  t.project(c)
  return [(1+t.x)*innerWidth/2,(1-t.y)*innerHeight/2]
 },
 cover(visible){
  if(blocker)blocker.removeFromParent()
  if(visible){
   blocker=new T.Mesh(new T.BoxGeometry(.04,1.2,.5),new T.MeshBasicMaterial())
   blocker.position.copy(wallLute.position)
   blocker.position.x+=.38;blocker.position.y+=.32
   s.add(blocker)
  }
  blocker.visible=visible;blocker.updateMatrixWorld()
 },
 state(){return [x,y,yaw,pitch,c.fov,...c.position.toArray()]},
 blend(){return viewBlend},active(){return standingLute}
}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({hasTouch:true,viewport:{width:950,height:600}})
 p.setDefaultTimeout(6000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 await p.setViewportSize(i===2?{width:360,height:740}:{width:950,height:600});if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')
 for(let f=0;f<=0;f++){
 if(await p.inputValue('#floor')!=='0')throw Error('floor')
 await p.click('#go')
 const wait=()=>p.waitForTimeout(250)
 const tap=async()=>{const [x,y]=await p.evaluate(()=>qa.point());if(i===2)await p.touchscreen.tap(x,y);else await p.mouse.click(x,y)}
 const idle=async()=>{await wait();if(await p.evaluate(()=>qa.active()||qa.blend()))throw Error('unexpected focus')}
 await p.evaluate(()=>qa.pose(1.82));await wait();await tap();await idle()
 await p.evaluate(()=>qa.pose(1.08));await wait()
 const [x,y]=await p.evaluate(()=>qa.point())
 await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x+20,y);await p.mouse.move(x,y);await p.mouse.up();await idle()
 await p.evaluate(()=>qa.cover(true));await wait();await tap();await idle()
 await p.evaluate(()=>qa.cover(false));await wait()
 const before=await p.evaluate(()=>qa.state())
 await p.screenshot({path:'.tour-tools/lute-stand-'+i+'.png'})
 await tap()
 await p.waitForFunction(()=>qa.blend()===1)
 await p.keyboard.down('w');await p.keyboard.press('e');await wait();await p.keyboard.up('w')
 await p.screenshot({path:'.tour-tools/lute-tap-'+i+'.png'})
 if(i===1)await p.keyboard.press('Escape')
 if(i===2)await p.touchscreen.tap(180,370)
 if(i===3)await p.click('#luteView')
 await p.waitForFunction(()=>!qa.active()&&!qa.blend())
 const after=await p.evaluate(()=>qa.state())
 if(before.some((v,k)=>Math.abs(v-after[k])>1e-6))throw Error(JSON.stringify([before,after]))
 await tap();await p.waitForFunction(()=>qa.blend()===1)
 await p.click('#go');await idle()
 console.log(i,'OK')
 }
 }
 }finally{await b.close()}
})()
