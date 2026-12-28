const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={clock(){
 const q=wallClock
 if(!q)throw Error('missing clock')
 const b=new T.Box3().setFromObject(q.root)
 const center=q.root.getObjectByName('Mount').getWorldPosition(new T.Vector3())
 x=center.x+1.05;y=-center.z;yaw=Math.PI/2;pitch=Math.atan2(.58,1.05)
 c.fov=36;c.updateProjectionMatrix()
 return [center.x+a.w/2,center.y-a.levels[0],b.min.x-center.x,b.min.y-a.levels[0]-1.795]
},testTime(utc){
 const old=Date.now
 try{
 Date.now=()=>Date.parse(utc);updateClock()
 const q=wallClock
 return [q.hour,q.minute,q.second].map(m=>{
 const pos=m.geometry.attributes.position
 const tip=new T.Vector3()
 for(let i=0;i<pos.count;i++){
 const p=new T.Vector3().fromBufferAttribute(pos,i)
 if(p.length()>.04)tip.add(p)
 }
 tip.applyQuaternion(m.quaternion)
 return (Math.atan2(tip.x,tip.y)*180/Math.PI+360)%360
 })
 }finally{Date.now=old}
},approach(sign){
 const u=sofa.u-.85,v=sofa.v+sign*.92
 if(blocked(u,v,rects))throw Error('blocked '+a.key+' '+level)
 x=u;y=v;yaw=-Math.PI/2;pitch=0
 return [x,y]
},state(){return [x,y,seat?.t??-1,c.position.y-a.levels[level]]}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:950,height:600}})
 p.setDefaultTimeout(15000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')

 const info=await p.evaluate(()=>qa.clock())
 console.log(i,info)
 if(Math.abs(info[2])>.001||info[3]<.1)throw Error('mount')
 await p.waitForTimeout(300)
 if(i===1)await p.screenshot({path:'.tour-tools/clock.png'})
 const angles=await p.evaluate(()=>qa.testTime('2026-12-27T20:30:15Z'))
 console.log(angles)
 if(angles.some((v,j)=>Math.abs(v-[105.125,181.5,90][j])>.01))throw Error('hands')
 const midnight=await p.evaluate(()=>qa.testTime('2026-12-27T17:00:00Z'))
 if(midnight.some(v=>Math.min(v,360-v)>.01))throw Error('midnight')
 }
 await p.selectOption('#place','0')
 await p.waitForSelector('text=Trước cửa')
 }finally{await b.close()}
})()
