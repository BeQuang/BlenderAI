const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={
 state(){return [seasonTime,seasoned,pickleTravel,seasonSpoon.parent!==spoonRest,garnish.parent?.name,!!viewTarget]},
 sweep(){
  const obstacles=[tissueBox,tissueBin,rattanFlask,limeBoard,coffeeStation.root,utensils.scene,pickleLid].map(o=>new T.Box3().setFromObject(o))
  seasonTime=.001
  let margin=1
  for(let i=0;i<565;i++){
   updatePickle(.01)
   const bounds=new T.Box3().setFromObject(seasonSpoon,true)
   if(obstacles.some(b=>bounds.intersectsBox(b)))throw Error('obstacle '+i)
   for(let k=-54;k<=54;k++){
    const stemPoint=new T.Vector3(0,k*.001,0).applyMatrix4(seasonStem.matrixWorld).sub(pickleJar.position)
    if(stemPoint.y<=.1075&&stemPoint.y>.07&&Math.hypot(stemPoint.x,stemPoint.z)<.05){
     margin=Math.min(margin,.032-.0025-Math.hypot(stemPoint.x,stemPoint.z))
     if(margin<0)throw Error('shaft '+[i,margin])
    }
   }
   for(const mesh of [seasonBowl,seasonStem]){
    const p=mesh.geometry.attributes.position,v=new T.Vector3()
    for(let k=0;k<p.count;k++){
     v.fromBufferAttribute(p,k).applyMatrix4(mesh.matrixWorld).sub(pickleJar.position)
     if(v.y<.105&&v.y>.075&&Math.hypot(v.x,v.z)<.05){
      margin=Math.min(margin,.032-Math.hypot(v.x,v.z))
      if(margin<0)throw Error('rim '+[i,margin])
     }
    }
   }
  }
  if(!seasoned||garnish.parent.name!=='Sauce'||seasonSpoon.parent!==spoonRest)throw Error('landing')
  for(const o of garnish.children)if(Math.hypot(o.position.x+garnish.position.x,o.position.z+garnish.position.z)>.024)throw Error('spill')
  seasoned=false;restGarnish();updatePickle(0)
  return margin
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

 if(i===2)await p.click('text=Mở nắp hũ')
 else await p.keyboard.press('.')

 await p.waitForSelector('text=Đậy hũ')
 await p.waitForSelector('text=Múc tỏi ớt')
 await p.keyboard.press('4')
 console.log(i,await p.evaluate(()=>qa.sweep()))
 if(i===2)await p.click('text=Múc tỏi ớt')
 else await p.keyboard.press('4')
 await p.keyboard.press('4')
 await p.keyboard.press('.')
 await p.waitForFunction(()=>qa.state()[0]>1.51)
 await p.screenshot({path:'.tour-tools/season-lift-'+i+'.png'})
 if(i===3){
  await p.keyboard.press('Escape')
  await p.waitForFunction(()=>!qa.state()[5])
  const v=await p.evaluate(()=>qa.state())
  if(v[0]||v[1]||v[2]||v[3]||v[4]==='Sauce')throw Error(v)
 }else{
  await p.waitForFunction(()=>qa.state()[0]>3.81)
  await p.screenshot({path:'.tour-tools/season-drop-'+i+'.png'})
  await p.waitForFunction(()=>!qa.state()[0])
  await p.keyboard.press('4')
  const v=await p.evaluate(()=>qa.state())
  if(v[0]||!v[1]||v[2]!==1||v[3]||v[4]!=='Sauce')throw Error(v)
  await p.keyboard.press('.')
  await p.waitForFunction(()=>!qa.state()[2])
 }
 console.log('OK',i)
 }
 }finally{await b.close()}
})()
