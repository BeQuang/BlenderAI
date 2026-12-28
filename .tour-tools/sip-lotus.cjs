const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={sip(){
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
 if(sign===1){
 await p.keyboard.press(',')
 await p.waitForFunction(()=>qa.sip()[0]>.1)
 await p.keyboard.press('Escape')
 await p.waitForSelector('#tvControls')
 await rest()
 if((await sip())[1]!==0)throw Error('early cancel')
 }else{
 for(let k=1;k<=3;k++){
 if(k===2)await p.click('#drinkLotus')
 else await p.keyboard.press(',')
 await p.keyboard.press(',')
 await p.waitForFunction(()=>qa.sip()[0]>.45)
 const mid=await sip()
 if(mid[4]>.00001||mid[5]<.1)throw Error('slope '+mid)
 if(k===1)await p.screenshot({path:'.tour-tools/drinking-'+i+'.png'})
 await p.waitForFunction(()=>qa.sip()[0]===0)
 const end=await sip()
 if(end[1]!==k||end[2]!== (k<3)||end[3]!==[0,.029,.021,.010][k]||end[5])throw Error('level '+end)
 if(k!==1)await p.screenshot({path:'.tour-tools/sip-'+i+'-'+k+'.png'})
 }
 if(!await p.isDisabled('#drinkLotus'))throw Error('empty')
 await p.click('#liftCup')
 await rest()
 }
 await p.keyboard.press('e')
 await p.waitForFunction(()=>qa.state()[2]===-1)
 console.log(i,sign,'OK')
 }
 }
 }
 }finally{await b.close()}
})()
