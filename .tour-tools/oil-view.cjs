const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={lit(){return oilFlame.visible&&oilGlow.visible},mode(){return oilMode.value},edges(){
 const b=$('seatViews').getBoundingClientRect()
 return Math.min(b.left,innerWidth-b.right)
},blend(){return viewBlend},measure(){
 // Project only geometry actually drawn, excluding inactive effects.
 const bounds=new T.Box3(),point=new T.Vector3()
 oilLamp.traverseVisible(o=>{
  if(!o.isMesh||o===oilPool)return
  const attr=o.geometry.attributes.position
  for(let i=0;i<attr.count;i++)bounds.expandByPoint(point.fromBufferAttribute(attr,i).applyMatrix4(o.matrixWorld).project(c))
 })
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



 await p.waitForSelector('#oilView')
 const edge=await p.evaluate(()=>qa.edges())
 if(edge<0)throw Error('overflow '+edge)
 const before=await p.evaluate(()=>qa.measure())
 if(sign===1)await p.keyboard.press('b')
 else await p.click('#oilView')
 await p.waitForSelector('#oilMode')
 const close=await p.evaluate(()=>qa.measure())
 if(close[0]!==68||close[10]<-1||close[11]>1)throw Error('oil bounds '+close)
 if(await p.isVisible('#tvControls')||await p.isVisible('#trayView'))throw Error('overlap')
 if(sign===1){
 if(await p.evaluate(()=>qa.mode()!=='auto'||qa.lit()))throw Error('default')
 await p.selectOption('#oilMode','on')
 await p.waitForFunction(()=>qa.lit())
 await p.keyboard.press('n')
 await p.waitForTimeout(750)
 await p.screenshot({path:'.tour-tools/oil-view-'+i+'.png'})
 await p.selectOption('#oilMode','off')
 await p.waitForFunction(()=>!qa.lit())
 await p.selectOption('#oilMode','auto')
 await p.waitForFunction(()=>qa.lit())
 await p.keyboard.press('n')
 await p.waitForFunction(()=>!qa.lit())
 await p.selectOption('#oilMode','on')
 await p.keyboard.press('Escape')
 await p.waitForSelector('#tvControls')
 const after=await p.evaluate(()=>qa.measure())
 if(after.some((v,j)=>Math.abs(v-before[j])>.0001))throw Error('restore')
 }else{
 if(await p.evaluate(()=>qa.mode()!=='on'||!qa.lit()))throw Error('memory')
 }
 await p.keyboard.press('e')
 await p.waitForFunction(()=>qa.state()[2]===-1&&qa.blend()===0)
 if(await p.isVisible('#oilMode'))throw Error('standing')
 console.log(i,sign,edge)
 }
 }
 }
 await p.selectOption('#place','1')
 await p.waitForSelector('text=Trước cửa')
 if(await p.evaluate(()=>qa.mode()!=='on'||!qa.lit()))throw Error('revisit')
 }finally{await b.close()}
})()
