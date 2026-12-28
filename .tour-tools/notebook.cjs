const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const close=src.replace("updateRemote(dt);sky(dt)","updateRemote(dt);sky(dt);if(window.zoomBook&&studyBook?.parent){c.position.copy(studyBook.position).add(new T.Vector3(.02,.175,-.11));c.lookAt(studyBook.position)}")
const js=es.buildSync({stdin:{contents:close+`
window.qa={
 state(){return [!!studyBook?.parent,!!studyLamp?.parent,!!studySpot.parent&&studySpot.visible]},
 pose(){
  const base=studyBook.position
  x=1.13;y=-base.z+1.17;pitch=-.49;yaw=Math.PI
  if(blocked(x,y,rects))throw Error('blocked')
  const b=new T.Box3().setFromObject(studyBook,true)
  if(Math.abs(b.min.y-base.y)>.0001||b.max.z>a.d/2-0.9||b.min.z<a.d/2-1.49||b.max.x>1.49||b.min.x<fan.position.x+.25)throw Error('desk bounds')
  for(let k=0;k<16;k++){
   const t=k*Math.PI/8
   const ray=new T.Raycaster(base.clone().add(new T.Vector3(.132*Math.cos(t),.015,.093*Math.sin(t))),new T.Vector3(0,-1,0))
   const hit=ray.intersectObject(model)[0]
   if(!hit||Math.abs(hit.point.y-base.y)>.0005)throw Error('foot')
  }
  b.min.y+=.001
  for(const root of [model,studyLamp,fan])root.traverse(o=>{
   if(!o.isMesh)return
   const g=o.geometry,p=g.attributes.position,idx=g.index,tri=new T.Triangle()
   for(let i=0;i<(idx?idx.count:p.count);i+=3){
    ;[tri.a,tri.b,tri.c].forEach((v,k)=>v.fromBufferAttribute(p,idx?idx.getX(i+k):i+k).applyMatrix4(o.matrixWorld))
    if(b.intersectsTriangle(tri))throw Error('intersection '+o.name)
   }
  })
 },
sample(){
  r.render(s,c)
  const gl=r.getContext(),w=gl.drawingBufferWidth,h=gl.drawingBufferHeight
  const t=studySpot.target.getWorldPosition(new T.Vector3()).project(c)
  const buf=new Uint8Array(4*16*16)
  gl.readPixels(Math.floor((1+t.x)*w/2)-8,Math.floor((1+t.y)*h/2)-8,16,16,gl.RGBA,gl.UNSIGNED_BYTE,buf)
  return buf.reduce((a,v,i)=>a+(i%4===3?0:v),0)/768
 }
}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({hasTouch:true,viewport:{width:1140,height:780}})
 p.setDefaultTimeout(5000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')
 const floor=async n=>{
  await p.selectOption('#floor',''+n)
  await p.click('#go')
  if(n)await p.evaluate(()=>qa.pose())
  await p.waitForTimeout(160)
 }
 const state=()=>p.evaluate(()=>qa.state())
 const sample=()=>p.evaluate(()=>qa.sample())
 if(i===1)await p.keyboard.press('n')
 for(let f=1;f<=i;f++){
  await floor(f)
  if((await state()).join()!=='true,true,false')throw Error('initial')
  await p.keyboard.press('l')
  await p.waitForTimeout(400)
  const dark=await sample()
  if(f===1)await p.keyboard.press('j')
  else await p.click('text=J · Bật đèn học')
  await p.waitForTimeout(150)
  const lit=await sample()
  console.log(i,f,dark,lit)
  if(lit<dark+8)throw Error('light')
  if(f===1){
   await p.evaluate(()=>window.zoomBook=true)
   await p.waitForTimeout(250)
   await p.screenshot({path:'.tour-tools/notebook-'+i+'.png'})
   await p.evaluate(()=>window.zoomBook=false)
  }
 }
 await floor(0)
 if((await state()).some(Boolean))throw Error('leak')
 await floor(1)
 if(!(await state())[2])throw Error('memory')
 }
 await p.selectOption('#place','4')
 await p.waitForSelector('text=Trước cửa')
 if((await p.evaluate(()=>qa.state())).some(Boolean))throw Error('switch')
 }finally{await b.close()}
})()
