const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={aligned(){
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
 if(i===2)await p.setViewportSize({width:360,height:740});if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')

 await p.evaluate(()=>qa.walk())


 await p.keyboard.press('7')
 if((await p.evaluate(()=>qa.brew()))[0])throw Error('not seated')
 await p.keyboard.press('e')
 await p.waitForSelector('text=Pha cà phê')


 const read=()=>p.evaluate(()=>qa.roll())
 await p.waitForSelector('text=Gắp bánh')
 if((await read())[5])throw Error('initial rest')
 await p.screenshot({path:'.tour-tools/sticks-'+i+'.png'})
 for(let j=0;j<4;j++){
  if(i===2&&j===0)await p.click('text=Gắp bánh')
  else await p.keyboard.press('0')
  await p.keyboard.press('0')
  await p.keyboard.press('e')
  await p.keyboard.press('7')
  await p.evaluate(()=>qa.stepRoll(2.28))
  const [t,k,n,gap,dy,sticks,seated,brew]=await read()
  if(k!==j||n!==4-j||gap>.0041||dy>-.0039||!sticks||!seated||brew)throw Error([i,j,t,k,n,gap,dy,sticks,seated,brew])
  if(!await p.evaluate(()=>qa.aligned()))throw Error('grip')
  if(j===0){
   await p.screenshot({path:'.tour-tools/dip-'+i+'.png'})
   await p.waitForFunction(()=>qa.roll()[0]===0)
  }else await p.evaluate(()=>qa.stepRoll(4.4))
  if((await read())[5])throw Error('return')
 }
 await p.keyboard.press('0')
 const done=await read()
 if(done[0]||done[1]!==4||done[2]||done[5])throw Error(done)
 await p.waitForFunction(()=>qa.canBrew())
 await p.keyboard.press('7')
 await p.waitForFunction(()=>qa.brew()[0]>0)
 console.log('OK',i)
 }
 }finally{await b.close()}
})()
