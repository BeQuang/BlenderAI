const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={aim(index){
 const spot=bowlSpots[index]
 yaw=Math.atan2(x-spot.x,-spot.z-y)
 pitch=Math.atan2(spot.y-c.position.y,Math.hypot(spot.x-x,spot.z+y))
},marker(){return spotMarker.visible?bowlSpots.indexOf(selectedSpot):-1},edge(){yaw+=.6},up(){pitch=1},rack(){
 yaw=Math.atan2(x-rackSpot.x,-rackSpot.z-y);pitch=-.59
},placed(){return !transfer&&!carrying&&bowl.position.distanceTo(rackSpot)<.001&&Math.abs(bowl.rotation.z-Math.PI)<.001},
prepare(){
 riceState.bites=0;riceState.served=true;riceState.clean=false;carrying=true;showPortion()
},sink(){
 const X=x
 for(let i=1;i<=50;i++)move(X+(.16-X)*i/50,y)
 if(Math.abs(x-.16)>.02)throw Error('sink blocked '+x)
 yaw=0;pitch=-.56
},back(){
 const X=x
 for(let i=1;i<=50;i++)move(X+(1.68-X)*i/50,y)
 yaw=.36;pitch=-.55
},cancel(){yaw=Math.PI},running(){return !!rinsing},clean(){return riceState.clean},left(){return riceState.bites},table(){
 yaw=Math.atan2(x-tableSpot.x,-tableSpot.z-y);pitch=-.62
},kitchen(){yaw=.36;pitch=-.55},atTable(){return !transfer&&bowl.position.distanceTo(tableSpot)<.001&&bowl.userData.parts.paddle.parent.position.equals(counterSpot)},held(){return carrying&&!transfer},served(){return riceState.served&&bowl.userData.parts.mound.visible&&!cooker.userData.parts.rice.visible},state(){return [riceState.mode,riceState.t,cooker.userData.parts.grains.visible]},filter(){
 const X=x,Y=y
 for(let j=1;j<=50;j++)move(X+(-.38-X)*j/50,Y)
 for(let j=1;j<=50;j++)move(x,Y+(-purifier.position.z-1-Y)*j/50)
 if(Math.abs(x+.38)>.01||Math.abs(y+purifier.position.z+1)>.01)throw Error('route '+x+','+y)
 yaw=0;pitch=-.39
},away(){for(let j=0;j<13;j++)move(x,y-.04);if(byFilter())throw Error('still near')},waterHeld(){return water.parent===c},remaining(){return portions.get(a.key)??4},walk(){
 function go(u,v){
 const X=x,Y=y,n=Math.ceil(Math.hypot(u-X,v-Y)/.04)
 for(let i=1;i<=n;i++)move(X+(u-X)*i/n,Y+(v-Y)*i/n)
 if(Math.hypot(x-u,y-v)>.01||flight)throw Error([x,y,u,v].join(','))
 }
 go(x,-a.d/2-1.8);interact();updateDoors(1)
 go(x,-a.d/2+.8);go(-.68,y);go(x,a.d/2-1.37)
 const p=fridge[0].mesh.position
 go(1.68,y);yaw=0;pitch=-.53
},pose(dist){
 const p=fridge[0].mesh.position
 x=p.x+.55;y=-p.z-dist;yaw=.09;pitch=-.39
 if(blocked(x,y,rects)||fridgeBlocked(x,y))throw Error('bad start')
},angle(i){return fridge[i].t},block(){
 const p=fridge[0].mesh.position
 return fridgeBlocked(p.x+.1,-p.z-.6)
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

 await p.evaluate(()=>qa.walk())

 await p.evaluate(()=>qa.prepare())
 await p.evaluate(()=>{qa.sink();qa.rack()})
 await p.waitForTimeout(100)
 if(await p.evaluate(()=>document.body.innerText.includes('Úp chén')))throw Error('dirty')
 await p.evaluate(()=>qa.sink())
 await p.waitForSelector('text=Rửa chén')
 await p.keyboard.press('m')
 await p.waitForSelector('text=Đang rửa')
 await p.evaluate(()=>qa.cancel())
 await p.waitForFunction(()=>!qa.running())
 if(await p.evaluate(()=>qa.clean()||!qa.held()))throw Error('cancel')
 await p.evaluate(()=>qa.sink())
 await p.click('text=Rửa chén')
 await p.waitForSelector('text=Đang rửa')
 await p.keyboard.press('m')
 if(i===1){await p.waitForTimeout(970);await p.screenshot({path:'.tour-tools/wash-guide.png'})}
 await p.waitForSelector('text=Chén đã sạch')
 if(!await p.evaluate(()=>qa.clean()&&qa.held()))throw Error('clean')
 await p.evaluate(()=>qa.rack())
 await p.waitForSelector('text=Úp chén')
 await p.waitForFunction(()=>qa.marker()===2)
 if(i===1)await p.screenshot({path:'.tour-tools/rack-guide.png'})
 if(i===1){
  await p.setViewportSize({width:360,height:740})
  await p.evaluate(()=>qa.edge())
  await p.waitForFunction(()=>qa.marker()===-1)
  await p.setViewportSize({width:950,height:600})
 }
 await p.evaluate(()=>qa.up())
 await p.waitForFunction(()=>qa.marker()===-1)
 await p.keyboard.press('m')
 if(!await p.evaluate(()=>qa.held()))throw Error('blind action')
 await p.evaluate(()=>qa.aim(0))
 await p.waitForFunction(()=>qa.marker()===0)
 await p.evaluate(()=>qa.aim(2))
 await p.waitForFunction(()=>qa.marker()===2)
 await p.keyboard.press('m')
 await p.waitForFunction(()=>qa.placed())
 if(i===1)await p.screenshot({path:'.tour-tools/rack-pick.png'})
 if(i===1){
  await p.selectOption('#place','0')
  await p.waitForSelector('text=Trước cửa')
  await p.selectOption('#place','1')
  await p.waitForSelector('text=Trước cửa')
  await p.waitForFunction(()=>qa.placed())
  await p.evaluate(()=>{qa.walk();qa.sink();qa.rack()})
 }
 await p.click('text=Lấy chén')
 await p.waitForFunction(()=>qa.held())
 await p.evaluate(()=>qa.back())
 await p.evaluate(()=>qa.aim(1))
 await p.waitForFunction(()=>qa.marker()===1)
 await p.evaluate(()=>qa.aim(0))
 await p.waitForFunction(()=>qa.marker()===0)
 await p.click('text=Đặt lại bếp')
 await p.waitForSelector('text=Bưng chén')
 console.log(i,'OK')
 }
 }finally{await b.close()}
})()

