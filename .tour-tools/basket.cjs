const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
let src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
src=src.replace("updateRemote(dt);sky(dt)","updateRemote(dt);sky(dt);if(window.trayView&&marketBasket?.parent){c.position.copy(marketBasket.position).add(new T.Vector3(.64,.72,.29));c.lookAt(marketBasket.position.clone().add(new T.Vector3(0,.23,0)))}")
const js=es.buildSync({stdin:{contents:src+`
window.qa={mounted:()=>!!marketBasket.parent,async inspect(far){
 window.trayView=true
 const lod=(await new GLTFLoader().parseAsync(decodeModel(far).buffer,'')).scene
 const anchor=marketBasket.getObjectByName('ProduceBase')
 const green=anchor.parent
 const b=new T.Box3().setFromObject(marketBasket)
 const base=marketBasket.position
 const ray=new T.Raycaster(base.clone().add(new T.Vector3(0,.03,0)),new T.Vector3(0,-1,0))
 const seat=ray.intersectObject(model)[0]
 const edge=b.min.z+a.d/2-3.01
 if(edge<.005||Math.abs(base.y-seat.point.y)>.001||Math.abs(anchor.getWorldPosition(new T.Vector3()).y-base.y-.228)>.001)throw Error('placement')
 if(window.demoFar){
  lod.position.copy(green.position)
  marketBasket.add(lod)
  green.visible=false
 }
 return [base.y-a.levels[0],b.max.y-base.y,s.children.filter(o=>o.getObjectByName('ProduceBase')).length,edge]},channel(){return [screen.userData.channel,screen.material.map.uuid,screen.material.map.version]},approach(sign){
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


 const far=fs.readFileSync('mo-hinh-xa/viet-nam-26/mon-an/rau-cu-cho-sang.glb').toString('base64')
 const [base,height,count,edge]=await p.evaluate(data=>qa.inspect(data),far)
 console.log(i,base,height,count,edge)
 if(Math.abs(base-.457)>.001||Math.abs(height-.4455)>.001||count!==1)throw Error('dimensions')
 await p.waitForTimeout(240)
 await p.screenshot({path:'.tour-tools/basket-'+i+'.png'})
 if(i===3){
 await p.evaluate(data=>{window.demoFar=true;return qa.inspect(data)},far)
 await p.waitForTimeout(500)
 await p.screenshot({path:'.tour-tools/basket-far.png'})
 }
 }
 await p.selectOption('#place','4')
 await p.waitForSelector('text=Trước cửa')
 if(await p.evaluate(()=>qa.mounted()))throw Error('leak')
 }finally{await b.close()}
})()


