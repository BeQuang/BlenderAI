const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={pose(){
 if(!rotor||fanButton.hidden)throw Error('missing fan')
 const u=fan.position.x,v=-fan.position.z
 if(!blocked(u,v,rects))throw Error('missing collision')
 if(level&&fan!==deskFan)throw Error('desk fan missing')
 if(level){
  fan.updateMatrixWorld(true)
  for(const dx of [-.075,.075])for(const dz of [-.08,.08]){
   const foot=fan.localToWorld(new T.Vector3(dx,0,dz))
   const ray=new T.Raycaster(foot.clone().add(new T.Vector3(0,.01,0)),new T.Vector3(0,-1,0))
   const hit=ray.intersectObject(model)[0]
   if(!hit||Math.abs(hit.point.y-foot.y)>.0005)throw Error('foot')
  }
  const old=fanHead.rotation.y
  for(let a=-35;a<=35;a++){
   fanHead.rotation.y=T.MathUtils.degToRad(a)
   const box=new T.Box3().setFromObject(fanHead,true)
   if(box.max.x>=.32||box.min.x<=-.13||Math.abs(box.max.z-fan.position.z)>.335||Math.abs(box.min.z-fan.position.z)>.335)throw Error('desk clearance '+a)
  }
  fanHead.rotation.y=old
  x=u-.18;y=v+.85;pitch=-.58;yaw=-Math.PI+.21}
 else{x=u-1.35;y=v;pitch=-.4;yaw=-Math.PI/2}
 if(blocked(x,y,rects))throw Error('blocked camera')
},swing(){return [swing.enabled,fanHead.rotation.y]},speed(){return fanSpeed},mode(){return fanMode},testShadow(){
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
 if(f){
  await p.keyboard.press('o')
  const [enabled,angle]=await p.evaluate(()=>qa.swing())
  await p.waitForTimeout(120)
  if(enabled||angle!==(await p.evaluate(()=>qa.swing()))[1])throw Error('hold')
  await p.keyboard.press('o')
  await p.waitForFunction(a=>qa.swing()[1]!==a,angle)
 }
 if(f===1)await p.screenshot({path:'.tour-tools/desk-fan-'+i+'.png'})
 if(i===1&&!f)await p.screenshot({path:'.tour-tools/fan.png'})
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
