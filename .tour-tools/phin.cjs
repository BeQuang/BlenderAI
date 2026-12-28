const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={coffee(){const q=coffeeStation;return [q.action,q.elapsed,q.mixed,q.done,q.liquid.visible,q.milk.visible,q.glass.position.length(),q.filter.position.z,seat?.dining,stirrer.visible]},brew(){const q=coffeeStation;return [q.time,q.liquid.scale.y,coffeeDrop.visible,q.filter.position.y,q.lid.position.y]},advance(){for(let j=0;j<205;j++)updatePhin(.05)},modes(){return burners.map(b=>b.fire.visible?b.mode:0).join("")},away(){yaw=Math.PI},leave(){y-=1},walk(){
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
 const p=await b.newPage({viewport:{width:950,height:600}})
 p.setDefaultTimeout(15000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 if(i===2)await p.setViewportSize({width:360,height:740});if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')

 await p.evaluate(()=>qa.walk())


 await p.keyboard.press('7')
 if((await p.evaluate(()=>qa.brew()))[0])throw Error('not seated')
 await p.keyboard.press('e')
 await p.waitForSelector('text=Pha cà phê')
 if(i===2)await p.click('text=Pha cà phê')
 else await p.keyboard.press('7')
 await p.waitForFunction(()=>qa.brew()[0]>1)
 await p.keyboard.press('7')
 const [t,f,visible]=await p.evaluate(()=>qa.brew())
 if(t<1||f<=0||f>=1||!visible)throw Error('drip')
 await p.screenshot({path:'.tour-tools/phin-'+i+'.png'})
 await p.evaluate(()=>qa.advance())
 await p.waitForSelector('text=Khuấy sữa')
 await p.keyboard.press('7')
 const end=await p.evaluate(()=>qa.brew())
 if(end[0]!==10||end[1]!==1||end[2]||Math.abs(end[3])>.001||Math.abs(end[4]-.065)>.001)throw Error(end)
 if(i===2)await p.screenshot({path:'.tour-tools/phin-done.png'})
 await p.keyboard.press('9')
 if(await p.evaluate(()=>qa.coffee()[0]))throw Error('early drink')
 if(i===2)await p.click('text=Khuấy sữa')
 else await p.keyboard.press('8')
 await p.waitForFunction(()=>qa.coffee()[1]>.7)
 await p.keyboard.press('8')
 await p.keyboard.press('e')
 if(i===2)await p.screenshot({path:'.tour-tools/stir.png'})
 await p.waitForSelector('text=Uống cà phê')
 const mixed=await p.evaluate(()=>qa.coffee())
 if(!mixed[2]||mixed[5]||mixed[9]||!mixed[8])throw Error(mixed)
 if(i===2)await p.click('text=Uống cà phê')
 else await p.keyboard.press('9')
 await p.waitForFunction(()=>qa.coffee()[1]>.83&&qa.coffee()[0]==='drink')
 await p.keyboard.press('9')
 const mid=await p.evaluate(()=>qa.coffee())
 if(mid[6]<.1||mid[7]!==.24)throw Error(mid)
 if(i===2)await p.screenshot({path:'.tour-tools/drink-coffee.png'})
 await p.waitForSelector('text=Đã uống hết')
 await p.keyboard.press('9')
 const done=await p.evaluate(()=>qa.coffee())
 if(done[0]||!done[3]||done[4]||done[5]||done[6])throw Error(done)
 console.log('OK',i)
 }
 }finally{await b.close()}
})()
