const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={
 state(){return [limeTime,limeSpent,limeDrop.visible,limeSlice.position.distanceTo(limeHome),rollTime,seat?.leaving,coffeeStation.time,utensils.pair.every(({mesh,home})=>mesh.position.equals(home))]},
 sweep(){
  const blockers=[rattanFlask,coffeeStation.root,pickleJar].map(o=>new T.Box3().setFromObject(o))
  const faces=[]
  coffeeStation.root.traverseVisible(o=>{
   if(!o.isMesh)return
   o.updateWorldMatrix(true,false)
   const g=o.geometry,p=g.attributes.position,idx=g.index
   for(let i=0;i<(idx?idx.count:p.count);i+=3){
    const tri=new T.Triangle()
    ;[tri.a,tri.b,tri.c].forEach((v,k)=>v.fromBufferAttribute(p,idx?idx.getX(i+k):i+k).applyMatrix4(o.matrixWorld))
    faces.push(tri)
   }
  })
  const closest=new T.Vector3()
  const sauce=breakfast.getObjectByName('Sauce').getWorldPosition(new T.Vector3())
  limeTime=.001;let drops=0
  for(let i=0;i<400;i++){
   updateLime(.01,true)
   const center=limeSlice.getWorldPosition(new T.Vector3())
   for(const [j,b] of blockers.entries()){
    if(b.distanceToPoint(center)<.027)throw Error('slice '+j+' '+i)
    for(const {mesh} of utensils.pair){
     const pos=mesh.getWorldPosition(new T.Vector3())
     const axis=new T.Vector3(0,-.056,-1).applyQuaternion(mesh.quaternion)
     for(let k=0;k<=50;k++){
      if(b.distanceToPoint(pos)<.005&&(j!==1||faces.some(tri=>tri.closestPointToPoint(pos,closest).distanceTo(pos)<.005)))throw Error('stick '+j+' '+i+' '+k+JSON.stringify([pos,b]))
      pos.addScaledVector(axis,.005)
     }
    }
   }
   if(limeDrop.visible){
    const d=limeDrop.getWorldPosition(new T.Vector3()).sub(sauce)
    if(Math.hypot(d.x,d.z)>.001||d.y<0||d.y>.084)throw Error('miss '+d.toArray())
    drops++
   }
  }
  if(drops!==40)throw Error('frames '+drops)
  limeSpent=false
 },
 freeze(){limeTime=1.96;updateLime(0,true)},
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


 await p.keyboard.press('/')
 if((await p.evaluate(()=>qa.state()))[0])throw Error('not seated')
 await p.keyboard.press('e')
 await p.waitForSelector('text=Pha cà phê')


 const read=()=>p.evaluate(()=>qa.state())
 await p.waitForSelector('text=Vắt chanh')
 await p.keyboard.press('/')
 await p.evaluate(()=>qa.sweep())
 await p.getByText('/ · Vắt chanh',{exact:true}).click()
 for(const key of ['/','0','7','e','b'])await p.keyboard.press(key)
 const state=await read()
 if(!state[0]||state[4]||state[5]||state[6])throw Error(state)
 await p.evaluate(()=>qa.freeze())
 await p.screenshot({path:'.tour-tools/lime-'+i+'.png'})
 if(i===3){
  await p.keyboard.press('r')
  await p.waitForFunction(()=>!qa.state()[0])
 }else{
  await p.waitForFunction(()=>qa.state()[1])
  await p.keyboard.press('/')
 }
 const done=await read()
 if(done[0]||done[2]||done[3]||!done[7])throw Error(done)
 if(i!==3){
  await p.keyboard.press('0')
  if(!(await read())[4])throw Error('cannot eat')
 }
 console.log('OK',i)
 }
 }finally{await b.close()}
})()
