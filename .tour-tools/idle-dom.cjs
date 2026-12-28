const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={modes(){return burners.map(b=>b.fire.visible?b.mode:0).join("")},away(){yaw=Math.PI},leave(){y-=1},walk(){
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
 p.setDefaultTimeout(20000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')

 await p.evaluate(()=>qa.walk())

 await p.waitForSelector('text=Trái · Tắt')

 const count=await p.evaluate(async()=>{
  const frame=()=>new Promise(resolve=>requestAnimationFrame(resolve))
  for(let j=0;j<8;j++)await frame()
  const counts={}
  const observer=new MutationObserver(records=>{
   for(const m of records){
    const key=m.attributeName||m.type
    counts[key]=(counts[key]||0)+1
   }
  })
  observer.observe(document.body,{subtree:true,childList:true,attributes:true,characterData:true})
  for(let j=0;j<60;j++)await frame()
  observer.disconnect()
  return counts
 })
 console.log('60 frames',i,count)
 if(!process.argv.includes('--baseline')&&Object.keys(count).length)throw Error('idle DOM changed')
 await p.keyboard.press('1')
 await p.waitForSelector('text=Trái · Nhỏ')
 await p.waitForSelector('text=Đun ấm')
 await p.evaluate(()=>qa.away())
 await p.waitForSelector('#gasPanel',{state:'hidden'})
 await p.evaluate(()=>qa.leave())
 await p.waitForFunction(()=>qa.modes()==='00')
 }
 }finally{await b.close()}
})()
