const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={sink(){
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

 await p.waitForSelector('text=Nấu cơm')
 await p.keyboard.press('k')
 await p.waitForFunction(()=>qa.state()[1]===1)
 await p.keyboard.press('j')
 if(await p.evaluate(()=>qa.state()[0]!==0))throw Error('cooked with lid open')
 await p.click('text=Đóng nắp')
 await p.waitForFunction(()=>!qa.state()[1])
 await p.keyboard.press('j')
 await p.waitForSelector('text=Đang nấu')
 await p.keyboard.press('k')
 if(await p.evaluate(()=>qa.state()[1]!==0))throw Error('opened while cooking')
 await p.waitForSelector('text=Tắt giữ ấm',{timeout:11000})
 await p.keyboard.press('k')
 await p.waitForFunction(()=>qa.state()[1]===1&&qa.state()[2])
 await p.keyboard.press('i')
 await p.waitForSelector('text=Đang xới')
 await p.keyboard.press('k')
 await p.keyboard.press('i')
 if(i===1){await p.waitForTimeout(960);await p.screenshot({path:'.tour-tools/scoop.png'})}
 await p.waitForFunction(()=>qa.served())
 if(await p.evaluate(()=>qa.state()[1]!==1))throw Error('lid')
 await p.keyboard.press('m')
 await p.waitForFunction(()=>qa.held())
 await p.evaluate(()=>qa.table())
 await p.waitForSelector('text=Đặt lên bàn')
 await p.click('text=Đặt lên bàn')
 await p.waitForFunction(()=>qa.atTable())
 await p.waitForSelector('text=Ngồi vào bàn')
 await p.keyboard.press('e')
 await p.waitForSelector('text=Ăn cơm · 3/3')
 await p.keyboard.press('y')
 await p.waitForSelector('text=Đang ăn')
 await p.keyboard.press('y')
 await p.keyboard.press('e')
 if(i===1){await p.waitForTimeout(300);await p.screenshot({path:'.tour-tools/dinner.png'})}
 await p.waitForSelector('text=Ăn cơm · 2/3')
 await p.keyboard.press('e')
 await p.waitForSelector('text=Ngồi vào bàn')
 await p.keyboard.press('e')
 await p.click('text=Ăn cơm · 2/3')
 await p.click('text=Ăn cơm · 1/3')
 await p.waitForSelector('text=Đã ăn hết')
 await p.keyboard.press('y')
 if(await p.evaluate(()=>qa.left()!==0))throw Error('more bites')
 await p.keyboard.press('e')
 await p.waitForSelector('text=Ngồi vào bàn')
 await p.keyboard.press('m')
 await p.waitForFunction(()=>qa.held())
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
 if(i===1){await p.waitForTimeout(970);await p.screenshot({path:'.tour-tools/wash.png'})}
 await p.waitForSelector('text=Chén đã sạch')
 if(!await p.evaluate(()=>qa.clean()&&qa.held()))throw Error('clean')
 await p.evaluate(()=>qa.back())
 await p.click('text=Đặt lại bếp')
 await p.waitForSelector('text=Bưng chén')
 await p.keyboard.press('k')
 await p.waitForFunction(()=>!qa.state()[1])
 await p.click('text=Tắt giữ ấm')
 await p.waitForSelector('text=Nấu cơm')
 console.log(i,'OK')
 }
 }finally{await b.close()}
})()

