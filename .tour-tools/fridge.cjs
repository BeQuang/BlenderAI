const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={walk(){
 function go(u,v){
 const X=x,Y=y,n=Math.ceil(Math.hypot(u-X,v-Y)/.04)
 for(let i=1;i<=n;i++)move(X+(u-X)*i/n,Y+(v-Y)*i/n)
 if(Math.hypot(x-u,y-v)>.01||flight)throw Error([x,y,u,v].join(','))
 }
 go(x,-a.d/2-1.8);interact();updateDoors(1)
 go(x,-a.d/2+.8);go(-.68,y);go(x,a.end+.42)
 const p=fridge[0].mesh.position
 go(p.x+.55,y);go(x,-p.z-1.4)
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
 await p.evaluate(()=>qa.pose(.7))
 await p.waitForSelector('text=Lùi khỏi cánh tủ')
 await p.keyboard.press('z')
 if(await p.evaluate(()=>qa.angle(0)!==0))throw Error('obstructed')
 await p.evaluate(()=>qa.pose(1.4))
 await p.waitForSelector('text=Mở ngăn đá')
 await p.keyboard.press('z')
 await p.waitForFunction(()=>qa.angle(0)===1)
 if(!await p.evaluate(()=>qa.block()&&qa.angle(1)===0))throw Error('upper')
 await p.click('text=Mở ngăn mát')
 await p.waitForFunction(()=>qa.angle(1)===1)
 if(i===1)await p.screenshot({path:'.tour-tools/fridge.png'})
 await p.keyboard.press('z')
 await p.waitForFunction(()=>!qa.angle(0))
 if(!await p.evaluate(()=>qa.block()))throw Error('lower')
 await p.keyboard.press('c')
 await p.waitForFunction(()=>!qa.angle(1))
 if(await p.evaluate(()=>qa.block()))throw Error('closed')
 console.log(i,'OK')
 }
 }finally{await b.close()}
})()

