const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={view(fov){c.fov=fov;c.updateProjectionMatrix()},wipe(){
 const v=usedSheet.position.clone().sub(c.position).applyQuaternion(c.quaternion.clone().invert())
 return [wipeTime,nextSheet.visible,nextSheet.scale.y,usedSheet.parent===s,rollTime,seat?.dining,coffeeStation.time,v.y,v.z,usedSheet.position.distanceTo(sheetEnd),usedSheet.position.clone().project(c).y]
},box(){
 const bounds=new T.Box3().setFromObject(tissueBox)
 const center=tissueBox.position.clone()
 const ray=new T.Raycaster(center.clone().add(new T.Vector3(0,.3,0)),new T.Vector3(0,-1,0))
 const hit=ray.intersectObject(model)[0]
 if(!hit||Math.abs(bounds.min.y-hit.point.y)>.001||!tissueBox.getObjectByName('Tissue'))throw Error('placement')
 for(const prop of [utensils.scene,breakfast,coffeeStation.root]){
  if(bounds.intersectsBox(new T.Box3().setFromObject(prop)))throw Error('overlap')
 }
 yaw=Math.atan2(x-center.x,-center.z-y)
 pitch=-.49
 c.fov=c.aspect<.7?54:30
 c.updateProjectionMatrix()
 return [bounds.min.x,bounds.max.x,bounds.min.y-hit.point.y]
},food(){const box=new T.Box3().setFromObject(breakfast);const center=breakfast.position.clone();const ray=new T.Raycaster(center.clone().add(new T.Vector3(0,.2,0)),new T.Vector3(0,-1,0));const plate=ray.intersectObject(model)[0];return [box.min.y-plate.point.y,box.max.x-box.min.x,box.max.z-box.min.z,breakfast.parent===s]},zoom(fov=32){pitch=-.5;c.fov=fov;c.updateProjectionMatrix()},coffee(){const q=coffeeStation;return [q.action,q.elapsed,q.mixed,q.done,q.liquid.visible,q.milk.visible,q.glass.position.length(),q.filter.position.z,seat?.dining,stirrer.visible]},brew(){const q=coffeeStation;return [q.time,q.liquid.scale.y,coffeeDrop.visible,q.filter.position.y,q.lid.position.y]},advance(){for(let j=0;j<205;j++)updatePhin(.05)},modes(){return burners.map(b=>b.fire.visible?b.mode:0).join("")},away(){yaw=Math.PI},leave(){y-=1},walk(){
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


 await p.keyboard.press('-');if(await p.evaluate(()=>qa.wipe()[0]))throw Error('standing')
 if((await p.evaluate(()=>qa.brew()))[0])throw Error('not seated')
 await p.keyboard.press('e')
 await p.waitForSelector('text=Pha cà phê')



 const read=()=>p.evaluate(()=>qa.wipe())
 if((await read())[3])throw Error('leaked tissue')
 await p.evaluate(fov=>qa.view(fov),i===3?30:70)
 if(i===2)await p.click('text=Rút khăn')
 else await p.keyboard.press('-')
 await p.waitForFunction(()=>qa.wipe()[0]>.32)
 for(const key of ['-','0','e','7','y'])await p.keyboard.press(key)
 await p.waitForFunction(()=>qa.wipe()[0]>1.42)
 const [t,shown,scale,held,roll,seated,brew,y,z,gap,screenY]=await read()
 if(!shown||scale!==1||!held||roll||!seated||brew||Math.abs(y+.087)>.001||z>=0||Math.abs(screenY)>.9)throw Error(await read())
 await p.screenshot({path:'.tour-tools/wipe-'+i+'.png'})
 await p.waitForFunction(()=>qa.wipe()[0]===0)
 if((await read())[9]>.001)throw Error('placement')
 if(i===1){await p.evaluate(()=>qa.box());await p.waitForTimeout(300);await p.screenshot({path:'.tour-tools/wipe-end.png'})}
 await p.keyboard.press('0')
 await p.keyboard.press('-')
 if(!(await read())[4]||(await read())[0])throw Error('overlap')
 await p.keyboard.press('r')
 await p.waitForSelector('text=Trước cửa')
 await p.evaluate(()=>qa.walk())
 await p.keyboard.press('e')
 await p.waitForSelector('text=Rút khăn')
 await p.keyboard.press('-')
 await p.waitForFunction(()=>qa.wipe()[0]>.1)
 await p.keyboard.press('r')
 const reset=await read()
 if(reset[0]||reset[3]||reset[2]!==1||!reset[1])throw Error(reset)
 console.log(i,'OK')
 }
 }finally{await b.close()}
})()
