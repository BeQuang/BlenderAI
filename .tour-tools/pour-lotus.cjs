const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={pour(){
 const v=lotusJet.geometry.attributes.position
 const spout=lotusSpout.getWorldPosition(new T.Vector3())
 const end=lotusMark.getWorldPosition(new T.Vector3())
 const center=i=>new T.Vector3().fromBufferAttribute(v,i).lerp(new T.Vector3().fromBufferAttribute(v,i+4),.5).applyMatrix4(lotusJet.matrixWorld)
 return [lotusPour,lotusJet.visible,lotusPot.position.distanceTo(potHome),lotusPot.rotation.z,center(0).distanceTo(spout),center(72).distanceTo(end),lotusCount,lotusTea.position.y]
},sip(){
 const y=[],pos=lotusTea.geometry.attributes.position
 for(let i=0;i<pos.count;i++)y.push(lotusTea.localToWorld(new T.Vector3().fromBufferAttribute(pos,i)).y)
 return [lotusTime,lotusCount,lotusTea.visible,lotusTea.position.y,Math.max(...y)-Math.min(...y),lotusCup.rotation.x]
},cup(){
 const b=cupButton.getBoundingClientRect()
 const v=lotusTray.getObjectByName('Tea3').getWorldPosition(new T.Vector3()).project(c)
 if(cupLift===1){
  const vertices=lotusCup.geometry.attributes.position
  const q=new T.Vector3()
  for(let i=0;i<vertices.count;i++){
   q.fromBufferAttribute(vertices,i).applyMatrix4(lotusCup.matrixWorld).project(c)
   if(Math.abs(q.x)>.97||Math.abs(q.y)>.97)throw Error('clipped cup '+q.x)
  }
 }
 return [cupLift,lotusCup.position.distanceTo(cupHome),v.x,v.y,b.right-innerWidth,b.left,cupButton.hidden]
},blend(){return viewBlend},measure(){
 const bounds=new T.Box3().setFromObject(lotusTray).applyMatrix4(c.matrixWorldInverse).applyMatrix4(c.projectionMatrix)
 return [c.fov,x,y,...c.position.toArray(),...c.quaternion.toArray(),bounds.min.x,bounds.max.x]},approach(sign){
 const u=sofa.u-.85,v=sofa.v+sign*.92
 if(blocked(u,v,rects))throw Error('blocked '+a.key+' '+level)
 x=u;y=v;yaw=-Math.PI/2;pitch=0
 return [x,y]
},state(){return [x,y,seat?.t??-1,c.position.y-a.levels[level]]}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:950,height:600}})
 p.setDefaultTimeout(15000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 await p.setViewportSize(i===2?{width:320,height:740}:{width:950,height:600});if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')
 for(let f=0;f<=0;f++){
 if(await p.inputValue('#floor')!=='0')throw Error('floor')
 await p.click('#go')
 for(const sign of [1,-1]){
 const start=await p.evaluate(d=>qa.approach(d),sign)
 await p.waitForSelector('#action:text("Ngồi sofa")')
 await p.keyboard.press('e')
 await p.waitForSelector('#action:text("Đứng dậy")')


 await p.waitForSelector('#trayView')
 const measure=()=>p.evaluate(()=>qa.measure())
 const before=await measure()
 if(sign===1)await p.keyboard.press('/')
 else await p.click('#trayView')
 await p.waitForFunction(()=>qa.blend()===1)

 const pose=()=>p.evaluate(()=>qa.cup())
 const rest=async()=>{await p.waitForFunction(()=>qa.cup()[0]===0);if((await pose())[1]>1e-6)throw Error('not parked')}
 await p.waitForSelector('#liftCup')
 await rest()
 if(sign===1)await p.keyboard.press('.')
 else await p.click('#liftCup')
 await p.waitForFunction(()=>qa.cup()[0]===1)
 const a=await pose()
 if(a[1]<.2||Math.abs(a[2])>.7||Math.abs(a[3])>.4||a[4]>0||a[5]<0)throw Error(a)

 const sip=()=>p.evaluate(()=>qa.sip())
 await p.waitForSelector('#drinkLotus')

 const pour=()=>p.evaluate(()=>qa.pour())
 const drinks=sign===1?1:3
 for(let j=0;j<drinks;j++){
 await p.keyboard.press(',')
 await p.waitForFunction(k=>qa.sip()[1]===k,j+1)
 }
 await p.keyboard.press('4')
 if((await pour())[0]||await p.isVisible('#refillLotus'))throw Error('in hand')
 await p.click('#liftCup')
 await rest()
 await p.waitForSelector('#refillLotus')
 if(sign===1)await p.keyboard.press('4')
 else await p.click('#refillLotus')
 await p.waitForFunction(()=>qa.pour()[0]>.25)
 await p.keyboard.press('4')
 await p.keyboard.press('.')
 if(!await p.isDisabled('#liftCup'))throw Error('unlocked')
 await p.waitForFunction(()=>qa.pour()[0]>1.06)
 const mid=await pour()
 if(!mid[1]||mid[4]>.0001||mid[5]>.0001||mid[7]<=[0,.029,.021,.010][drinks]||mid[7]>=.035)throw Error('jet '+mid)
 if(sign===-1)await p.screenshot({path:'.tour-tools/lotus-pour-'+i+'.png'})
 await p.waitForFunction(()=>qa.pour()[0]===0)
 const end=await pour()
 if(end[1]||end[2]||end[3]||end[6]||end[7]!==.035||await p.isVisible('#refillLotus'))throw Error('return '+end)
 await p.keyboard.press('.')
 await p.waitForSelector('#drinkLotus')
 if(await p.isDisabled('#drinkLotus'))throw Error('empty')
 await p.keyboard.press('e')
 await p.waitForFunction(()=>qa.state()[2]===-1)
 console.log(i,sign,'OK',mid.slice(4,6))
 }
 }
 }
 }finally{await b.close()}
})()
