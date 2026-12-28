const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={sip(){return [sipTime,teaLevel,cupBody.position.length(),teaSurface.visible,teaCup.position.y,cupBody.rotation.x]},tea(){const v=mist.getWorldPosition(new T.Vector3()),w=teaSurface.getWorldPosition(new T.Vector3()); return [pourTime,teaLevel,pourJet.visible,Math.hypot(v.x-w.x,v.z-w.z),v.y-w.y,kettle.position.x,kettle.rotation.z]},read(){return [kettleSide,heat,boiled,mist.visible]},modes(){return burners.map(b=>b.fire.visible?b.mode:0).join("")},away(){yaw=Math.PI},leave(){y-=1},walk(){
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


 const read=()=>p.evaluate(()=>qa.tea())
 await p.keyboard.press('4')
 if((await read()).slice(0,3).some(Boolean))throw Error('cold pour')
 if(i===2)await p.keyboard.press('3')
 const key=i===2?'2':'1'
 await p.keyboard.press(key)
 await p.keyboard.press(key)
 await p.waitForSelector('text=Rót trà')
 if(i===1)await p.click('text=Rót trà')
 else await p.keyboard.press('4')
 await p.waitForFunction(()=>qa.tea()[2])
 await p.keyboard.press('1')
 await p.keyboard.press('3')
 await p.keyboard.press('4')
 const [t,fill,jet,d,h]=await read()
 if(!jet||d>.0001||h<=0||fill<=0||fill>=1)throw Error([t,fill,jet,d,h])

 await check('00')
 await p.waitForSelector('text=Tách đã đầy')
 await p.keyboard.press('4')
 const end=await read()
 if(end[0]||end[1]!==1||end[2]||end[5]!== (i===2?.16:-.16)||end[6])throw Error(end)

 if(i===2)await p.screenshot({path:'.tour-tools/sip-ready.png'})
 if(i===2)await p.click('text=Tách đã đầy')
 else await p.keyboard.press('5')
 await p.waitForFunction(()=>qa.sip()[0]>.9)
 await p.keyboard.press('1')
 await p.keyboard.press('4')
 await p.keyboard.press('5')
 if(i===2)await p.screenshot({path:'.tour-tools/sip-tea.png'})
 const mid=await p.evaluate(()=>qa.sip())
 if(mid[2]<.1||mid[4]!==-.029)throw Error(mid)
 await p.waitForFunction(()=>qa.sip()[0]===0)
 await check('00')
 await p.keyboard.press('5')
 const result=await p.evaluate(()=>qa.sip())
 if(result.some((v,j)=>j!==4&&v))throw Error(result)
 await p.keyboard.press('4')
 await p.waitForFunction(()=>qa.tea()[2])
 console.log('sip OK',i)
 }
 }finally{await b.close()}
})()
