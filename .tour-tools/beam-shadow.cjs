const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.probe=()=>{
 const door=doors[0],z=-door.v
 c.position.set(door.u,1.45,z+1.6);c.rotation.set(0,0,0)
 setBeam(true);refreshBeam()
 const gl=r.getContext(),original=gl.drawElements
 let draws=0
 gl.drawElements=function(...args){draws++;return original.apply(this,args)}
 function count(on,fresh){
  beam.castShadow=on;beam.shadow.needsUpdate=fresh
  draws=0;r.render(s,c);return draws
 }
 const baseline=count(false,false),fresh=count(true,true),cached=count(true,false)
 yaw+=.1;c.rotation.y=.1;refreshBeam()
 const changed=beam.shadow.needsUpdate
 c.rotation.y=0;refreshBeam()
 gl.drawElements=original
 const panel=new T.Mesh(new T.PlaneGeometry(.5,.5),new T.MeshStandardMaterial({color:0xffffff}))
 panel.position.set(door.u,1.45,z-.8);s.add(panel)
 const cam=new T.PerspectiveCamera(35,1,.01,3)
 cam.position.set(door.u,1.45,z-.4)
 const rt=new T.WebGLRenderTarget(16,16)
 r.setRenderTarget(rt)
 ambient.intensity=light.intensity=bulb.intensity=0
 function read(receive){
  panel.receiveShadow=receive
  r.render(s,cam)
  const sample=new Uint8Array(4)
  r.readRenderTargetPixels(rt,8,8,1,1,sample)
  return sample[0]
 }
 const unshadowed=read(false),closed=read(true)
 door.open=true;updateDoors(1)
 const opened=read(true)
 r.setRenderTarget(null);rt.dispose();s.remove(panel)
 return {baseline,fresh,cached,changed,unshadowed,closed,opened}
}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:950,height:600}})
 p.setDefaultTimeout(9000)
 p.on('pageerror',console.log)
 p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,300))})
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 for(const i of [1,2,3]){
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')
 const result=await p.evaluate(()=>probe())
 console.log(i,result)
 const {baseline,fresh,cached,changed,closed,opened,unshadowed}=result
 if(!(fresh>cached&&cached===baseline&&changed&&closed<unshadowed*.15&&opened>unshadowed*.8))process.exitCode=1
 }
 }finally{await b.close()}
})()
