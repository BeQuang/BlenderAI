const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
let src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
src=src.replace("updateRemote(dt);sky(dt)","updateRemote(dt);sky(dt);if(window.trayView&&limeBoard?.parent){c.position.copy(limeBoard.position).add(new T.Vector3(.065,.30,-.19));c.lookAt(limeBoard.position.clone().add(new T.Vector3(0,.02,0)))}")
const js=es.buildSync({stdin:{contents:src+`
window.qa={mounted:()=>!!limeBoard.parent,async inspect(far){
 window.trayView=true
 const lod=(await new GLTFLoader().parseAsync(decodeModel(far).buffer,'')).scene
 if(window.demoFar){
  lod.position.copy(limeBoard.position)
  limeBoard.removeFromParent()
  limeBoard=lod
  s.add(lod)
 }
 const b=new T.Box3().setFromObject(limeBoard),base=limeBoard.position
 if(!limeBoard.getObjectByName('KnifeGrip')||!limeBoard.getObjectByName('BoardTop'))throw Error('anchor')
 for(let k=0;k<16;k++){
  const t=k*Math.PI/8
  const ray=new T.Raycaster(base.clone().add(new T.Vector3(.109*Math.cos(t),.01,.109*Math.sin(t))),new T.Vector3(0,-1,0))
  const hit=ray.intersectObject(model)[0]
  if(!hit||Math.abs(hit.point.y-base.y)>.0005)throw Error('table '+k)
 }
 b.min.y+=.0005
 for(const root of [model,breakfast,utensils.scene,rattanFlask,coffeeStation.root]){
  root.updateMatrixWorld()
  root.traverse(o=>{
   if(!o.isMesh)return
   const g=o.geometry,p=g.attributes.position,idx=g.index,tri=new T.Triangle()
   for(let i=0;i<(idx?idx.count:p.count);i+=3){
    ;[tri.a,tri.b,tri.c].forEach((v,k)=>v.fromBufferAttribute(p,idx?idx.getX(i+k):i+k).applyMatrix4(o.matrixWorld))
    if(b.intersectsTriangle(tri))throw Error('intersection '+root.name+' '+JSON.stringify(tri))
   }
  })
 }
 return [base.y-a.levels[0],b.max.y-base.y,s.children.filter(o=>o.getObjectByName('BoardTop')).length,b.min.z+a.d/2-2.29]
}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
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


 const far=fs.readFileSync('mo-hinh-xa/viet-nam-26/vat-pham/thot-go-dao-chanh.glb').toString('base64')
 const [base,height,count,edge]=await p.evaluate(data=>qa.inspect(data),far)
 console.log(i,base,height,count,edge)
 if(Math.abs(base-.75)>.001||Math.abs(height-.0502)>.001||count!==1||edge<.015)throw Error('dimensions')
 await p.waitForTimeout(240)
 await p.screenshot({path:'.tour-tools/board-'+i+'.png'})
 if(i===3){
 await p.evaluate(data=>{window.demoFar=true;return qa.inspect(data)},far)
 await p.waitForTimeout(500)
 await p.screenshot({path:'.tour-tools/board-far.png'})
 }
 }
 await p.selectOption('#place','4')
 await p.waitForSelector('text=Trước cửa')
 if(await p.evaluate(()=>qa.mounted()))throw Error('leak')
 }finally{await b.close()}
})()


