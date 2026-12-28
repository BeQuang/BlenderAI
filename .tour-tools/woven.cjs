const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
let src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
src=src.replace("updateRemote(dt);sky(dt)","updateRemote(dt);sky(dt);if(window.trayView&&lotusTray?.parent){c.position.copy(wovenFan.position).add(new T.Vector3(.08,.48,.24));c.lookAt(wovenFan.position.clone().add(new T.Vector3(.06,0,-.035)))}")
const js=es.buildSync({stdin:{contents:src+`
window.qa={mounted:()=>!!wovenFan.parent,inspect(){
 const box=o=>new T.Box3().setFromObject(o)
 const aabb=box(lotusTray),ctrl=box(remote)
 window.trayView=true
 const fan=wovenFan.getObjectByProperty('isMesh',true)
 const pos=fan.geometry.attributes.position
 const p=new T.Vector3()
 let edge=Infinity,gap=Infinity
 for(let i=0;i<pos.count;i++){
  p.fromBufferAttribute(pos,i).applyMatrix4(fan.matrixWorld)
  edge=Math.min(edge,.28-Math.abs(p.x-a.w/2+1.69),.545-Math.abs(p.z-a.d/2+2.05))
  gap=Math.min(gap,ctrl.distanceToPoint(p),aabb.distanceToPoint(p))
 }
 if(edge<.004||gap<.006)throw Error('clearance '+edge+' '+gap)
 return [gap,box(wovenFan).min.y-a.levels[0],s.children.filter(o=>o.getObjectByName('FanGrip')).length,edge]},channel(){return [screen.userData.channel,screen.material.map.uuid,screen.material.map.version]},approach(sign){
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

 const result=await p.evaluate(()=>qa.inspect())
 console.log(i,result)
 if(result[0]<.005||Math.abs(result[1]-.426)>.001||result[2]!==1)throw Error('placement')
 await p.waitForTimeout(350)
 await p.screenshot({path:'.tour-tools/woven-'+i+'.png'})
 }
 await p.selectOption('#place','4')
 await p.waitForSelector('text=Trước cửa')
 if(await p.evaluate(()=>qa.mounted()))throw Error('leak')
 }finally{await b.close()}
})()

