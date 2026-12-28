const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={
 status(){return [cupsLeft,holdingKettle,kettleFill,teaReady,heat,teaLevel,kettle.parent===hob,stream.parent!==null]},
 tick(seconds){for(let i=0;i<seconds*50;i++){updateGas(.02);updateSip(.02)}},
 filter(){this.go(-.38);pitch=-.5},
 stove(){this.go(1.14);pitch=-.69},
 go(u){const X=x;for(let i=1;i<=50;i++)move(X+(u-X)*i/50,y);if(Math.abs(x-u)>.01)throw Error('route')},
 turn(){yaw=Math.PI-yaw},
 gap(){return mist.getWorldPosition(new T.Vector3()).distanceTo(stream.localToWorld(new T.Vector3(0,-.5,0)))},sip(){return [sipTime,teaLevel,cupBody.position.length(),teaSurface.visible,teaCup.position.y,cupBody.rotation.x]},tea(){const v=mist.getWorldPosition(new T.Vector3()),w=teaSurface.getWorldPosition(new T.Vector3()); return [pourTime,teaLevel,pourJet.visible,Math.hypot(v.x-w.x,v.z-w.z),v.y-w.y,kettle.position.x,kettle.rotation.z]},read(){return [kettleSide,heat,boiled,mist.visible]},modes(){return burners.map(b=>b.fire.visible?b.mode:0).join("")},away(){yaw=Math.PI},leave(){y-=1},walk(){
 function go(u,v){
 const X=x,Y=y,n=Math.ceil(Math.hypot(u-X,v-Y)/.04)
 for(let i=1;i<=n;i++)move(X+(u-X)*i/n,Y+(v-Y)*i/n)
 if(Math.hypot(x-u,y-v)>.01||flight)throw Error([x,y,u,v].join(','))
 }
 go(x,-a.d/2-1.8);interact();updateDoors(1)
 go(x,-a.d/2+.8);go(-.68,y);go(x,a.d/2-1.37)
 const p=fridge[0].mesh.position
 go(1.14,y);yaw=0;pitch=-.69
}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:950,height:600}})
 p.setDefaultTimeout(40000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 if(i===2)await p.setViewportSize({width:360,height:740});if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')

 await p.evaluate(()=>qa.walk())

 await p.waitForSelector('text=Trái · Tắt')
 const check=async mode=>p.waitForFunction(m=>qa.modes()===m,mode)
 await check('00')



 const press=k=>p.keyboard.press(k)
 const tick=t=>p.evaluate(t=>qa.tick(t),t)
 const state=()=>p.evaluate(()=>qa.status())
 const expect=async fn=>{const v=await state();if(!fn(v))throw Error('state '+JSON.stringify(v))}
 const side=i===2?'2':'1'
 if(i===2)await press('3')
 await press(side);await tick(17)
 await expect(v=>v[0]===4&&v[3])
 for(let left=3;left>=0;left--){
  await press('4');await press('4');await tick(3.8)
  await expect(v=>v[0]===left&&v[5]===1)
  await press('5');await tick(3)
  await expect(v=>v[5]===0)
 }
 await press(side);await press('4');await tick(.2)
 await check('00')
 await expect(v=>!v[0]&&!v[3]&&!v[4]&&!v[5])
 if(i===2)await p.click('text=Mang ấm cạn')
 else await press('6')
 await tick(.1)
 await expect(v=>v[1])
 await p.evaluate(()=>qa.filter());await tick(.1)
 await press('p');await tick(.2)
 await expect(v=>v[2]>0&&v[7])
 if(await p.evaluate(()=>qa.gap())>.0001)throw Error('spout')
 await p.evaluate(()=>qa.turn());await tick(.1)
 await expect(v=>!v[0]&&v[1]&&!v[2]&&!v[7])
 await p.evaluate(()=>qa.turn());await tick(.1)
 await p.click('#kettleAction')
 await p.waitForFunction(()=>qa.status()[2]>0)
 if(i===2)await p.screenshot({path:'.tour-tools/kettle-fill.png'})
 await p.waitForFunction(()=>qa.status()[0]===4)
 await p.evaluate(()=>qa.stove());await tick(.1)
 await press('6');await tick(.1);await press('4');await tick(.2)
 await expect(v=>v[0]===4&&!v[1]&&!v[3]&&!v[4]&&!v[5]&&v[6]&&!v[7])
 await press(side);await tick(17);await press('4');await tick(4)
 await expect(v=>v[0]===3&&v[5]===1)
 console.log('refill OK',i)
 }
 }finally{await b.close()}
})()
