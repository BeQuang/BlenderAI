const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
let src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
src=src.replace("updateRemote(dt);sky(dt)","updateRemote(dt);sky(dt);if(window.trayView&&lotusTray?.parent){c.position.copy(oilLamp.position).add(new T.Vector3(-.12,.19,.32));c.lookAt(oilLamp.position.clone().add(new T.Vector3(0,.12,0)))}")
const js=es.buildSync({stdin:{contents:src+`
window.qa={mounted:()=>!!oilLamp.parent,lit:()=>oilFlame.visible&&oilGlow.visible,async inspect(far){
 window.trayView=true
 const lod=(await new GLTFLoader().parseAsync(decodeModel(far).buffer,'')).scene
 for(const obj of [oilLamp,lod]){
  if(!obj.getObjectByName('Chimney').material.transparent||!obj.getObjectByName('Flame').material.emissiveIntensity)throw Error('material')
 }
 const b=new T.Box3().setFromObject(oilLamp.getObjectByName('Chimney'))
 const base=new T.Box3().setFromObject(oilLamp.getObjectByName('Thân'))
 if(base.min.x<a.w/2-1.97||base.min.z<a.d/2-2.595||base.max.z>a.d/2-2.082)throw Error('clearance')
 if(window.demoFar){
  lod.position.copy(oilLamp.position)
  s.add(lod)
  oilLamp.visible=false
 }
 return [base.min.y-a.levels[0],b.max.y-base.min.y,s.children.filter(o=>o.getObjectByName('Wick')).length]},channel(){return [screen.userData.channel,screen.material.map.uuid,screen.material.map.version]},approach(sign){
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


 const far=fs.readFileSync('mo-hinh-xa/viet-nam-26/den/den-dau-hot-vit.glb').toString('base64')
 const [base,height,count]=await p.evaluate(data=>qa.inspect(data),far)
 console.log(i,base,height,count)
 if(Math.abs(base-.426)>.001||Math.abs(height-.232)>.001||count!==1)throw Error('dimensions')
 await p.waitForTimeout(240)
 await p.screenshot({path:'.tour-tools/oil-day-'+i+'.png'})
 await p.keyboard.press('n')
 await p.waitForFunction(()=>qa.lit())
 await p.waitForTimeout(800)
 await p.screenshot({path:'.tour-tools/oil-night-'+i+'.png'})
 await p.keyboard.press('n')
 await p.waitForFunction(()=>!qa.lit())
 if(i===3){
 await p.evaluate(data=>{window.demoFar=true;return qa.inspect(data)},far)
 await p.waitForTimeout(500)
 await p.screenshot({path:'.tour-tools/oil-far.png'})
 }
 }
 await p.selectOption('#place','4')
 await p.waitForSelector('text=Trước cửa')
 if(await p.evaluate(()=>qa.mounted()))throw Error('leak')
 }finally{await b.close()}
})()
