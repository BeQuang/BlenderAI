const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={read(){return [kettleSide,heat,boiled,mist.visible]},modes(){return burners.map(b=>b.fire.visible?b.mode:0).join("")},away(){yaw=Math.PI},leave(){y-=1},walk(){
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
 if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')

 await p.evaluate(()=>qa.walk())

 await p.waitForSelector('text=Trái · Tắt')
 const check=async mode=>p.waitForFunction(m=>qa.modes()===m,mode)
 await check('00')

 const read=()=>p.evaluate(()=>qa.read())
 if((await read()).some(Boolean))throw Error('reset')
 await p.keyboard.press('3')
 await p.waitForFunction(()=>qa.read()[0]===1)
 await p.keyboard.press('1')
 await check('10')
 await p.keyboard.press('3')
 await p.waitForTimeout(350)
 const [side,temp]=await read()
 if(side!==1||temp)throw Error('wrong burner or moved')
 await p.keyboard.press('1')
 await p.keyboard.press('1')
 await check('00')
 await p.keyboard.press('2')
 if(i!==2)await p.keyboard.press('2')
 await p.waitForFunction(()=>qa.read()[2]>0)
 await check('00')
 if(!(await read())[3])throw Error('steam')
 if(i===1)await p.screenshot({path:'.tour-tools/boil.png'})
 console.log('boil OK',i)
 }
 }finally{await b.close()}
})()
