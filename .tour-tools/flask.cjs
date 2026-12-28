const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
let src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
src=src.replace("updateRemote(dt);sky(dt)","updateRemote(dt);sky(dt);if(window.trayView&&rattanFlask?.parent){c.position.copy(rattanFlask.position).add(new T.Vector3(.24,.36,.47));c.lookAt(rattanFlask.position.clone().add(new T.Vector3(.02,.16,0)))}")
const js=es.buildSync({stdin:{contents:src+`
window.qa={mounted:()=>!!rattanFlask.parent,async inspect(far){
 window.trayView=true
 const lod=(await new GLTFLoader().parseAsync(decodeModel(far).buffer,'')).scene
 for(const obj of [rattanFlask,lod]){
  if(!obj.getObjectByName('FlaskGrip')||!obj.getObjectByName('FlaskMouth'))throw Error('anchors')
 }
 const b=new T.Box3().setFromObject(rattanFlask)
 const edge=Math.min(1.33-b.max.x,3.01-a.d/2-b.max.z)
 if(edge<.025||b.min.z+a.d/2<2.81||b.min.x<1.10)throw Error('clearance '+edge)
 if(window.demoFar){
  lod.position.copy(rattanFlask.position)
  s.add(lod)
  rattanFlask.visible=false
 }
 return [b.min.y-a.levels[0],b.max.y-b.min.y,s.children.filter(o=>o.getObjectByName('FlaskGrip')).length,edge]},channel(){return [screen.userData.channel,screen.material.map.uuid,screen.material.map.version]},approach(sign){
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


 const far=fs.readFileSync('mo-hinh-xa/viet-nam-26/vat-pham/binh-thuy-boc-may.glb').toString('base64')
 const [base,height,count,edge]=await p.evaluate(data=>qa.inspect(data),far)
 console.log(i,base,height,count,edge)
 if(Math.abs(base-.751)>.001||Math.abs(height-.319)>.001||count!==1)throw Error('dimensions')
 await p.waitForTimeout(240)
 await p.screenshot({path:'.tour-tools/flask-'+i+'.png'})
 if(i===3){
 await p.evaluate(data=>{window.demoFar=true;return qa.inspect(data)},far)
 await p.waitForTimeout(500)
 await p.screenshot({path:'.tour-tools/flask-far.png'})
 }
 }
 await p.selectOption('#place','4')
 await p.waitForSelector('text=Trước cửa')
 if(await p.evaluate(()=>qa.mounted()))throw Error('leak')
 }finally{await b.close()}
})()

