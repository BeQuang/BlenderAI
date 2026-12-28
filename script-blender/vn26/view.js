import * as T from 'three'
import {OrbitControls} from '../../trang-xem/thu-vien/addons/controls/OrbitControls.js'
import {GLTFLoader} from '../../trang-xem/thu-vien/addons/loaders/GLTFLoader.js'
const el=id=>document.getElementById(id),{rows,groups}=window.catalog,dialog=el('detail')
let far=false,current,renderer,camera,controls,scene,mixer,prev=0,frame,token=0,playing=true,dark=false,wires,hemi,sun
const clean=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replaceAll('đ','d')
const num=n=>n.toLocaleString('vi-VN')
const src=(x,l)=>'../../'+(l?'mo-hinh-xa':'mo-hinh')+'/viet-nam-26/'+x.key+'.glb'
for(const [id,name] of Object.entries(groups))el('category').add(new Option(name,id))
function list(){
 const cards=el('cards'),cat=el('category').value,q=clean(el('query').value.trim())
 cards.replaceChildren()
 for(const x of rows){
 if(cat&&cat!==x.group||!clean(x.title+' '+groups[x.group]+' '+x.key+' '+x.brands.join(' ')).includes(q))continue
 const b=document.createElement('button'),k=Number(far)
 b.innerHTML='<img loading="lazy" alt="" src="../../anh-chup/viet-nam-26/'+x.key+(far?'-xa':'')+'.png"><article><b>'+x.title+'</b><span>'+groups[x.group]+' · '+num(x.tri[k])+' tam giác</span></article>'
 b.onclick=()=>openModel(x,far);cards.append(b)
 }
 el('count').textContent=cards.childElementCount+' / '+rows.length+' mẫu'
}
el('query').oninput=el('category').onchange=list
el('distance').onclick=()=>{far=!far;el('distance').textContent=far?'Xem bản gần':'Xem bản xa';list()}
function dispose(){
 cancelAnimationFrame(frame);controls?.dispose();mixer?.stopAllAction();mixer=null
 scene?.traverse(o=>{o.geometry?.dispose();if(o.material)for(const m of [o.material].flat()){m.map?.dispose();m.dispose()}})
 sun?.dispose()
}
function light(){
 scene.background.set(dark?0x19293f:0xe3ecea);hemi.intensity=dark?.55:1.8;sun.intensity=dark?.86:2.3;sun.color.set(dark?0xa1caff:0xffefd4)
 el('night').textContent=dark?'Ban ngày':'Ban đêm'
}
function resize(){
 const {clientWidth:w,clientHeight:h}=el('stage')
 if(!camera||!w||!h)return
 camera.aspect=w/h;camera.updateProjectionMatrix();renderer.setSize(w,h)
}
window.onresize=resize
function draw(now){
 frame=requestAnimationFrame(draw)
 if(playing)mixer?.update(Math.min(.05,(now-prev)/1000))
 prev=now;controls.update();renderer.render(scene,camera)
}
function openModel(x,l){
 dispose();current=x;const t=++token,k=+l
 if(!dialog.open)dialog.showModal()
 el('name').textContent=x.title;el('group').textContent=groups[x.group];el('status').textContent='Đang nạp…'
 el('blend').href='../../file-blender/viet-nam-26/'+x.key+'.blend'
 el('glb').href=src(x,l);el('near').classList.toggle('on',!l);el('far').classList.toggle('on',l)
 el('motion').hidden=true;el('collision').classList.remove('on')
 const s=document.createElement('script')
 s.src='data/'+x.key+(l?'-xa':'')+'.js'
 s.onerror=()=>el('status').textContent='Thiếu dữ liệu xem trước.'
 s.onload=async()=>{
 s.remove();if(t!==token)return
 try{
 const bytes=Uint8Array.from(atob(window.packed),c=>c.charCodeAt(0));window.packed=''
 const buf=await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
 const g=await new GLTFLoader().parseAsync(buf,'')
 if(t!==token)return
 if(!renderer){renderer=new T.WebGLRenderer({antialias:true});renderer.setPixelRatio(Math.min(devicePixelRatio,1.5));renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap;el('stage').append(renderer.domElement)}
 scene=new T.Scene();scene.background=new T.Color();scene.add(g.scene)
 const bounds=new T.Box3().setFromObject(g.scene,true),center=bounds.getCenter(new T.Vector3()),size=bounds.getSize(new T.Vector3()),d=size.length()
 camera=new T.PerspectiveCamera(35,1,d*.001,d*50);resize()
 camera.position.copy(center).addScaledVector(new T.Vector3(.55,.41,1).normalize(),1.72*d/Math.min(1,camera.aspect))
 controls=new OrbitControls(camera,renderer.domElement);controls.target.copy(center);controls.minDistance=d*.045;controls.maxDistance=d*8;controls.enableDamping=true
 hemi=new T.HemisphereLight(0xf5fbff,0xffe9d0);sun=new T.DirectionalLight()
 sun.position.copy(center).addScaledVector(new T.Vector3(-1,2,1.3),d);sun.target.position.copy(center)
 Object.assign(sun.shadow.camera,{left:-d,right:d,top:d,bottom:-d,near:d*.001,far:d*6});sun.shadow.camera.updateProjectionMatrix()
 sun.shadow.mapSize.set(1024,1024);sun.shadow.normalBias=d*.001;sun.shadow.bias=-.0001;sun.castShadow=true
 g.scene.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}})
 const floor=new T.Mesh(new T.CircleGeometry(d*.8,64),new T.MeshStandardMaterial({color:0xb8cdca}));floor.rotation.x=-Math.PI/2;floor.position.copy(center);floor.position.y=bounds.min.y-d*.001;floor.receiveShadow=true
 wires=new T.Group()
 for(const [[a,b,c],[w,h,z]] of x.colliders){const o=new T.Mesh(new T.BoxGeometry(w,z,h),new T.MeshBasicMaterial({color:0xe55c28,transparent:true,opacity:.38,depthTest:false}));o.position.set(a,c,-b);wires.add(o)}
 wires.visible=false;scene.add(sun,sun.target,hemi,floor,wires);light()
 if(g.animations.length){mixer=new T.AnimationMixer(g.scene);mixer.clipAction(g.animations[0]).play();el('motion').hidden=false}
 el('status').textContent=[num(x.tri[k])+' tam giác',num(Math.round(x.bytes[k]/1024))+' KB',[size.x,size.z,size.y].map(v=>v.toFixed(2)).join(' × ')+' m',x.automatic?'Va chạm theo hộp bao':'Va chạm từng phần'].join('   ·   ')
 draw(performance.now())
 }catch(e){el('status').textContent=e.message;console.error(e)}
 }
 document.head.append(s)
}
el('night').onclick=()=>{dark=!dark;light()}
el('motion').onclick=()=>{playing=!playing;el('motion').textContent=playing?'Tạm dừng':'Tiếp tục'}
el('collision').onclick=()=>{wires.visible=!wires.visible;el('collision').classList.toggle('on',wires.visible)}
el('near').onclick=()=>openModel(current,false)
el('far').onclick=()=>openModel(current,true)
el('close').onclick=()=>dialog.close()
dialog.onclose=()=>{token++;dispose()}
list()
const requestedKey=new URLSearchParams(location.search).get('model')
const requested=rows.find(row=>row.key===requestedKey)
if(requested)openModel(requested,false)
