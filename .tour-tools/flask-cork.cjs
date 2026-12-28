const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={cork(){
 const b=new T.Box3().setFromObject(flaskCork,true)
 const cap=new T.Box3().setFromObject(flaskCap,true)
 const row=$('seatViews').getBoundingClientRect()
 return [corkTravel,b.min.y-rattanFlask.position.y,flaskCork.position.distanceTo(corkHome),flaskCork.rotation.y,cap.intersectsBox(b),Math.min(row.left,innerWidth-row.right)]
},sweep(){
 const z=flaskCork.position
 let count=0
 setCorkOut(true)
 while(corkTravel<1){
  updateCap(.01)
  if(z.y<.287&&Math.hypot(z.x,z.z)>.0001&&Math.hypot(z.x,z.z)<.087)throw Error('neck')
  if(new T.Box3().setFromObject(flaskCork,true).intersectsBox(new T.Box3().setFromObject(flaskCap,true)))throw Error('cap')
  count++
 }
 setCorkOut(false)
 while(corkTravel>0)updateCap(.01)
 return count
},cap(){
 const box=new T.Box3().setFromObject(flaskCap,true)
 return [capTravel,flaskCap.position.distanceTo(capHome),flaskCap.quaternion.angleTo(new T.Quaternion()),box.min.y-rattanFlask.position.y,rollTime,wipeTime,coffeeStation.time,viewBlend]
},aligned(){
 const center=rolls[rollIndex].mesh.getWorldPosition(new T.Vector3())
 return utensils.pair.every(({mesh,sign})=>{
  const delta=mesh.getWorldPosition(new T.Vector3()).sub(center)
  return Math.hypot(delta.x,delta.y,delta.z-sign*.014)<.0001
 })
},canBrew(){return !brewButton.disabled},roll(){
 const q=rolls[rollIndex],v=new T.Vector3()
 if(q)v.set(q.length,0,0).applyQuaternion(q.mesh.quaternion).add(q.mesh.position).sub(breakfast.getObjectByName('Sauce').position)
 return [rollTime,rollIndex,rolls.filter(r=>r.mesh.visible).length,v.length(),v.y,utensils.pair.some(({mesh,home})=>mesh.position.distanceTo(home)>.00001||mesh.quaternion.angleTo(new T.Quaternion())>.00001),seat?.dining,coffeeStation.time]
},stepRoll(t){while(rollTime&&rollTime<t)updateRolls(.01)},food(){const box=new T.Box3().setFromObject(breakfast);const center=breakfast.position.clone();const ray=new T.Raycaster(center.clone().add(new T.Vector3(0,.2,0)),new T.Vector3(0,-1,0));const plate=ray.intersectObject(model)[0];return [box.min.y-plate.point.y,box.max.x-box.min.x,box.max.z-box.min.z,breakfast.parent===s]},zoom(fov=32){pitch=-.5;c.fov=fov;c.updateProjectionMatrix()},coffee(){const q=coffeeStation;return [q.action,q.elapsed,q.mixed,q.done,q.liquid.visible,q.milk.visible,q.glass.position.length(),q.filter.position.z,seat?.dining,stirrer.visible]},brew(){const q=coffeeStation;return [q.time,q.liquid.scale.y,coffeeDrop.visible,q.filter.position.y,q.lid.position.y]},advance(){for(let j=0;j<205;j++)updatePhin(.05)},modes(){return burners.map(b=>b.fire.visible?b.mode:0).join("")},away(){yaw=Math.PI},leave(){y-=1},walk(){
 function go(u,v){
 const X=x,Y=y,n=Math.ceil(Math.hypot(u-X,v-Y)/.04)
 for(let i=1;i<=n;i++)move(X+(u-X)*i/n,Y+(v-Y)*i/n)
 if(Math.hypot(x-u,y-v)>.01||flight)throw Error([x,y,u,v].join(','))
 }
 go(x,-a.d/2-1.8);interact();updateDoors(1)
 go(x,-a.d/2+.8);go(-.68,y);go(x,a.d/2-1.37)
 const p=fridge[0].mesh.position
 go(.75,y);yaw=Math.PI;pitch=-.68
}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:1080,height:720}})
 p.setDefaultTimeout(15000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 if(i===2)await p.setViewportSize({width:320,height:740});if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')

 await p.evaluate(()=>qa.walk())


 await p.keyboard.press('7')
 if((await p.evaluate(()=>qa.brew()))[0])throw Error('not seated')
 await p.keyboard.press('e')
 await p.waitForSelector('text=Pha cà phê')



 const pose=()=>p.evaluate(()=>qa.cap())
 const closed=async()=>{
 await p.waitForFunction(()=>qa.cap()[0]===0)
 const a=await pose()
 if(a[1]>.00001||a[2]>.00001)throw Error(a)
 }
 await p.waitForSelector('#flaskView')
 if(i===2)await p.click('#flaskView')
 else await p.keyboard.press('b')
 await p.waitForSelector('#flaskCap')
 await closed()
 for(const k of ['0','7','-'])await p.keyboard.press(k)
 await p.keyboard.press(',');if((await p.evaluate(()=>qa.cork()))[0])throw Error('locked');await p.click('#flaskCap')
 await p.waitForFunction(()=>qa.cap()[0]===1)
 const a=await pose()
 if(Math.abs(a[3])>.0001||a[4]||a[5]||a[6])throw Error(a)

 await p.waitForSelector('#flaskCork')
 console.log('sweep',i,await p.evaluate(()=>qa.sweep()))
 if(i===2)await p.click('#flaskCork')
 else await p.keyboard.press(',')
 await p.waitForFunction(()=>qa.cork()[0]===1)
 const out=await p.evaluate(()=>qa.cork())
 if(Math.abs(out[1])>.0001||out[4]||out[5]<0)throw Error('placement '+out)
 await p.screenshot({path:'.tour-tools/cork-'+i+'.png'})
 await p.keyboard.press(',')
 await p.waitForFunction(()=>qa.cork()[0]<.75)
 await p.keyboard.press(',')
 await p.waitForFunction(()=>qa.cork()[0]===1)
 await p.keyboard.press(i===1?'.':i===2?'e':'Escape')
 await p.waitForFunction(()=>qa.cork()[0]<.85)
 if((await pose())[0]!==1)throw Error('premature close')
 await closed()
 const end=await p.evaluate(()=>qa.cork())
 if(end[0]||end[2]>.00001||end[3])throw Error('return')
 console.log(i,'OK',out)
 }
 }finally{await b.close()}
})()
