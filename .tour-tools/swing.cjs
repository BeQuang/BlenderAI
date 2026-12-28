const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={sweep(){
 if(fanHead.name!=='FanHead'||rotor.parent!==fanHead)throw Error('pivot')
 const pos=fan.position.clone(),base=fan.rotation.y
 let min=0,max=0
 for(let n=0;n<360;n++){
  updateFan(.02)
  min=Math.min(min,fanHead.rotation.y);max=Math.max(max,fanHead.rotation.y)
  if(fan.rotation.y!==base||!pos.equals(fan.position))throw Error('base')
  if(Math.abs(rotor.getWorldPosition(new T.Vector3()).distanceTo(fanHead.getWorldPosition(new T.Vector3()))-.119)>.0001)throw Error('axis')
 }
 if(min>-.609||max<.609||max>.612||min<-.612)throw Error('range')
},hold(){
 const yaw=fanHead.rotation.y,start=rotor.rotation.z
 updateFan(.05)
 if(swing.enabled||fanHead.rotation.y!==yaw||rotor.rotation.z===start)throw Error('lock')
},pose(){
 if(!rotor||fanButton.hidden)throw Error('missing fan')
 const u=fan.position.x,v=-fan.position.z
 if(!blocked(u,v,rects))throw Error('missing collision')
 x=u-1.35;y=v;pitch=-.4;yaw=-Math.PI/2
 if(blocked(x,y,rects))throw Error('blocked camera')
},speed(){return fanSpeed},mode(){return fanMode},testShadow(){
 setBeam(true)
 const check=()=>{beam.shadow.needsUpdate=false;updateFan(.01);return beam.shadow.needsUpdate}
 const hit=check();c.rotation.y+=Math.PI;const away=check()
 setBeam(false)
 return [hit,away]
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
 for(let f=0;f<=i;f++){
 await p.selectOption('#floor',''+f)
 await p.click('#go')
 await p.evaluate(()=>qa.pose())
 await p.keyboard.press('q')
 await p.waitForFunction(()=>qa.speed()>2)
 await p.click('text=Quạt 1')
 await p.waitForFunction(()=>qa.speed()>6)
 await p.keyboard.press('q')
 await p.waitForFunction(()=>qa.speed()>12)
 await p.evaluate(()=>qa.sweep())
 await p.keyboard.press('o')
 await p.evaluate(()=>qa.hold())
 if(i===1&&!f)await p.screenshot({path:'.tour-tools/swing.png'})
 await p.click('text=Đảo gió')
 await p.evaluate(()=>qa.sweep())
 const result=await p.evaluate(()=>qa.testShadow())
 if(!result[0]||result[1])throw Error('shadow '+result)
 await p.keyboard.press('q')
 if(await p.evaluate(()=>qa.mode()!==0))throw Error('off')
 if(i===1&&!f)await p.waitForFunction(()=>qa.speed()===0)
 console.log(i,f,'OK')
 }
 }
 await p.selectOption('#place','0')
 await p.waitForSelector('text=Trước cửa')
 if(await p.isVisible('text=Q · Quạt'))throw Error('leak')
 }finally{await b.close()}
})()
