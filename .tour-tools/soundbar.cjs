const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={inspect(){
 const {root,led}=soundbar
 const b=new T.Box3().setFromObject(root)
 const center=root.getObjectByName('Mount').getWorldPosition(new T.Vector3())
 const gap=a.levels[0]+.965-b.max.y
 if(gap<.1||Math.abs(center.z-screen.position.z)>.001)throw Error('TV overlap')
 for(const offset of [-.51,0,.51]){
 const origin=center.clone().add(new T.Vector3(.5,0,offset))
 const hit=new T.Raycaster(origin,new T.Vector3(-1,0,0)).intersectObject(model)[0]
 if(!hit||Math.abs(hit.point.x-b.min.x)>.001)throw Error('wall gap')
 }
 if(led.material.color.getHex()!==(screen.visible?0x53ffcd:0xdd8341))throw Error('indicator')
 return [screen.visible,gap,b.max.z-b.min.z]
},close(){
 const center=soundbar.root.getObjectByName('Mount').getWorldPosition(new T.Vector3())
 yaw=Math.atan2(x-center.x,-center.z-y)
 pitch=Math.atan2(center.y-c.position.y,Math.hypot(x-center.x,-center.z-y))
 c.fov=17;c.updateProjectionMatrix()
},gone(){return !soundbar},approach(sign){
 const u=sofa.u-.85,v=sofa.v+sign*.92
 if(blocked(u,v,rects))throw Error('blocked '+a.key+' '+level)
 x=u;y=v;yaw=-Math.PI/2;pitch=0
 return [x,y]
},state(){return [x,y,seat?.t??-1,c.position.y-a.levels[level]]}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:950,height:600}})
 p.setDefaultTimeout(30000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')
 for(let f=0;f<=0;f++){
 await p.selectOption('#floor',''+f)
 await p.click('#go')
 for(const sign of [1]){
 const start=await p.evaluate(d=>qa.approach(d),sign)
 await p.waitForSelector('#action:text("Ngồi sofa")')
 await p.keyboard.press('e')
 await p.waitForSelector('#action:text("Đứng dậy")')

 const check=async on=>{
 const data=await p.evaluate(()=>qa.inspect())
 if(data[0]!==on)throw Error(data)
 console.log(i,...data)
 }
 await check(false)
 await p.keyboard.press('t')
 await check(true)
 if(i===3){
 await p.evaluate(()=>qa.close())
 await p.waitForTimeout(400)
 await p.screenshot({path:'.tour-tools/soundbar.png'})
 }
 await p.click('button[aria-pressed=true]')
 await check(false)
 }
 }
 }
 await p.selectOption('#place','0')
 await p.waitForSelector('text=Trước cửa')
 if(!await p.evaluate(()=>qa.gone()))throw Error('stale bar')
 }finally{await b.close()}
})()
