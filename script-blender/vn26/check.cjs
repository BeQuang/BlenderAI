// Run with playwright-core in NODE_PATH. Read local files only.
const {chromium}=require('playwright-core'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url')
const root=path.resolve(__dirname,'../..'), url=p=>pathToFileURL(path.join(root,p)).href
const out=path.join(root,'anh-chup/viet-nam-26'),src=path.join(root,'mo-hinh/viet-nam-26')
const base=['nha-cua/nha-o/nha-cap-bon-ngoi-that','nha-cua/nha-o/nha-ong-que-that','nha-cua/cua-hang/pho-que-tap-hoa-that','xe-co/xe-may-xe-dap/xe-so-que','nhan-vat/nguoi-that/_nhe/thanh-quang-moi']
;(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true,args:['--allow-file-access-from-files','--disable-background-timer-throttling','--disable-frame-rate-limit']})
 try{
 const page=await browser.newPage()
 page.on('pageerror',e=>console.error(e))
 await page.goto(url('script-blender/vn26/API.md'))
 await page.setContent('<!DOCTYPE html><script type="importmap">'+JSON.stringify({imports:{three:url('trang-xem/thu-vien/three.module.js')}})+'</script>')
 await page.evaluate(async ([loader,inst])=>{
 const {staticBatch}=await import(inst)
 const T=await import('three'),L=new (await import(loader)).GLTFLoader()
 const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true})
 r.setSize(480,384); r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap
 const gl=r.getContext(),ex=gl.getExtension('WEBGL_debug_renderer_info')
 window.gpu=ex?gl.getParameter(ex.UNMASKED_RENDERER_WEBGL):'WebGL'
 window.draw=async(files,far,mode)=>{
 const scene=new T.Scene(),sun=new T.DirectionalLight(0xfff1d6,2.25),hemi=new T.HemisphereLight(0xf7fbff,0xffeade,1.78)
 scene.background=new T.Color(0xe4edeb);scene.add(sun,hemi)
 let group=new T.Group(),offset=0,metrics=[]
 scene.add(group)
 for(const file of files){
 const g=await L.loadAsync(file),obj=g.scene
 const bb=new T.Box3().setFromObject(obj,true),sz=bb.getSize(new T.Vector3())
 if(!Number.isFinite(sz.length())||sz.length()<=0)throw Error(file)
 metrics.push({size:sz.toArray(),min:bb.min.toArray(),clips:g.animations.length})
 obj.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}})
 if(g.animations.length){const mix=new T.AnimationMixer(obj);mix.clipAction(g.animations[0]).play();mix.update(.25);mix.stopAllAction()}
 if(files.length>1){obj.position.x+=offset-bb.min.x;offset+=sz.x+.55;obj.position.z-=bb.max.z}
 group.add(obj)
 }
 const bounds=new T.Box3().setFromObject(group,true),target=bounds.getCenter(new T.Vector3()),size=bounds.getSize(new T.Vector3()),d=size.length()
 const cam=new T.OrthographicCamera(-d,d,d,-d,d*.001,d*12)
 cam.position.copy(target).addScaledVector(new T.Vector3(.54,mode==='eye'?.045:.395,1).normalize(),d*3)
 cam.lookAt(target);cam.updateMatrixWorld()
 const rect=new T.Box3()
 group.traverse(o=>{if(o.isMesh){const pos=o.geometry.attributes.position,p=new T.Vector3();for(let i=0;i<pos.count;i++){o.getVertexPosition(i,p);rect.expandByPoint(p.applyMatrix4(o.matrixWorld).applyMatrix4(cam.matrixWorldInverse))}}})
 const span=Math.max((rect.max.x-rect.min.x)/1.25,rect.max.y-rect.min.y)*.59
 const cx=(rect.max.x+rect.min.x)/2,cy=(rect.max.y+rect.min.y)/2
 Object.assign(cam,{left:cx-span*1.25,right:cx+span*1.25,bottom:cy-span,top:cy+span});cam.updateProjectionMatrix()
 sun.position.copy(target).addScaledVector(new T.Vector3(-1,2,1.4),d)
 sun.target.position.copy(target);scene.add(sun.target);sun.castShadow=true
 Object.assign(sun.shadow.camera,{left:-d,right:d,top:d,bottom:-d,near:.001*d,far:6*d});sun.shadow.camera.updateProjectionMatrix()
 sun.shadow.mapSize.set(1024,1024);sun.shadow.normalBias=d*.001;sun.shadow.bias=-.00012
 const floor=new T.Mesh(new T.PlaneGeometry(d*15,d*15),new T.MeshStandardMaterial({color:0xcad9d7}));floor.rotation.x=-Math.PI/2;floor.position.y=bounds.min.y-.001*d;floor.receiveShadow=true;scene.add(floor)
 if(files.length>1){const grid=new T.GridHelper(64,64,0x496662,0x849999);grid.position.y=floor.position.y+.001;scene.add(grid)}
 r.render(scene,cam)
 const image=r.domElement.toDataURL(),stat={metrics,tri:r.info.render.triangles,calls:r.info.render.calls}
 if(mode==='bench'||mode==='batch'){
 r.shadowMap.enabled=false;sun.castShadow=false;r.setSize(1280,720)
 group.removeFromParent()
 const grid=new T.Group();scene.add(grid)
 const locs=Array.from({length:100},(_,i)=>new T.Matrix4().makeTranslation((i%10-4.5)*d,0,(Math.floor(i/10)-4.5)*d))
 if(mode==='batch')grid.add(staticBatch(T,group,locs))
 else for(const loc of locs){const clone=group.clone();clone.applyMatrix4(loc);grid.add(clone)}
 Object.assign(cam,{left:-10*d,right:10*d,bottom:-5.625*d,top:5.625*d,far:40*d})
 cam.position.copy(target).addScaledVector(new T.Vector3(0,12,14),d);cam.lookAt(target);cam.updateProjectionMatrix()
 const times=[]
 for(let i=0;i<36;i++){let t=performance.now();grid.rotation.y=i*.005;r.render(scene,cam);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));if(i>=6)times.push(performance.now()-t)}
 times.sort((a,b)=>a-b);stat.test={median:times[15],p95:times[28],calls:r.info.render.calls,tri:r.info.render.triangles,gpu:window.gpu}
 r.setSize(480,384);r.shadowMap.enabled=true
 }
 scene.traverse(o=>{if(o.isMesh||o.isLine){o.geometry.dispose();for(const m of [o.material].flat()){m.map?.dispose();m.dispose()}}});sun.dispose()
 return {image,stat}
 }
 },[url('trang-xem/thu-vien/addons/loaders/GLTFLoader.js'),url('script-blender/vn26/instances.mjs')])
 console.log(await page.evaluate(()=>window.gpu))
 async function save(files,key,far=false,mode=''){
 const f=path.join(out,key+(far?'-xa':'')+mode)
 fs.mkdirSync(path.dirname(f),{recursive:true})
 const {image,stat}=await page.evaluate(a=>window.draw(...a),[files,far,mode])
 fs.writeFileSync(f+'.png',Buffer.from(image.split(',')[1],'base64'));fs.writeFileSync(f+'.json',JSON.stringify(stat))
 console.log(key,far,stat.test||stat.tri)
 }
 if(process.argv.includes('base')){
 for(const [i,file] of base.slice(0,4).entries())for(const far of [false,true]){
 const p=(far?'mo-hinh-xa/':'mo-hinh/')+file+'.glb'
 if(fs.existsSync(p))for(const mode of ['','eye'])await save([url(p),url('mo-hinh/'+base[4]+'.glb')],'chuan/'+i,far,mode)
 }
 }else for(const file of fs.readdirSync(src,{recursive:true}).filter(f=>f.endsWith('.glb'))){
 const key=file.slice(0,-4).replaceAll('\\','/')
 if(!new RegExp(process.argv[2]||'.').test(key))continue
 for(const far of [false,true]){
 const p=(far?'mo-hinh-xa/':'mo-hinh/')+'viet-nam-26/'+key+'.glb'
 const mode=process.argv[3]||''
 const dest=path.join(out,key+(far?'-xa':'')+mode+'.png')
 if(!mode&&fs.existsSync(dest)&&fs.statSync(dest).mtimeMs>fs.statSync(p).mtimeMs)continue
 await save([url(p)],key,far,mode)
 }
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
