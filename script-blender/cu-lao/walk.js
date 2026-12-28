const actors=AVATARS,zones=__ZONES__,actor=$('actor');
for(const name of Object.keys(actors))actor.add(new Option(name,name));
const player=new T.Group(),keys=new Set(),ray=new T.Raycaster(),nearby=[],solids=[];
scene.add(player);
model.updateMatrixWorld(true);
model.traverse(o=>{
 if(!o.isMesh || o.name.startsWith('BS_') || /^(dua|cay|tre|chuoi|Dây|Ruộng)/.test(o.name))return;
 const box=new T.Box3().setFromObject(o);
 if(box.max.y>.45)solids.push({box,o});
});
const floorMeshes=[],floorRay=new T.Raycaster(),downAxis=new T.Vector3(0,-1,0);
model.traverse(o=>{
 if(o.isMesh&&(/^(BS_|Bến|Lối)/.test(o.name)||o.material.name==='cfb48f'||o.material.name==='529451'))floorMeshes.push(o)
});
function stepHeight(){
 floorRay.set(player.position.clone().setY(.38),downAxis);floorRay.far=.68;
 const hit=floorRay.intersectObjects(floorMeshes,false)[0];
 player.position.y=(hit?.point.y??-.12)+.008;
}
let walking=false,mixer,actions,current,wave=0,loadId=0;
async function changeActor(){
 const id=++loadId;
 const gltf=await new GLTFLoader().parseAsync(Uint8Array.from(atob(actors[actor.value]),c=>c.charCodeAt(0)).buffer,'');
 if(id!==loadId)return;
 const body=gltf.scene;
 body.traverse(o=>{if(o.isMesh){o.castShadow=true;o.frustumCulled=false}});
 const bounds=new T.Box3().setFromObject(body,true);
 const scale=1.72/(bounds.max.y-bounds.min.y);
 body.scale.setScalar(scale);body.position.y=-bounds.min.y*scale;
 player.traverse(o=>{if(o.isMesh){o.geometry.dispose();for(const m of [o.material].flat()){
  for(const t of Object.values(m))if(t?.isTexture)t.dispose();m.dispose()
 }o.skeleton?.dispose()}});
 player.clear().add(body);
 mixer=new T.AnimationMixer(body);
 actions=gltf.animations.map(c=>mixer.clipAction(c));
 current=null;wave=0;animate(1);mixer.update(0);
}
function animate(i){
 if(current===actions[i])return;
 current?.fadeOut(.16);current=actions[i];current.reset().fadeIn(.16).play()
}
await changeActor();
actor.onchange=async()=>{await changeActor();if(!walking)view('walk')};
$('walk').onclick=()=>view('walk');
function draw(){if(!walking)renderer.render(scene,cam)}
function setMode(mode){
 sky.visible=mode==="walk"||mode==="front";walking=mode==='walk';player.visible=walking;keys.clear();
 ctrl.enablePan=!walking;ctrl.minDistance=walking?2.4:2;ctrl.maxDistance=walking?12:60000;
 ctrl.maxPolarAngle=walking?1.55:Math.PI*.493;
 $('walk').classList.toggle('active',walking);
 $('hint').hidden=!walking;$('orbitHint').hidden=walking;
 $('hint').textContent='W A S D hoặc mũi tên để đi · Giữ Shift để tăng tốc lên 32 m/s · Kéo chuột để xoay · Cuộn để thu phóng · E vẫy tay · R về ghim · H ẩn/hiện bảng';
 scene.fog=walking?new T.Fog(0xc9e5ed,115,330):null;
 cam.far=walking?350:95000;cam.updateProjectionMatrix();
}
function spawn(p,offset=p.h/2+3.5){
 const dir=new T.Vector3(Math.sin(p.a),0,Math.cos(p.a));
 player.position.set(p.X,p.key==="ben"?-.11:.015,-p.Y).addScaledVector(dir,offset);
 if(p.key==="ben")dir.applyAxisAngle(T.Object3D.DEFAULT_UP,-.86);
 player.rotation.y=Math.atan2(-dir.x,-dir.z);
 stepHeight();ctrl.target.copy(player.position);ctrl.target.y=1.43;
 cam.position.copy(ctrl.target).addScaledVector(dir,p.key==="ben"?8.2:5.6);cam.position.y=p.key==="ben"?3.15:2.24;
 ctrl.update();light.castShadow=true;wave=0;
}
const streets=__STREETS__,travelBox=$('travelBox'),atlas=$('atlas'),ctx=atlas.getContext('2d');
function goPin(i){
 travelBox.close();pin.selectedIndex=i;view('walk');
}
pins.forEach((p,i)=>{
 const b=document.createElement('button');b.textContent=(i+1)+' · '+p.name;
 b.onclick=()=>goPin(i);$('destinations').append(b);
});
function showTravel(){
 keys.clear();travelBox.showModal();
 ctx.fillStyle='#99d5e3';ctx.fillRect(0,0,1230,1080);
 function path(points){
  points.forEach(([x,y],i)=>i?ctx.lineTo(x+680,440-y):ctx.moveTo(x+680,440-y));
 }
 ctx.fillStyle='#c4dcb3';
 for(const poly of zones){ctx.beginPath();poly.forEach(path);ctx.fill('evenodd')}
 ctx.beginPath();streets.forEach(path);ctx.lineJoin=ctx.lineCap='round';
 ctx.strokeStyle='#799486';ctx.lineWidth=10;ctx.stroke();
 ctx.strokeStyle='#fffdf5';ctx.lineWidth=6;ctx.stroke();
 function dot(x,y,r,color){
  ctx.beginPath();ctx.arc(x+680,440-y,r,0,Math.PI*2);ctx.fillStyle=color;ctx.fill();
  ctx.strokeStyle='white';ctx.lineWidth=4;ctx.stroke();
 }
 ctx.font='bold 27px Arial';ctx.textAlign='center';ctx.textBaseline='middle';
 pins.forEach((p,i)=>{
  dot(p.X,p.Y,24,'#125950');ctx.fillStyle='white';ctx.fillText(i+1,p.X+680,441-p.Y);
 });
 dot(player.position.x,-player.position.z,12,'#f26318');
}
$('travel').onclick=showTravel;
$('closeTravel').onclick=()=>travelBox.close();
atlas.onclick=e=>{
 const rect=atlas.getBoundingClientRect();
 const x=(e.clientX-rect.left)*1230/rect.width-680,y=440-(e.clientY-rect.top)*1080/rect.height;
 const i=pins.findIndex(p=>Math.hypot(p.X-x,p.Y-y)<26);
 if(i>=0)return goPin(i);
 let best=Infinity,target;
 for(const line of streets)for(let j=1;j<line.length;j++){
  const [a,b]=line[j-1],dx=line[j][0]-a,dy=line[j][1]-b;
  const t=T.MathUtils.clamp(((x-a)*dx+(y-b)*dy)/(dx*dx+dy*dy),0,1);
  const X=a+t*dx,Y=b+t*dy,d=Math.hypot(x-X,y-Y);
  if(d<best){best=d;target={X,Y,a:Math.atan2(-dx,dy)}}
 }
 if(target){travelBox.close();view('walk');spawn(target,0)}
};
const controls=['KeyW','KeyS','KeyA','KeyD','ArrowUp','ArrowDown','ArrowLeft','ArrowRight','ShiftLeft','ShiftRight','KeyE','KeyR','KeyH'];
window.addEventListener('keydown',e=>{
 if(e.code==='KeyM'&&!e.repeat&&!e.ctrlKey&&!e.metaKey&&!e.altKey){
  e.preventDefault();return travelBox.open?travelBox.close():showTravel()
 }
 if(travelBox.open)return;
 if(!walking||!controls.includes(e.code)||e.ctrlKey||e.metaKey||e.altKey)return;
 if(e.target.tagName==='SELECT'&&e.code.startsWith('Arrow'))return;
 e.preventDefault();keys.add(e.code);
 if(!e.repeat&&e.code==='KeyH'){const panel=document.querySelector('aside');panel.hidden=!panel.hidden}
 if(!e.repeat&&e.code==='KeyR')spawn(pins[pin.selectedIndex]);
 if(!e.repeat&&e.code==='KeyE')wave=actions[2].getClip().duration;
});
window.addEventListener('keyup',e=>keys.delete(e.code));
window.addEventListener('blur',()=>keys.clear());
function inside(r,x,y){
 let hit=false;
 for(let i=0,j=r.length-1;i<r.length;j=i++){
  const [a,b]=r[i],[c,d]=r[j];
  if((b>y)!==(d>y)&&x<(c-a)*(y-b)/(d-b)+a)hit=!hit;
 }
 return hit
}
function free(v){
 const pos=player.position,x=pos.x+v.x,y=-pos.z-v.z;
 if(!zones.some(poly=>inside(poly[0],x,y)&&!poly.slice(1).some(r=>inside(r,x,y))))return false;
 ray.far=v.length()+.34;ray.set(pos,v.clone().normalize());
 for(const h of [.42,1.24]){
  ray.ray.origin.y=h;
  if(ray.intersectObjects(nearby,false).length)return false;
 }
 return true
}
let last=0;
const down=(a,b)=>Number(keys.has(a)||keys.has(b));
function frame(now){
 requestAnimationFrame(frame);
 const dt=Math.min(.08,(now-last)/1000);last=now;
 if(!walking||travelBox.open)return;
 const pos=player.position;
 nearby.length=0;
 for(const {box,o} of solids)if(box.distanceToPoint(pos)<14)nearby.push(o);
 const dx=down('KeyD','ArrowRight')-down('KeyA','ArrowLeft'),dz=down('KeyS','ArrowDown')-down('KeyW','ArrowUp');
 const speed=down('ShiftLeft','ShiftRight')?32:Number($('speed').value);
 const v=new T.Vector3(dx,0,dz).normalize().applyAxisAngle(T.Object3D.DEFAULT_UP,ctrl.getAzimuthalAngle()).multiplyScalar(speed*dt);
 let moving=false;
 if(v.lengthSq()){
  wave=0;player.rotation.y=Math.atan2(v.x,v.z);
  const count=Math.ceil(v.length()/.45);
  v.divideScalar(count);
  for(let n=0;n<count;n++){
   if(!free(v))break;
   pos.add(v);cam.position.add(v);ctrl.target.add(v);moving=true;
  }
 }
 if(moving)stepHeight();
 wave-=dt;animate(moving?0:wave>0?2:1);actions[0].timeScale=speed>3?2.1:1.15;mixer.update(dt);
 light.target.position.copy(pos);light.position.copy(pos).add(new T.Vector3(45,90,55));
 const dist=Math.min(...pins.map(p=>Math.hypot(pos.x-p.X,pos.z+p.Y)));
 const nearest=pins.find(p=>Math.hypot(pos.x-p.X,pos.z+p.Y)===dist);
 $('detail').textContent=(dx||dz)&&!moving?'Có vật cản hoặc đã đến rìa khu vực':nearest.name+' · '+Math.round(dist)+' m';
 const saved=cam.position.clone(),offset=saved.clone().sub(ctrl.target);
 ray.far=offset.length();ray.set(ctrl.target,offset.normalize());
 const hit=ray.intersectObjects(nearby,false)[0];
 if(hit)cam.position.copy(ctrl.target).addScaledVector(offset,Math.max(.55,hit.distance-.18));
 waterTime.value=now*.001;renderer.render(scene,cam);cam.position.copy(saved);
}





