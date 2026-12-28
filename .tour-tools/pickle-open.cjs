const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={
 state(){return [pickleTravel,pickleOpen,!!viewTarget,rollTime,limeTime,wipeTime,coffeeStation.time]},
 sweep(){
  const grip=pickleLid.getObjectByName('PickleGrip')
  const obstacles=[tissueBox,tissueBin,utensils.scene,coffeeStation.root].map(o=>new T.Box3().setFromObject(o))
  const base=pickleJar.position
  const ray=new T.Raycaster(new T.Vector3(),new T.Vector3(0,-1,0))
  for(let i=0;i<=240;i++){
   posePickle(i/240)
   const box=new T.Box3().setFromObject(pickleLid,true)
   const bottom=box.min.y-base.y
   if(bottom<-.00001||obstacles.some(b=>box.intersectsBox(b)))throw Error('collision '+i)
   if(i>52&&i<147&&bottom<.154)throw Error('rim '+i)
   if(Math.abs(grip.getWorldPosition(new T.Vector3()).y-box.max.y+.005)>.0001)throw Error('grip')
   if(i===240){
    if(Math.abs(bottom)>.00001||box.max.x>base.x-.043)throw Error('landing')
    for(let k=0;k<16;k++){
     const t=k*Math.PI/8
     ray.ray.origin.set(base.x-.112+.038*Math.cos(t),base.y+.01,base.z+.038*Math.sin(t))
     const hit=ray.intersectObject(model)[0]
     if(!hit||Math.abs(hit.point.y-base.y)>.0001)throw Error('support')
    }
   }
  }
  posePickle(0)
 },
 walk(){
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


 await p.keyboard.press('e')
 await p.waitForSelector('text=Pha cà phê')
 if(i===2)await p.click('text=Hũ tỏi ớt')
 else await p.keyboard.press('g')
 await p.waitForSelector('text=Mở nắp hũ')
 await p.evaluate(()=>qa.sweep())
 if(i===2)await p.click('text=Mở nắp hũ')
 else await p.keyboard.press('.')
 for(const key of ['.','0','/','-','7','b'])await p.keyboard.press(key)
 await p.waitForSelector('text=Đậy hũ')
 if((await p.evaluate(()=>qa.state())).slice(3).some(Boolean))throw Error('conflict')
 await p.screenshot({path:'.tour-tools/pickle-open-'+i+'.png'})
 await p.keyboard.press('.')
 await p.waitForFunction(()=>qa.state()[0]===0)
 await p.keyboard.press('.')
 await p.waitForFunction(()=>qa.state()[0]>.25)
 await p.keyboard.press(['','Escape','g','r'][i])
 await p.waitForFunction(()=>!qa.state()[0]&&!qa.state()[2])
 if(i!==3)await p.waitForSelector('text=Gắp bánh')
 if(i===1){
  await p.keyboard.press('b')
  await p.waitForSelector('text=Mở nắp')
  await p.keyboard.press('Escape')
  await p.waitForFunction(()=>!qa.state()[2])
  await p.keyboard.press('g')
  await p.waitForSelector('text=Mở nắp hũ')
  await p.keyboard.press('.')
  await p.waitForSelector('text=Đậy hũ')
  await p.keyboard.press('e')
  await p.waitForFunction(()=>!qa.state()[0]&&!qa.state()[2])
 }
 console.log('OK',i)
 }
 }finally{await b.close()}
})()
