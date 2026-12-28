const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={pose(){const v=remote.position.clone().project(c);return [remoteLift,remote.position.distanceTo(remoteHome),remote.quaternion.angleTo(remoteRest),v.x,v.y,remoteFlash.visible,remote.parent===s]}, channel(){return [screen.userData.channel,screen.material.map.uuid,screen.material.map.version]},approach(sign){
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
 await p.setViewportSize(i===2?{width:360,height:740}:{width:950,height:600})
 await p.click('#go')
 for(const sign of [1,-1]){
 const start=await p.evaluate(d=>qa.approach(d),sign)
 await p.waitForSelector('#action:text("Ngồi sofa")')
 await p.keyboard.press('e')
 await p.waitForSelector('#action:text("Đứng dậy")')


 const pose=()=>p.evaluate(()=>qa.pose())
 const rest=async()=>{const a=await pose();if(a[0]||a[1]>.00001||a[2]>.00001||a[5]||!a[6])throw Error(a)}
 await rest()
 await p.keyboard.press('t')
 await p.waitForFunction(()=>qa.pose()[0]===1)
 if(sign===1){
 await p.click('[aria-label="Kênh sau"]')
 await p.waitForFunction(()=>qa.pose()[5])
 const a=await pose()
 if(a[0]!==1||Math.abs(a[3])>.85||a[4]>-.25)throw Error(a)
 await p.screenshot({path:'.tour-tools/remote-'+i+'.png'})
 await p.waitForFunction(()=>qa.pose()[0]===0)
 await rest()
 await p.keyboard.press(']')
 await p.waitForFunction(()=>qa.pose()[0]>.5)
 await p.keyboard.press('=')
 await p.waitForFunction(()=>qa.pose()[0]===0)
 await rest()
 await p.keyboard.press('Escape')
 await p.waitForSelector('#tvControls')
 }
 await p.keyboard.press('e')
 await p.waitForFunction(()=>qa.state()[2]===-1)
 await p.waitForFunction(()=>qa.pose()[0]===0)
 await rest()
 console.log(i,sign,'OK')
 }
 }
 }
 }finally{await b.close()}
})()
