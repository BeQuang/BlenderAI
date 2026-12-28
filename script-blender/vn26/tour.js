import * as T from 'three'
import {GLTFLoader} from '../../trang-xem/thu-vien/addons/loaders/GLTFLoader.js'
const $=id=>document.getElementById(id),r=new T.WebGLRenderer({antialias:true}),c=new T.PerspectiveCamera(70,1,.035,180),s=new T.Scene(),keys=new Set(),ctx=$('map').getContext('2d')
// The render loop polls these controls every frame. Write only on transitions.
function setHidden(el,value){
 const hidden=Boolean(value)
 if(el.hidden!==hidden)el.hidden=hidden
}
function setDisabled(el,value){
 const disabled=Boolean(value)
 if(el.disabled!==disabled)el.disabled=disabled
}
function setLabel(el,value){
 if(el.textContent!==value)el.textContent=value
}
document.body.append(r.domElement)
r.setPixelRatio(Math.min(devicePixelRatio,1.45))
function resize(){r.setSize(innerWidth,innerHeight);c.aspect=innerWidth/innerHeight;c.updateProjectionMatrix()}
resize();onresize=resize
s.background=new T.Color(0xc7e5ef)
const light=new T.DirectionalLight(0xffe7c5,1.85),bulb=new T.PointLight(0xffe6c1,4,7,1.45)
light.position.set(-4,8,5)
const ground=new T.Mesh(new T.PlaneGeometry(150,150),new T.MeshStandardMaterial({color:0x9aa898}))
ground.rotation.x=-Math.PI/2;ground.position.y=-.02
const ambient=new T.HemisphereLight(0xfffaff,0xfde5cd,1.81)
s.add(ambient,light,ground,bulb)
const daySky=s.background.clone(),darkSky=new T.Color(0x192e51)
let night=false, dusk=0, lamps=[]
const off=new Set()
// Decode directly to bytes. Older browsers need an intermediate binary string.
function decodeModel(base64){
 if(typeof Uint8Array.fromBase64==='function')return Uint8Array.fromBase64(base64)
 const binary=atob(base64),bytes=new Uint8Array(binary.length)
 for(let i=0;i<bytes.length;i++)bytes[i]=binary.charCodeAt(i)
 return bytes
}
const fixtures=['lua-cam','chao-kem'].map(name=>new GLTFLoader().parseAsync(
 decodeModel(window.lamps[name]).buffer,'').then(g=>g.scene))
// The selected bay uses one reusable switch on the interior face of the entrance.
const plate=new T.Group()
s.add(plate)
plate.visible=false
function switchPart(parent,w,h,d,z,color){
 const part=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshStandardMaterial({color}))
 part.position.z=z
 parent.add(part)
 return part
}
switchPart(plate,.107,.148,.014,-.008,0x35413f)
switchPart(plate,.099,.14,.008,-.018,0xfff4dc)
switchPart(plate,.071,.094,.004,-.024,0x624c39)
const rocker=switchPart(plate,.064,.087,.014,-.031,0xfff7e6)
const led=switchPart(rocker,.031,.005,.002,-.008,0x223331)
led.position.y=.024
function mountSwitch(){
 const [u,v,w]=a.doors[+$('unit').value]
 const px=u+w/2+.16
 const wall=a.walls[0].find(([l,m,n,p])=>l<=px&&px<=n&&m<=v&&p>v&&p-v<.25)
 plate.visible=true
 plate.position.set(wall?px:u+w/2,a.levels[0]+1.22,wall?-wall[3]:-v-.081)
}
function facingSwitch(){
 if(!model||!plate.visible||flight||level)return false
 const dx=plate.position.x-x, dz=plate.position.z+y
 const dist=Math.hypot(dx,dz)
 return dz>.12&&dist<1.55&&(-Math.sin(yaw)*dx-Math.cos(yaw)*dz)>.88*dist
}
const remoteReady=new GLTFLoader().parseAsync(decodeModel(window.lamps.remote).buffer,'').then(g=>g.scene)
const tv=document.createElement('button')
tv.hidden=true
const channelNames=['Vịnh Hạ Long','Hội An','Mù Cang Chải']
const channels=new Map()
const tvControls=document.createElement('nav')
tvControls.id='tvControls'
tvControls.hidden=true
tvControls.setAttribute('aria-label','Điều khiển TV')
const previous=document.createElement('button'),next=document.createElement('button')
previous.textContent='[ ◀'
next.textContent='▶ ]'
previous.setAttribute('aria-label','Kênh trước')
next.setAttribute('aria-label','Kênh sau')
const channelLabel=document.createElement('span')
channelLabel.setAttribute('aria-live','polite')
tvControls.append(tv,previous,channelLabel,next)
document.body.append(tvControls)
function tune(step){
 if(tvControls.hidden||!screen?.visible||!atTV()||viewBlend)return
 useRemote()
 channels.set(a.key,((channels.get(a.key)||0)+step+channelNames.length)%channelNames.length)
 updateTV()
}
previous.onclick=()=>tune(-1)
next.onclick=()=>tune(1)
function paintChannel(panel,index){
 const map=panel.material.map
 if(panel.userData.channel===index)return
 const g=map.image.getContext('2d')
 g.save()
 if(index===0)paintBay(g)
 if(index===1)paintLanterns(g)
 if(index===2)paintTerraces(g)
 const shade=g.createLinearGradient(0,235,0,368)
 shade.addColorStop(0,'#05172800');shade.addColorStop(1,'#051728e0')
 g.fillStyle=shade;g.fillRect(0,235,640,133)
 g.fillStyle='white';g.font='bold 21px system-ui';g.fillText('VIỆT NAM   /   0'+(index+1),30,45)
 g.font='bold 39px system-ui';g.fillText(channelNames[index],30,330)
 g.restore()
 panel.userData.channel=index
 map.needsUpdate=true
}
function paintLanterns(g){
 const sky=g.createLinearGradient(0,0,0,368)
 sky.addColorStop(0,'#142042');sky.addColorStop(.65,'#945076');sky.addColorStop(1,'#103044')
 g.fillStyle=sky;g.fillRect(0,0,640,368)
 for(let i=0;i<8;i++){
  const x=i*90-26,y=166+12*Math.cos(i*3)
  g.fillStyle=i%2?'#bd5736':'#edab4b';g.fillRect(x,y,89,260-y)
  g.fillStyle='#352039';g.beginPath();g.moveTo(x-9,y);g.lineTo(x+12,y-21);g.lineTo(x+75,y-21);g.lineTo(x+96,y);g.fill()
  for(let j=0;j<3;j++){
   g.fillStyle='#2e2034';g.fillRect(x+9+j*25,y+15,17,239-y)
   g.fillStyle='#ffda70';g.fillRect(x+12+j*25,y+18,11,22)
  }
  for(let j=0;j<9;j++){
   g.fillStyle=j%2?'#fba542':'#ffe383'
   g.fillRect(x+25+Math.sin(j*4+i)*12,265+j*8,43-j*4,3)
  }
 }
 g.strokeStyle='#171934';g.lineWidth=3;g.beginPath();g.moveTo(212,-6);g.quadraticCurveTo(416,122,640,20);g.stroke()
 for(let i=0;i<7;i++){
  const t=(i+.5)/7,x=212+408*t+20*t*t,y=-6+256*t-230*t*t
  g.fillStyle='#ffcf52';g.fillRect(x-2,y+48,4,20)
  g.fillStyle=i%2?'#ffb522':'#e33b35'
  g.beginPath();g.ellipse(x,y+27,21,27,0,0,Math.PI*2);g.fill()
  g.strokeStyle='#ffe595';g.lineWidth=2;g.beginPath();g.ellipse(x,y+27,11,27,0,0,Math.PI*2);g.stroke()
 }
}
function paintTerraces(g){
 const sky=g.createLinearGradient(0,0,0,200)
 sky.addColorStop(0,'#387989');sky.addColorStop(1,'#ffdf9a')
 g.fillStyle=sky;g.fillRect(0,0,640,368)
 g.fillStyle='#fff0b4';g.beginPath();g.arc(460,77,33,0,Math.PI*2);g.fill()
 for(let i=0;i<3;i++){
  g.fillStyle=['#6c9591','#436f73','#254e4d'][i];g.beginPath()
  for(let x=0;x<=640;x+=4)g.lineTo(x,112+30*i+24*Math.sin(x*.021+i*4)+10*Math.cos(x*.038+i))
  g.lineTo(640,368);g.lineTo(0,368);g.fill()
 }
 for(let j=0;j<13;j++){
  g.beginPath()
  for(let x=0;x<=640;x+=4)g.lineTo(x,171+j*23+(27+j)*Math.sin(x*.012-j*.16)+12*Math.cos(x*.024))
  g.lineTo(640,440);g.lineTo(0,440);g.closePath()
  g.fillStyle=['#b6be53','#e1bc43','#e4d46e','#94a842'][j%4];g.fill()
  g.lineWidth=5;g.strokeStyle='#567028';g.stroke()
 }
 g.fillStyle='#603f2b';g.fillRect(371,145,55,25)
 g.fillStyle='#cb6b34';g.beginPath();g.moveTo(360,147);g.lineTo(389,126);g.lineTo(420,129);g.lineTo(436,147);g.fill()
}

let remote,screen,lotusTray,wovenFan
const watching=new Set()
function makeScreen(){
 const canvas=document.createElement('canvas')
 canvas.width=640;canvas.height=368
 return createPanel(canvas)
}
function paintBay(g){
 const sky=g.createLinearGradient(0,0,0,368)
 sky.addColorStop(0,'#283475');sky.addColorStop(.54,'#ff9273');sky.addColorStop(.55,'#518b99');sky.addColorStop(1,'#092a47')
 g.fillStyle=sky;g.fillRect(0,0,640,368)
 g.fillStyle='#fff4c0';g.beginPath();g.arc(418,144,42,0,Math.PI*2);g.fill()
 for(let i=0;i<20;i++)g.fillRect(387+Math.sin(i*4)*12+i,207+i*5,65-i*2,2)
 for(const [x,y,w] of [[-12,216,140],[166,206,70],[254,213,35],[598,245,98],[502,225,39]]){
  g.fillStyle='#15394a';g.beginPath();g.moveTo(x-w,y)
  g.bezierCurveTo(x-w*.65,y-w*.32,x-w*.6,y-w*1.35,x,y-w)
  g.bezierCurveTo(x+w*.65,y-w*1.3,x+w*.4,y-w*.15,x+w,y);g.fill()
 }
}
function createPanel(canvas){
 const map=new T.CanvasTexture(canvas);map.colorSpace=T.SRGBColorSpace
 const panel=new T.Mesh(new T.PlaneGeometry(1.294,.744),new T.MeshBasicMaterial({map}))
 panel.rotation.y=Math.PI/2
 return panel
}
let wallClock=null,wallLute=null
const luteButton=document.createElement('button')
luteButton.id='luteView'
luteButton.hidden=true
luteButton.textContent='Đàn nguyệt'
const luteBounds=[]
function mountLute(root){
 if(!wallClock)return
 const wall=wallClock.root.position.x,z=a.d/2-2.04
 root.position.set(wall+.058,a.levels[0]+1.13,z)
 root.rotation.y=Math.PI/2
 // A padded fork supports the wider pegbox from below.
 const bracket=new T.InstancedMesh(new T.BoxGeometry(),new T.MeshStandardMaterial({color:0x603b28}),3)
 const m=new T.Matrix4()
 bracket.setMatrixAt(0,m.makeScale(.098,.084,.014).setPosition(0,.788,-.051))
 for(const side of [-1,1])bracket.setMatrixAt(side<0?1:2,m.makeScale(.011,.014,.095).setPosition(side*.024,.800,.0035))
 root.add(bracket)
 wallLute=root
 luteBounds[0]=[wall,-z-.16,wall+.126,-z+.16]
 s.add(root)
 enableBeamShadow(root)
}
const clockButton=document.createElement('button')
clockButton.id='clockView'
clockButton.hidden=true
clockButton.textContent='= · Xem giờ'
const trayButton=document.createElement('button')
trayButton.id='trayView'
trayButton.hidden=true
trayButton.textContent='/ · Khay trà'
const cupButton=document.createElement('button')
cupButton.id='liftCup'
cupButton.hidden=true
$('seatViews').append(clockButton,trayButton,cupButton,luteButton)
let lotusCup,cupRaised=false,cupLift=0
const cupHome=new T.Vector3(),cupGoal=new T.Vector3()
const drinkLotus=document.createElement('button')
drinkLotus.id='drinkLotus'
drinkLotus.hidden=true
$('seatViews').append(drinkLotus)
const sipGoal=new T.Vector3(),lotusLevels=[.035,.029,.021,.010]
let lotusTea,lotusMark,lotusCount=0,lotusTime=0
// Intersect a horizontal plane with the tapered inner wall in cup coordinates.
// The clipped edge runs along the floor for the last few drops.
function setLotusLevel(h,slope){
 lotusCup.rotation.x=Math.atan(slope)
 lotusTea.visible=h>.01001
 lotusTea.position.y=lotusMark.position.y=h
 if(!lotusTea.visible)return
 const positions=lotusTea.geometry.attributes.position
 const radius=.016+(h-.010)*15/31
 const floorZ=slope?(.010-h)/slope:-1
 const chord=Math.sqrt(Math.max(0,.016**2-floorZ**2))
 for(let i=0;i<20;i++){
  const angle=i*Math.PI/10,sin=-Math.sin(angle),cos=Math.cos(angle)
  const r=radius/(1-slope*sin*15/31)
  const z=Math.max(floorZ,r*sin)
  positions.setXYZ(i,z===floorZ?Math.sign(cos)*chord:r*cos,z*slope,z)
 }
 positions.needsUpdate=true
 lotusTea.geometry.computeVertexNormals()
 lotusTea.geometry.computeBoundingSphere()
}
function finishLotusSip(){
 if(lotusTime>=.65)lotusCount++
 lotusTime=0
 setLotusLevel(lotusLevels[lotusCount],0)
 setLabel(drinkLotus,lotusCount===3?'Hết trà':', · Uống '+(3-lotusCount)+'/3')
 setDisabled(drinkLotus,lotusCount===3)
 setDisabled(cupButton,false)
}
drinkLotus.onclick=()=>{
 if(drinkLotus.hidden||lotusTime||lotusCount===3||!cupRaised||!viewActive||!atTV())return
 lotusTime=.001
 setDisabled(cupButton,true)
 setDisabled(drinkLotus,true)
}
function sipLotus(dt){
 lotusTime+=dt
 const ease=T.MathUtils.smoothstep
 const reach=ease(lotusTime,0,.46)*(1-ease(lotusTime,.81,1.32))
 const flow=ease(lotusTime,.46,.84)
 const h=T.MathUtils.lerp(lotusLevels[lotusCount],lotusLevels[lotusCount+1],flow)
 const slope=reach*(.041-h)/.031
 setLotusLevel(h,slope)
 sipGoal.set(0,-.034,-Math.max(.153,.093/c.aspect)).applyQuaternion(c.quaternion).add(c.position).sub(lotusTray.position)
 lotusCup.position.lerp(sipGoal,reach)
 if(lotusTime>=1.32)finishLotusSip()
}
const refillLotus=document.createElement('button')
refillLotus.id='refillLotus'
refillLotus.textContent='4 · Rót trà'
refillLotus.hidden=true
$('seatViews').append(refillLotus)
let lotusPot,lotusSpout,lotusPour=0
const potHome=new T.Vector3(),pourTip=new T.Vector3()
const lotusJet=new T.Mesh(new T.CylinderGeometry(.003,.002,1,8,8,true),new T.MeshBasicMaterial({color:0xc57520}))
const jetTemplate=lotusJet.geometry.attributes.position.array.slice()
lotusJet.visible=false
function mountLotusPot(){
 lotusPot=lotusTray.getObjectByName('LotusPot')
 lotusSpout=lotusTray.getObjectByName('LotusSpout')
 if(!lotusPot||!lotusSpout)return
 potHome.copy(lotusPot.position)
 if(lotusSpout.parent!==lotusPot)lotusPot.attach(lotusSpout)
 lotusTray.add(lotusJet)
}
refillLotus.onclick=()=>{
 if(refillLotus.hidden||lotusPour||!lotusCount||cupRaised||cupLift||!atTV()||!viewActive)return
 lotusPour=.001
 setDisabled(cupButton,true)
 setDisabled(refillLotus,true)
 setLabel(refillLotus,'Đang rót…')
}
function endLotusPour(){
 if(!lotusPour)return
 lotusPour=0
 lotusJet.visible=false
 lotusPot.position.copy(potHome)
 lotusPot.rotation.z=0
 finishLotusSip()
 setDisabled(refillLotus,false)
 setLabel(refillLotus,'4 · Rót trà')
}
function updateLotusPour(dt,ready){
 setHidden(refillLotus,!(ready&&lotusTea&&lotusPot&&lotusSpout&&lotusCount&&!cupRaised&&!cupLift))
 if(!lotusPour)return
 const ease=T.MathUtils.smoothstep
 const duration=.36+.27*lotusCount
 lotusPour+=dt
 const time=lotusPour
 const back=time-.91-duration
 // Raise the base clear of the other two cups before crossing the tray.
 const lift=ease(time,0,.46)*(1-ease(back,.36,.82))
 const travel=ease(time,.24,.82)*(1-ease(back,0,.58))
 lotusPot.rotation.z=-1.17*ease(time,.39,.82)*(1-ease(back,0,.43))
 pourTip.copy(lotusSpout.position).applyQuaternion(lotusPot.quaternion)
 lotusPot.position.x=T.MathUtils.lerp(potHome.x,cupHome.x-.028-pourTip.x,travel)
 lotusPot.position.y=potHome.y+.119*lift
 pourTip.add(lotusPot.position)
 lotusJet.visible=time>.82&&back<0
 if(lotusJet.visible){
  const h=T.MathUtils.lerp(lotusLevels[lotusCount],lotusLevels[0],ease(time,.91,.91+duration))
  setLotusLevel(h,0)
  const drop=pourTip.y-cupHome.y-h
  const vertices=lotusJet.geometry.attributes.position
  // Draw only the airborne segment as the stream starts and stops.
  const start=ease(back,-.09,0),end=ease(time,.82,.91)
  for(let j=0;j<vertices.count;j++){
   const u=T.MathUtils.lerp(start,end,.5-jetTemplate[3*j+1])
   vertices.setXYZ(j,jetTemplate[3*j]+.028*u,-drop*u*(.24+.76*u),jetTemplate[3*j+2])
  }
  vertices.needsUpdate=true
  lotusJet.geometry.computeBoundingSphere()
  lotusJet.position.copy(pourTip)
 }
 if(back>=.82){
  lotusCount=0
  endLotusPour()
  setHidden(refillLotus,true)
 }
}
function raiseCup(on){
 cupRaised=on
 setLabel(cupButton,on?'. · Đặt chén':'. · Nhấc chén')
 cupButton.setAttribute('aria-pressed',String(on))
}
function parkCup(){
 endLotusPour()
 setHidden(refillLotus,true)
 if(lotusTime)finishLotusSip()
 setHidden(drinkLotus,true)
 if(lotusCup)lotusCup.position.copy(cupHome)
 cupLift=0
 raiseCup(false)
 setHidden(cupButton,true)
}
cupButton.onclick=()=>{
 if(!cupButton.hidden&&atTV()&&viewActive&&viewTarget===trayButton)raiseCup(!cupRaised)
}
function updateLotusCup(dt){
 const ready=lotusCup&&viewTarget===trayButton&&viewActive&&viewBlend===1
 updateLotusPour(dt,ready)
 setHidden(cupButton,!ready)
 setHidden(drinkLotus,!(ready&&lotusTea&&cupRaised&&cupLift===1))
 if(!ready&&lotusTime)finishLotusSip()
 if(!ready&&cupRaised)raiseCup(false)
 if(!cupRaised&&!cupLift)return
 if(!viewBlend||!lotusTray?.parent){parkCup();return}
 // Keep the tea level. Retrace the same arc if the viewer reverses mid-lift.
 if(ready){
  const offset=.035*T.MathUtils.smoothstep(c.aspect,.35,.85)
  cupGoal.set(offset,-.034,-Math.max(.215,.115/c.aspect)).applyQuaternion(c.quaternion).add(c.position).sub(lotusTray.position)
 }
 cupLift=T.MathUtils.clamp(cupLift+dt*(cupRaised?1.85:-2.4),0,1)
 const t=T.MathUtils.smoothstep(cupLift,0,1)
 lotusCup.position.lerpVectors(cupHome,cupGoal,t)
 lotusCup.position.y+=.055*Math.sin(Math.PI*t)
 if(lotusTime)sipLotus(dt)
 if(!cupLift)lotusCup.position.copy(cupHome)
}
const oilButton=document.createElement('button')
oilButton.id='oilView'
oilButton.hidden=true
oilButton.textContent='B · Đèn dầu'
const oilMode=document.createElement('select')
oilMode.id='oilMode'
oilMode.hidden=true
oilMode.setAttribute('aria-label','Đèn dầu')
for(const [label,value] of [['Tự động','auto'],['Bật đèn','on'],['Tắt đèn','off']])oilMode.add(new Option(label,value))
const oilModes=new Map()
oilMode.onchange=()=>oilModes.set(a.key,oilMode.value)
$('seatViews').append(oilButton,oilMode)
const flaskButton=document.createElement('button'),capButton=document.createElement('button')
flaskButton.id='flaskView'
capButton.id='flaskCap'
flaskButton.hidden=capButton.hidden=true
flaskButton.textContent='B · Bình thủy'
$('seatViews').append(flaskButton,capButton)
const pickleView=document.createElement('button'),pickleToggle=document.createElement('button')
pickleView.hidden=pickleToggle.hidden=true
pickleView.textContent='G · Hũ tỏi ớt'
$('seatViews').append(pickleView,pickleToggle)
const seatTargets=[luteButton,clockButton,trayButton,oilButton,flaskButton,pickleView]
let pickleLid,pickleOpen=false,pickleTravel=0
const lidHome=new T.Vector3()
function posePickle(t){
 pickleTravel=t
 const smooth=T.MathUtils.smoothstep
 const cross=smooth(t,.22,.61)
 pickleLid.position.copy(lidHome)
 pickleLid.position.x-=.112*cross
 // The underside sits 1 mm below the lid pivot.
 pickleLid.position.y+=.055*smooth(t,0,.22)-(.055+lidHome.y-.001)*smooth(t,.61,1)
 pickleLid.rotation.y=.55*smooth(t,0,.32)-.23*cross
 reachCache.spot=null
 if(beam.visible)beam.shadow.needsUpdate=true
}
function parkPickle(){
 stopSeasoning()
 pickleOpen=false
 pickleToggle.hidden=true
 if(pickleLid)posePickle(0)
}
function pickleReady(){
 return atFlask()&&viewTarget===pickleView&&viewActive&&viewBlend===1
}
pickleToggle.onclick=()=>{
 if(seasonTime||!pickleReady()||pickleTravel!==Number(pickleOpen))return
 pickleOpen=!pickleOpen
}
function updatePickle(dt){
 const ready=pickleReady()
 updateSeasoning(dt,ready)
 setHidden(pickleToggle,!ready)
 if(!ready)pickleOpen=false
 if(pickleLid&&pickleTravel!==Number(pickleOpen)){
  posePickle(T.MathUtils.clamp(pickleTravel+dt*(pickleOpen ? .86 : ready ? -.86 : -2.2),0,1))
 }
 if(!ready)return
 const busy=pickleTravel!==Number(pickleOpen)
 setDisabled(pickleToggle,busy||!!seasonTime)
 setLabel(pickleToggle,busy?(pickleOpen?'Đang mở…':'Đang đậy…'):pickleOpen?'. · Đậy hũ':'. · Mở nắp hũ')
}
const corkButton=document.createElement('button')
corkButton.id='flaskCork'
corkButton.hidden=true
$('seatViews').append(corkButton)
const capHome=new T.Vector3(),corkHome=new T.Vector3()
let flaskCork,corkOut=false,corkTravel=0
const flaskUse=document.createElement('button')
flaskUse.id='flaskUse'
flaskUse.hidden=true
$('seatViews').append(flaskUse)
let flaskBody,flaskTime=0,flaskFill=0,flaskDrinking=false
const flaskGrip=new T.Vector3(),flaskLip=new T.Vector3(),lipWorld=new T.Vector3()
const gripGoal=new T.Vector3(),capPlace=new T.Vector3(),capSip=new T.Vector3()
const capRest=new T.Quaternion(),sipAxis=new T.Vector3(1,0,0)
const flaskStream=new T.Mesh(new T.CylinderGeometry(.004,.0026,1,8,10,true),
 new T.MeshBasicMaterial({color:0xbce9ff,transparent:true,opacity:.82,depthWrite:false}))
const flaskRing=flaskStream.geometry.attributes.position.array.slice()
// Keep the inactive stream inside the flask when caching the room bounds.
flaskStream.geometry.attributes.position.array.fill(0)
const capWater=new T.Mesh(new T.CircleGeometry(.034,32),
 new T.MeshStandardMaterial({color:0x74c8df,roughness:.14,transparent:true,opacity:.77,depthWrite:false}))
capWater.rotation.x=Math.PI/2
capWater.visible=flaskStream.visible=false
function mountFlask(root){
 flaskBody=root.getObjectByName('Thân')
 flaskGrip.copy(root.getObjectByName('FlaskGrip').position)
 flaskLip.copy(root.getObjectByName('FlaskMouth').position)
 flaskLip.x-=.022
 root.add(flaskStream)
 flaskCap.add(capWater)
}
function fillCap(amount){
 flaskFill=amount
 capWater.visible=amount>0
 capWater.position.y=.036-.026*amount
 capWater.scale.setScalar(.92+.08*Math.min(1,amount*4))
}
function stopFlask(){
 if(!flaskBody)return
 flaskBody.position.set(0,0,0)
 flaskBody.quaternion.identity()
 flaskStream.visible=false
 if(flaskDrinking){
  flaskCap.position.copy(capPlace)
  flaskCap.quaternion.copy(capRest)
 }
 flaskDrinking=false
 flaskTime=0
 fillCap(0)
 setDisabled(capButton,false)
 setDisabled(corkButton,false)
 setDisabled(flaskUse,false)
 setHidden(flaskUse,true)
}
flaskUse.onclick=()=>{
 if(flaskUse.hidden||flaskTime||!viewActive||!atFlask()||!corkOut||corkTravel!==1)return
 flaskDrinking=flaskFill===1
 capPlace.copy(flaskCap.position)
 capRest.copy(flaskCap.quaternion)
 flaskTime=.001
 setDisabled(flaskUse,true)
 setDisabled(capButton,true)
 setDisabled(corkButton,true)
}
function updateFlask(dt,ready){
 const ease=T.MathUtils.smoothstep
 setHidden(flaskUse,!(ready&&corkTravel===1&&corkOut&&capOpen))
 if(!ready&&(flaskTime||flaskFill)){stopFlask();return}
 if(!flaskTime){
  if(!flaskUse.hidden)setLabel(flaskUse,flaskFill?'4 · Uống nước':'4 · Rót nước')
  return
 }
 flaskTime+=dt
 const t=flaskTime
 if(flaskDrinking){
  setLabel(flaskUse,'Đang uống…')
  const reach=ease(t,0,.63)*(1-ease(t,1.08,1.75))
  const sip=ease(t,.6,1.09)
  capSip.set(0,.014,-Math.max(.185,.108/c.aspect)).applyQuaternion(c.quaternion).add(c.position).sub(rattanFlask.position)
  flaskCap.position.lerpVectors(capPlace,capSip,reach)
  flaskCap.position.y+=.078*Math.sin(Math.PI*reach)
  flaskCap.quaternion.copy(capRest)
  flaskCap.rotateOnWorldAxis(sipAxis,.6*sip*reach)
  fillCap(1-sip)
  if(t>=1.75){
   stopFlask()
   setLabel(flaskUse,'4 · Rót nước')
   setHidden(flaskUse,false)
  }
  return
 }
 setLabel(flaskUse,'Đang rót…')
 const tilt=ease(t,.25,1.14)*(1-ease(t,2.49,3.38))
 const lift=ease(t,0,.48)*(1-ease(t,3.15,3.63))
 // Pivot about the grip and align the lower lip with the near edge of the stream.
 flaskBody.rotation.z=1.94*tilt
 gripGoal.copy(flaskGrip).sub(flaskLip).applyQuaternion(flaskBody.quaternion)
 gripGoal.x+=capPlace.x+.031
 gripGoal.y+=.138
 gripGoal.z+=capPlace.z
 gripGoal.lerpVectors(flaskGrip,gripGoal,tilt)
 gripGoal.y+=.098*lift*(1-tilt)+.07*Math.sin(Math.PI*tilt)
 flaskBody.position.copy(flaskGrip).applyQuaternion(flaskBody.quaternion).negate().add(gripGoal)
 flaskStream.visible=t>1.14&&t<2.49
 if(flaskStream.visible){
  fillCap(ease(t,1.27,2.49))
  lipWorld.copy(flaskLip).applyQuaternion(flaskBody.quaternion).add(flaskBody.position)
  flaskStream.position.copy(lipWorld)
  const drop=lipWorld.y-capPlace.y+capWater.position.y
  const attr=flaskStream.geometry.attributes.position
  const start=ease(t,2.36,2.49),end=ease(t,1.14,1.27)
  for(let i=0;i<attr.count;i++){
   const u=T.MathUtils.lerp(start,end,.5-flaskRing[3*i+1])
   attr.setXYZ(i,flaskRing[3*i]-.031*u,-drop*u*(.14+.86*u),flaskRing[3*i+2])
  }
  attr.needsUpdate=true
  flaskStream.geometry.computeBoundingSphere()
 }
 if(t>=2.49&&flaskFill!==1)fillCap(1)
 if(t>=3.63){
  flaskTime=0
  setDisabled(flaskUse,false)
  setLabel(flaskUse,'4 · Uống nước')
 }
}
function setCorkOut(out){
 corkOut=out
 setLabel(corkButton,out?', · Đậy nút':', · Rút nút')
 corkButton.setAttribute('aria-pressed',String(out))
}
corkButton.onclick=()=>{
 if(atFlask()&&viewActive&&viewTarget===flaskButton&&capOpen&&capTravel===1&&!corkButton.hidden)
  setCorkOut(!corkOut)
}
function updateCork(dt,ready){
 const available=ready&&flaskCork&&capOpen&&capTravel===1
 setHidden(corkButton,!available)
 if(!available&&corkOut)setCorkOut(false)
 if(!flaskCork||corkTravel===Number(corkOut))return
 const ease=T.MathUtils.smoothstep
 const t=corkTravel=T.MathUtils.clamp(corkTravel+dt*(corkOut ? .82 : ready ? -.82 : -4),0,1)
 // Pull straight up through the neck, translate above the rim, then descend.
 const cross=ease(t,.29,.61)
 flaskCork.position.copy(corkHome)
 flaskCork.position.x-=.080*cross
 flaskCork.position.z+=.064*cross
 flaskCork.position.y+=.055*ease(t,.04,.29)-(.055+corkHome.y)*ease(t,.61,1)
 flaskCork.rotation.y=.85*ease(t,0,.22)-.28*cross
}
let flaskCap,capOpen=false,capTravel=0
function atFlask(){
 return rattanFlask?.parent&&seat?.dining&&seat.arrived&&!seat.leaving
}
function openCap(on){
 capOpen=on
 setLabel(capButton,on?'. · Đóng nắp':'. · Mở nắp')
 capButton.setAttribute('aria-pressed',String(on))
}
function parkCap(){
 if(!flaskCap)return
 stopFlask()
 capTravel=corkTravel=0
 setCorkOut(false)
 if(flaskCork){
  flaskCork.position.copy(corkHome)
  flaskCork.quaternion.identity()
 }
 openCap(false)
 flaskCap.position.copy(capHome)
 flaskCap.quaternion.identity()
}
capButton.onclick=()=>{
 if(atFlask()&&!capButton.hidden&&viewActive&&viewTarget===flaskButton)openCap(!capOpen)
}
function updateCap(dt){
 const ready=atFlask()&&viewTarget===flaskButton&&viewActive&&viewBlend===1
 setHidden(capButton,!ready)
 updateFlask(dt,ready)
 if(!ready&&capOpen)openCap(false)
 updateCork(dt,ready)
 if(corkTravel||!flaskCap||capTravel===Number(capOpen))return
 const ease=T.MathUtils.smoothstep
 capTravel=T.MathUtils.clamp(capTravel+dt*(capOpen ? .67 : ready ? -.67 : -1.9),0,1)
 // Clear the stopper before turning the cap over. Reverse along the same path.
 const t=capTravel
 flaskCap.position.copy(capHome)
 flaskCap.position.x-=.158*ease(t,.24,.71)
 flaskCap.position.y+=.062*ease(t,.1,.36)-(.062+capHome.y-.042)*ease(t,.55,1)
 flaskCap.rotation.set(0,1.85*ease(t,0,.24),Math.PI*ease(t,.52,.87),'ZYX')
 if(!t)parkCap()
}

let viewTarget=null,viewActive=false,viewBlend=0,normalFov=0
const viewAim=new T.Vector3(),viewRotation=new T.Quaternion(),viewEuler=new T.Euler()
const trayEye=new T.Vector3()
function atTV(){
 return level===0&&seat?.arrived&&!seat.dining&&!seat.lying&&!seat.leaving
}
let standingLute=false
function focusView(target,fromTap=false){
 if(fromTap&&target===luteButton&&!viewTarget){
  standingLute=true
  setHidden(luteButton,false)
 }
 if(target&&(target.hidden&&target!==bookBack||viewTarget&&viewTarget!==target))return
 if(target&&target!==bookBack&&!(standingLute&&target===luteButton)&&((target===flaskButton||target===pickleView)?(!atFlask()||rollBusy()):!atTV()))return
 if(target&&!viewTarget){
  normalFov=c.fov
  viewTarget=target
 }
 viewActive=!!target
 setHidden(bookBack,target!==bookBack)
 setLabel(luteButton,target===luteButton?'Trở lại':'Đàn nguyệt')
 setLabel(clockButton,target===clockButton?'= · Trở lại':'= · Xem giờ')
 setLabel(pickleView,target===pickleView?'G · Trở lại':'G · Hũ tỏi ớt')
 setLabel(flaskButton,target===flaskButton?'B · Trở lại':'B · Bình thủy')
 setLabel(oilButton,target===oilButton?'B · Trở lại':'B · Đèn dầu')
 setLabel(trayButton,target===trayButton?'/ · Trở lại':'/ · Khay trà')
 for(const button of seatTargets)button.setAttribute('aria-pressed',String(button===target))
}
for(const button of seatTargets){
 button.onclick=()=>focusView(viewActive&&viewTarget===button?null:button)
}
function updateSeatView(dt){
 const seated=atTV()
 const flask=viewTarget===flaskButton
 const jar=viewTarget===pickleView
 setHidden(pickleView,!atFlask()||flask)
 setDisabled(pickleView,!jar&&rollBusy())
 setHidden(flaskButton,!atFlask()||jar)
 setDisabled(flaskButton,!flask&&rollBusy())
 const trayAvailable=seated&&lotusTray?.parent
 const clockAvailable=seated&&wallClock
 const oilAvailable=seated&&oilLamp?.parent
 const oil=viewTarget===oilButton
 const tray=viewTarget===trayButton
 const lute=viewTarget===luteButton
 const luteAvailable=(seated||standingLute&&!level&&!seat&&!flight)&&wallLute
 setHidden(luteButton,!luteAvailable||!!viewTarget&&!lute)
 setHidden(clockButton,!clockAvailable||tray||oil||lute)
 setHidden(trayButton,!trayAvailable||lute||viewTarget===clockButton||oil)
 setHidden(oilButton,!oilAvailable||!!viewTarget&&!oil)
 setHidden(oilMode,!(oilAvailable&&oil&&viewActive&&viewBlend===1))
 if(!viewTarget)return
 const book=viewTarget===bookBack
 const available=lute?luteAvailable:book?!!studyBook?.parent&&!flight&&!seat:flask||jar?atFlask():oil?oilAvailable:tray?trayAvailable:clockAvailable
 if(!available)focusView(null)
 viewBlend=available?T.MathUtils.clamp(viewBlend+(viewActive?1:-1)*dt/(flask||jar ? .78 : tray||oil||book||lute ? .58 : .42),0,1):0
 const t=T.MathUtils.smoothstep(viewBlend,0,1)
 let fov=normalFov
 if(!viewBlend){
  standingLute=false
  viewTarget=null
  if((flask||jar)&&available){
   setHidden(flaskButton,false)
   setHidden(pickleView,false)
  }
 }
 if(t&&(tray||oil||flask||jar||book||lute)){
  if(lute){
   viewAim.copy(wallLute.position)
   viewAim.y+=.488
   trayEye.set(c.aspect>1?1.51:1.31,.025,.045).multiplyScalar(Math.max(1,.44/c.aspect))
  }else if(book){
   viewAim.copy(caseView?pencilCase.position:studyBook.position)
   if(caseView)viewAim.x-=lid.position.x*.5
   else if(casePan)viewAim.x-=.28*casePan
   viewAim.y+=.01
   trayEye.set(0,.24,-.105).multiplyScalar(Math.max(1,(caseView?1.49:1.19)/c.aspect))
  }else if(flask){
   trayEye.set(.24,.235,.47).multiplyScalar(Math.max(1,.655/c.aspect))
   viewAim.copy(rattanFlask.position)
   viewAim.x-=.035
   viewAim.y+=.18
  }else if(jar){
   trayEye.set(.055,.18,-.215).multiplyScalar(Math.max(1,.71/c.aspect))
   viewAim.copy(pickleJar.position)
   viewAim.x-=.049
   viewAim.y+=.08
   if(seasonTime){
    const follow=seasonFollow(seasonTime-.68)
    viewAim.lerp(seasonTarget,follow)
    viewAim.y+=.12*Math.sin(Math.PI*follow)+.038*follow
    trayEye.multiplyScalar(1-.28*follow)
    trayEye.y+=.135*follow
    trayEye.x+=.085*follow
   }
  }else if(oil){
   trayEye.set(-.12,.07,.32).multiplyScalar(Math.max(1,.41/c.aspect))
   viewAim.copy(oilLamp.position)
   viewAim.y+=.12
  }else{
   // Frame the full tray even in portrait without moving the seated player.
   const raised=lotusPour?(lotusPot.position.y-potHome.y)/.119:0
   const scale=Math.max(1+.13*raised,.86/c.aspect)
   trayEye.set(.09,.317,.39).multiplyScalar(scale)
   viewAim.copy(lotusTray.position)
   viewAim.y+=.053+.06*raised
  }
  viewEuler.set(-Math.atan2(trayEye.y,Math.hypot(trayEye.x,trayEye.z)),Math.atan2(trayEye.x,trayEye.z),0,'YXZ')
  c.position.lerp(trayEye.add(viewAim),t)
  if(flask||jar)c.position.y+=.32*Math.sin(Math.PI*t)
  c.quaternion.slerp(viewRotation.setFromEuler(viewEuler),t)
  fov=T.MathUtils.lerp(normalFov,oil?68:62,t)
 }else if(t){
  // Aim at the printed dial, not the back of the case.
  viewAim.copy(wallClock.root.position)
  viewAim.x+=.046
  viewAim.y+=.19
  viewAim.sub(c.position)
  const {x,y,z}=viewAim
  viewEuler.set(Math.atan2(y,Math.hypot(x,z)),Math.atan2(-x,-z),0,'YXZ')
  c.quaternion.slerp(viewRotation.setFromEuler(viewEuler),t)
  const fraction=Math.min(.39,.68*c.aspect)
  const target=2*Math.atan(.19/(viewAim.length()*fraction))
  // Turn first so the clock stays in view during magnification.
  fov=T.MathUtils.lerp(normalFov,T.MathUtils.radToDeg(target),t*t)
 }
 if(c.fov!==fov){c.fov=fov;c.updateProjectionMatrix()}
}

const clockReady=()=>parseKitchenProp('clock').then(({scene})=>({
 root:scene,hour:scene.getObjectByName('Hour'),minute:scene.getObjectByName('Minute'),
 second:scene.getObjectByName('Second'),last:-1
}))
function mountClock(clock,house){
 const center=new T.Vector3(-a.w/2+.7,a.levels[0]+2.18,a.d/2-1.14)
 house.updateMatrixWorld()
 const hit=new T.Raycaster(center,new T.Vector3(-1,0,0),0,1).intersectObject(house)[0]
 if(!hit)return
 wallClock=clock
 clock.root.position.copy(hit.point)
 clock.root.position.y-=.19
 clock.root.rotation.y=Math.PI/2
 s.add(clock.root)
 enableBeamShadow(clock.root)
 updateClock()
}
function updateClock(){
 if(!wallClock||level)return
 const now=Math.floor(Date.now()/1000)
 if(wallClock.last===now)return
 wallClock.last=now
 // The exported hands are posed at 10:10:35. Vietnam is UTC+7.
 const seconds=(now+7*3600)%43200,tau=2*Math.PI
 wallClock.hour.rotation.z=tau*(610/720-seconds/43200)
 wallClock.minute.rotation.z=tau*(10/60-(seconds%3600)/3600)
 wallClock.second.rotation.z=tau*(35/60-(seconds%60)/60)
}
let soundbar=null
const soundbarReady=()=>parseKitchenProp('soundbar').then(({scene})=>{
 const led=scene.getObjectByName('Indicator')
 led.material=new T.MeshBasicMaterial()
 return {root:scene,led}
})
function mountSoundbar(bar){
 if(!wallClock||!screen?.parent)return
 soundbar=bar
 bar.root.position.set(wallClock.root.position.x,a.levels[0]+.72,screen.position.z)
 bar.root.rotation.y=Math.PI/2
 enableBeamShadow(bar.root)
 s.add(bar.root)
 updateTV()
}
const remoteHome=new T.Vector3(),remoteAim=new T.Vector3()
const remoteRest=new T.Quaternion(),remotePose=new T.Quaternion(),remoteAngles=new T.Euler()
const remoteFlash=new T.Mesh(new T.SphereGeometry(.0023,8,6),new T.MeshBasicMaterial({color:0xffc35a}))
remoteFlash.position.set(0,.019,-.078)
remoteFlash.visible=false
let remoteLift=0,remoteHold=0,remoteTap=0
const handButton=document.createElement('button')
handButton.id='handFan'
handButton.hidden=true
tvControls.append(handButton)
const handHome=new T.Vector3(),handRest=new T.Quaternion(),handGrip=new T.Vector3()
const handStart=new T.Vector3(),handGoal=new T.Vector3(),handOffset=new T.Vector3()
const handPose=new T.Quaternion(),handAngles=new T.Euler(),handSwing=new T.Quaternion()
const pivotAxis=new T.Vector3(0,0,1)
let handOn=false,handLift=0,handPhase=0
const handSetting=$('handSetting'),handSpeed=$('handSpeed')
const reducedMotion=matchMedia('(prefers-reduced-motion: reduce)')
const fanRates={slow:4.2,normal:7.2,fast:10,still:0}
const fanPreference='vn26.handFan.speed'
try{
 const saved=localStorage.getItem(fanPreference)
 if(Object.hasOwn(fanRates,saved))handSpeed.value=saved
}catch{} // Local file viewers may block storage.
function selectedFanRate(){
 return fanRates[handSpeed.value]??(reducedMotion.matches?0:fanRates.normal)
}
let handRate=selectedFanRate()
handSpeed.onchange=()=>{
 try{localStorage.setItem(fanPreference,handSpeed.value)}catch{}
 handRate=selectedFanRate()
}
reducedMotion.addEventListener('change',()=>{handRate=selectedFanRate()})
function setHandFan(on){
 handOn=on
 setLabel(handButton,on?'G · Cất quạt':'G · Quạt tay')
 handButton.setAttribute('aria-pressed',String(on))
}
function parkHandFan(){
 if(wovenFan){
  wovenFan.position.copy(handHome)
  wovenFan.quaternion.copy(handRest)
 }
 handLift=handPhase=0
 setHandFan(false)
}
handButton.onclick=()=>{
 if(!handButton.hidden&&!tvControls.hidden&&atTV()&&!viewTarget)setHandFan(!handOn)
}
function updateHandFan(dt){
 setHidden(handButton,!wovenFan?.parent||tvControls.hidden)
 setHidden(handSetting,handButton.hidden)
 if(!handOn&&!handLift)return
 if(!atTV()||viewTarget||!wovenFan?.parent){parkHandFan();return}
 // Leave room for the remote. Keep the user's selection until they leave the sofa.
 const moving=handOn&&!remoteHold&&!remoteLift
 handLift=handRate?T.MathUtils.clamp(handLift+dt*(moving?1.9:-2.7),0,1):Number(moving)
 if(!handLift){
  wovenFan.position.copy(handHome)
  wovenFan.quaternion.copy(handRest)
  handPhase=0
  return
 }
 const lift=T.MathUtils.smoothstep(handLift,0,1)
 handPhase=handRate?(handPhase+dt*handRate*lift)%(2*Math.PI):0
 const narrow=c.aspect<1
 const distance=narrow ? Math.max(.99,.48/c.aspect) : Math.max(.68,1/c.aspect)
 const h=distance*Math.tan(c.fov*Math.PI/360)
 const angle=narrow ? -.13 : -1.04
 // Rotate around the exported bamboo grip, keeping the wrist fixed in camera space.
 handGoal.set(-Math.min(.43,h*c.aspect*(narrow ? .47 : .60))+.213*Math.cos(angle),
  -h*(narrow ? .36 : .17)+.213*Math.sin(angle),-distance)
 handGoal.applyQuaternion(c.quaternion).add(c.position)
 handPose.setFromEuler(handAngles.set(Math.PI/2+(narrow ? .46 : .18),0,angle,'ZXY'))
 handSwing.setFromAxisAngle(pivotAxis,Math.sin(handPhase)*lift*(narrow ? .23 : .41))
 handPose.multiply(handSwing).premultiply(c.quaternion)
 wovenFan.quaternion.slerpQuaternions(handRest,handPose,lift)
 handOffset.copy(handGrip).applyQuaternion(wovenFan.quaternion)
 wovenFan.position.lerpVectors(handStart,handGoal,lift).sub(handOffset)
 wovenFan.position.y+=.16*Math.sin(Math.PI*lift)
}
function useRemote(){
 remoteHold=1.85
 remoteTap=.24
}
function parkRemote(){
 if(!remote)return
 remote.position.copy(remoteHome)
 remote.quaternion.copy(remoteRest)
 remoteFlash.visible=false
 remoteLift=remoteHold=remoteTap=0
}
function updateRemote(dt){
 if(!remoteHold&&!remoteLift)return
 if(!remote?.parent||viewActive||viewBlend){parkRemote();return}
 if(!atTV())remoteHold=0
 remoteHold=Math.max(0,remoteHold-dt)
 remoteLift=T.MathUtils.clamp(remoteLift+dt*(remoteHold?2.1:-2.4),0,1)
 if(!remoteLift){parkRemote();return}
 const lift=T.MathUtils.smoothstep(remoteLift,0,1)
 if(remoteLift===1)remoteTap=Math.max(0,remoteTap-dt)
 const tap=remoteLift===1?Math.sin(Math.PI*remoteTap/.24):0
 remoteFlash.visible=tap>.25
 // Stay clear of the minimap on desktop and the channel controls on portrait screens.
 const portrait=c.aspect<1
 const side=portrait?1:-1
 const distance=portrait ? .54 : .42
 const halfHeight=distance*Math.tan(c.fov*Math.PI/360)
 remoteAim.set(side*Math.min(.29,.56*halfHeight*c.aspect),-(portrait ? .36 : .49)*halfHeight,-distance)
 remoteAim.applyQuaternion(c.quaternion).add(c.position)
 remotePose.setFromEuler(remoteAngles.set(.49-.07*tap,side*.36,side*.06,'YXZ')).premultiply(c.quaternion)
 remote.position.lerpVectors(remoteHome,remoteAim,lift)
 remote.position.y+=.14*Math.sin(Math.PI*lift)
 remote.quaternion.slerpQuaternions(remoteRest,remotePose,lift)
}

function placeTV(){
 screen??=makeScreen()
 screen.position.set(-a.w/2+.273,a.levels[0]+1.38,a.d/2-1.14)
 remote.position.set(a.w/2-1.56,a.levels[0]+.426,a.d/2-1.77)
 remote.rotation.set(0,-.42,0)
 remoteHome.copy(remote.position)
 remoteRest.copy(remote.quaternion)
 remote.add(remoteFlash)
 s.add(screen,remote)
 updateTV()
}
function updateTV(){
 const on=watching.has(a.key)
 screen.visible=on
 const index=channels.get(a.key)||0
 previous.hidden=next.hidden=channelLabel.hidden=!on
 if(on){
  paintChannel(screen,index)
  setLabel(channelLabel,'0'+(index+1)+' · '+channelNames[index])
 }
 if(soundbar)soundbar.led.material.color.setHex(on?0x53ffcd:0xdd8341)
 tv.textContent=on?'T · Tắt TV':'T · Bật TV'
 tv.setAttribute('aria-pressed',String(on))
}
tv.onclick=()=>{
 if(tv.hidden||tvControls.hidden||!atTV()||viewBlend)return
 useRemote()
 if(watching.has(a.key))watching.delete(a.key);else watching.add(a.key)
 updateTV()
}
const bedsideReady=new GLTFLoader().parseAsync(decodeModel(window.lamps.bedside).buffer,'').then(g=>{const silk=g.scene.getObjectByName('Silk');silk.material=silk.material.clone();return g.scene})
let cabinet
const bedsideLight=new T.PointLight(0xffc482,.36,2.65,1.38)
const bedsideButton=document.createElement('button'),litRooms=new Set()
bedsideButton.hidden=true
$('lamp').after(bedsideButton)
function refreshBedside(){
 const on=litRooms.has(lampKey())
 bedsideButton.textContent=on?'B · Tắt đèn ngủ':'B · Bật đèn ngủ'
 bedsideButton.title=on?'Tắt':'Bật'
 cabinet.getObjectByName('Silk').material.emissive.set(on?0xdf7825:0)
 if(on)s.add(bedsideLight);else s.remove(bedsideLight)
}
bedsideButton.onclick=()=>{
 if(bedsideButton.hidden)return
 const k=lampKey()
 if(litRooms.has(k))litRooms.delete(k);else litRooms.add(k)
 refreshBedside()
}
const drawerTravel=.222,drawerMemory=new Map()
let drawerBounds,drawers=[]
const drawerPanel=document.createElement('div')
drawerPanel.hidden=true
drawerPanel.style.cssText='position:fixed;bottom:26%;left:12px;max-width:min(160px,43vw);z-index:4;text-align:center;background:#102c2bf0;padding:7px;border-radius:12px'
document.body.append(drawerPanel)
const drawerButtons=['F','G'].map((key,i)=>{
 const btn=document.createElement('button')
 btn.onclick=()=>{
  if(drawerPanel.hidden||!drawers[i])return
  const d=drawers[i]
  if(!d.open&&drawerObstructed())return
  d.open=!d.open
  drawerMemory.set(lampKey(),drawers.map(item=>item.open))
 }
 drawerPanel.append(btn)
 return btn
})
const torchReady=new GLTFLoader().parseAsync(decodeModel(window.lamps.torch).buffer,'').then(g=>g.scene)
let torch,carriedFrom=null
const pickup=document.createElement('button'),power=document.createElement('button')
pickup.hidden=power.hidden=true
drawerPanel.append(pickup)
bedsideButton.after(power)
const beam=new T.SpotLight(0xfff1ce,10,8,.38,.55,1.7)
// Only the carried spotlight casts a shadow. Reuse its depth map while the scene is still.
r.shadowMap.enabled=true
r.shadowMap.type=T.PCFShadowMap
beam.castShadow=true
beam.shadow.mapSize.set(512,512)
beam.shadow.camera.near=.045
beam.shadow.normalBias=.006
beam.shadow.bias=-.00012
beam.shadow.autoUpdate=false
const previousLightPose=new T.Matrix4()
function enableBeamShadow(root){
 root.traverse(node=>{
  if(node.isMesh){
   node.castShadow=true
   node.receiveShadow=true
  }
 })
}
function refreshBeam(){
 if(!beam.parent)return
 c.updateMatrix()
 if(!previousLightPose.equals(c.matrix)){
  previousLightPose.copy(c.matrix)
  beam.shadow.needsUpdate=true
 }
}
ground.receiveShadow=true
beam.position.set(.12,-.12,-.07)
beam.target.position.set(0,0,-3)
s.add(c)
function setBeam(on){
 if(on){c.add(beam,beam.target);beam.shadow.needsUpdate=true}
 else c.remove(beam,beam.target)
 power.textContent=on?'H · Tắt đèn pin':'H · Bật đèn pin'
}
function returnTorch(){
 carriedFrom=null
 power.hidden=true
 setBeam(false)
 if(torch)torch.visible=true
}
power.onclick=()=>{if(carriedFrom)setBeam(!beam.parent)}
pickup.onclick=()=>{
 if(drawerPanel.hidden||pickup.hidden||!drawers[0]?.open||drawers[0].t<1)return
 if(carriedFrom===lampKey())returnTorch()
 else if(!carriedFrom){
  carriedFrom=lampKey()
  power.hidden=false
  torch.visible=false
  setBeam(true)
 }
}
function drawerObstructed(){
 const [l,,n,p]=drawerBounds
 return blocked(x,y,[[l,p-.202-drawerTravel,n,p]])
}
function updateDrawers(dt){
 if(!drawers.length)return
 const dx=cabinet.position.x-x,dy=-cabinet.position.z-y
 const close=!flight&&!seat&&dy>.2&&Math.hypot(dx,dy)<1.52&&
  dy*Math.cos(yaw)-dx*Math.sin(yaw)>.66*Math.hypot(dx,dy)
 setHidden(drawerPanel,!close)
 let extension=0
 for(const [i,d] of drawers.entries()){
  if(d.open&&d.t<1&&drawerObstructed()){
   d.open=false
   drawerMemory.set(lampKey(),drawers.map(item=>item.open))
  }
  d.t=T.MathUtils.clamp(d.t+(d.open?1:-1)*dt*2.8,0,1)
  const travel=drawerTravel*T.MathUtils.smoothstep(d.t,0,1)
  if(d.mesh.position.z!==d.base+travel)beam.shadow.needsUpdate=true
  d.mesh.position.z=d.base+travel
  extension=Math.max(extension,travel)
  if(close){
   const btn=drawerButtons[i],wait=!d.open&&drawerObstructed()
   const label=wait?'Lùi lại một bước':(i?'G':'F')+' · '+(d.open?'Đóng':'Mở')+(i?' ngăn dưới':' ngăn trên')
   if(btn.textContent!==label)btn.textContent=label
   setDisabled(btn,wait)
   setHidden(btn,i===1&&wait&&drawerButtons[0].disabled)
  }
 }
 setHidden(pickup,!drawers[0].open||drawers[0].t<1||!!(carriedFrom&&carriedFrom!==lampKey()))
 if(close&&!pickup.hidden){
  const label=carriedFrom?'V · Cất đèn pin':'V · Lấy đèn pin'
  if(pickup.textContent!==label)pickup.textContent=label
 }
 drawerBounds[1]=drawerBounds[3]-.202-extension
}
function placeBedside(){
 beam.shadow.needsUpdate=true
 drawers=[]
 drawerPanel.hidden=true
 bedsideButton.hidden=true
 s.remove(bedsideLight)
 if(cabinet)s.remove(cabinet)
 if(!bed||!cabinet)return
 const u=bed.u+1.065,v=bed.v+.925
 const bounds=[u-.2125,v-.178,u+.2125,v+.178]
 if(rects.some(([l,m,n,p])=>l<bounds[2]&&n>bounds[0]&&m<bounds[3]&&p>bounds[1]))return
 drawerBounds=[u-.18,v-.202,u+.18,v]
 rects=[...rects,bounds,drawerBounds]
 cabinet.position.set(u,a.levels[level],-v)
 bedsideLight.position.set(u,a.levels[level]+.79,-v+.25)
 enableBeamShadow(cabinet)
 s.add(cabinet)
 const saved=drawerMemory.get(lampKey())||[false,false]
 drawers=['UpperDrawer','LowerDrawer'].map((name,i)=>{
  const mesh=cabinet.getObjectByName(name)
  mesh.userData.closedZ??=mesh.position.z
  return {mesh,base:mesh.userData.closedZ,open:saved[i],t:Number(saved[i])}
 })
 drawers[0].mesh.add(torch)
 torch.position.set(0,-.062,.012)
 torch.rotation.y=.22
 torch.visible=carriedFrom!==lampKey()
 updateDrawers(0)
 bedsideButton.hidden=false
 refreshBedside()
}
function lampKey(){return a.key+'/'+level+'/'+$('unit').value}
function setLamp(){
 const on=!off.has(lampKey())
 $('lamp').textContent=on?'L · Tắt đèn':'L · Bật đèn'
 if(!level){
  rocker.rotation.x=on?.115:-.115
  led.material.emissive.set(on?0x29ff98:0xff6d22)
 }
 const fixture=lamps[level]
 if(!fixture)return
 fixture.getObjectByName('Glow').material.emissive.set(on?0xffab55:0)
 bulb.position.copy(fixture.position)
 bulb.position.y-=.11
 bulb.intensity=on?11:0
}
function hangLamps(template){
 const ray=new T.Raycaster()
 model.updateMatrixWorld()
 const u=start+Math.min(.55,a.w/a.bays*.1),z=a.d/2-Math.min(2.45,a.d*.44)
 lamps=a.levels.map((base,i)=>{
  ray.set(new T.Vector3(u,base+1.95,z),new T.Vector3(0,1,0))
  const ceiling=Math.min(ray.intersectObject(model,true)[0]?.point.y??Infinity,a.levels[i+1]??base+3.1)
  const item=template.clone()
  const glow=item.getObjectByName('Glow')
  glow.material=glow.material.clone()
  item.position.set(u,Math.max(base+2.06,ceiling-.475),z)
  item.visible=ceiling-base>=2.53
  s.add(item)
  return item
 })
 mountSwitch()
 lamps.unit=$('unit').value
 setLamp()
}
function clearLamps(){
 for(const item of lamps){s.remove(item);item.getObjectByName('Glow').material.dispose()}
 plate.visible=false;lamps=[];bulb.intensity=0
}
$('night').onclick=()=>{night=!night;$('night').textContent=night?'N · Ban ngày':'N · Buổi tối'}
$('lamp').onclick=()=>{
 const key=lampKey()
 if(off.has(key))off.delete(key);else off.add(key)
 setLamp()
}
let oilLamp,oilFlame,oilGlow,oilPool,rattanFlask,marketBasket,limeBoard,pickleJar,spoonRest
function makeOilPool(){
 // Clip the light to the flat top, inside the table's 20 mm bevel.
 // The lamp centre is 90 mm from the left edge and 100 mm from the back.
 const radius=.30,left=.07,back=.08
 const width=radius+left,depth=radius+back
 const canvas=document.createElement('canvas')
 const n=canvas.width=canvas.height=128
 const ctx=canvas.getContext('2d'),image=ctx.createImageData(n,n)
 for(let row=0;row<n;row++)for(let col=0;col<n;col++){
  const u=(col+.5)*width/n,v=(row+.5)*depth/n
  const distance=Math.hypot(u-left,v-back)
  const edge=T.MathUtils.smoothstep(Math.min(u,v),0,.014)
  const contact=T.MathUtils.smoothstep(distance,.049,.086)
  const falloff=1-T.MathUtils.smoothstep(distance,.069,radius)
  const i=(row*n+col)*4
  image.data[i]=255
  image.data[i+1]=151
  image.data[i+2]=49
  image.data[i+3]=Math.round(255*edge*contact*falloff*falloff)
 }
 ctx.putImageData(image,0,0)
 const map=new T.CanvasTexture(canvas)
 map.colorSpace=T.SRGBColorSpace
 const pool=new T.Mesh(new T.PlaneGeometry(width,depth),new T.MeshBasicMaterial({
  map,transparent:true,blending:T.AdditiveBlending,depthWrite:false,toneMapped:false
 }))
 pool.name='TableGlow'
 pool.rotation.x=-Math.PI/2
 pool.position.set(width/2-left,0,depth/2-back)
 return pool
}
function mountOilLamp(root){
 oilMode.value=oilModes.get(a.key)||"auto"
 oilLamp=root
 oilLamp.position.set(a.w/2-1.88,a.levels[0]+.426,a.d/2-2.495)
 oilFlame=root.getObjectByName('Flame')
 const chimney=root.getObjectByName('Chimney').material
 chimney.depthWrite=false
 chimney.side=T.FrontSide
 if(!oilGlow){
  const canvas=document.createElement('canvas')
  canvas.width=canvas.height=64
  const ctx=canvas.getContext('2d'),g=ctx.createRadialGradient(32,32,0,32,32,32)
  g.addColorStop(0,'#ffce67')
  g.addColorStop(.32,'#ff902556')
  g.addColorStop(1,'#ff702000')
  ctx.fillStyle=g
  ctx.fillRect(0,0,64,64)
  oilGlow=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(canvas),blending:T.AdditiveBlending,depthWrite:false}))
  oilGlow.scale.set(.14,.16,1)
  oilGlow.renderOrder=2
  oilPool=makeOilPool()
 }
 if(oilPool.parent!==root){
  root.add(oilPool)
  root.getObjectByName('Wick').add(oilGlow)
 }
 s.add(root)
}
function sky(dt){
 dusk=T.MathUtils.damp(dusk,Number(night),5,dt)
 if(oilLamp?.parent){
  const intensity=oilMode.value==='auto'?dusk:Number(oilMode.value==='on')
  oilPool.visible=oilFlame.visible=oilGlow.visible=intensity>.25
  oilPool.material.opacity=(.19+.26*dusk)*intensity
  oilGlow.material.opacity=.72*intensity
 }
 s.background.copy(daySky).lerp(darkSky,dusk)
 ambient.intensity=1.81-1.46*dusk
 light.intensity=1.85-1.63*dusk
 light.color.set(0xffe7c5).lerp(moon,dusk)
}
const moon=new T.Color(0x9bbaff)
let flight=null,doors=[],model,a,level=0,x,y,yaw=0,pitch=0,seq=0,rects=[],start,prev=0
for(const [i,row] of window.rows.entries())$('place').add(new Option(row.name,i))
function reset(inside){
 if(standingLute){
  focusView(null)
  standingLute=false
  viewTarget=null
  viewBlend=0
  c.fov=normalFov
  c.updateProjectionMatrix()
 }
 parkPickle()
 parkBasket()
 parkRemote()
 parkHandFan()
 resetWipe()
 resetRolls()
 if(coffeeStation?.action)updateCoffee(coffeeStation,3)
 restoreKettle()
 if(sipTime){teaLevel=0;teaSurface.visible=false;returnCup()}
 seat=null
 flight=null
 level=inside?+$('floor').value:0;$('floor').value=level
 rects=a.walls[level]
 start=a.entry+(+$('unit').value-Math.floor((a.bays-1)/2))*a.w/a.bays
 x=start;y=-a.d/2+(inside?.72:-3.9)
 yaw=inside&&a.entry<0?-.66:0;pitch=inside?-.22:.11
 if(model&&lamps.length&&lamps.unit!==$('unit').value){
  clearLamps()
  hangLamps(activeTemplate)
 }
 shadeFloor()
 keys.clear()
}
let shade,activeTemplate
const fanReady=new GLTFLoader().parseAsync(decodeModel(window.lamps.fan).buffer,'').then(g=>g.scene)
const fanButton=document.createElement('button'),fanRooms=new Map()
fanButton.hidden=true
$('lamp').after(fanButton)
let fan,standingFan,deskFan,rotor,fanSpeed=0,fanMode=0,fanHead,swing
const swingRooms=new Map(),swingButton=document.createElement('button')
swingButton.hidden=true
fanButton.after(swingButton)
swingButton.onclick=()=>{
 if(swingButton.hidden)return
 swing.enabled=!swing.enabled
 if(fan===deskFan)keysMoving=true
 displayFan()
}
const sweepAngle=T.MathUtils.degToRad(35)
function displayFan(){
 fanButton.textContent='Q · Quạt '+['tắt','1','2','3'][fanMode]
 fanButton.title='Đổi tốc độ quạt'
 swingButton.hidden=!fanMode
 swingButton.textContent=swing.enabled?'O · Giữ hướng':'O · Đảo gió'
}
let deskKeys=[],stopPulse=0,keysMoving=false,swingPin,pinRaisedY
function syncDeskKeys(dt,snap=false){
 if(fan!==deskFan||!deskFan)return
 stopPulse=Math.max(0,stopPulse-dt)
 keysMoving=stopPulse>0
 // The oscillation pin travels with the motor housing, in its local frame.
 for(let i=0;i<=deskKeys.length;i++){
  const pin=i===deskKeys.length
  const key=pin?swingPin:deskKeys[i]
  const down=pin?swing.enabled:i===0?stopPulse>0:fanMode===i
  const target=pin?pinRaisedY-(down ? .008 : 0):(down ? .035 : .040)
  const delta=target-key.position.y
  key.position.y=snap||Math.abs(delta)<=dt*.055?target:key.position.y+Math.sign(delta)*dt*.055
  if(key.position.y!==target)keysMoving=true
 }

}
function selectFanMode(mode){
 if(fanButton.hidden)return
 fanMode=mode
 fanRooms.set(lampKey(),fanMode)
 if(fan===deskFan){
  stopPulse=mode===0 ? .17 : 0
  keysMoving=true
 }
 displayFan()
}
fanButton.onclick=()=>selectFanMode((fanMode+1)%4)
let pencilCase,lid,lidProgress=0,lidOpen=false,caseView=false
const lidButton=document.createElement('button')
lidButton.id='caseLid'
lidButton.hidden=true
function setLid(open){
 lidOpen=open
 setLabel(lidButton,open?'Đóng hộp':'Mở hộp')
 lidButton.setAttribute('aria-expanded',String(open))
}
lidButton.onclick=()=>{if(!lidButton.hidden)setLid(!lidOpen)}
function updateCase(dt){
 setHidden(lidButton,!(caseView&&viewActive&&viewBlend===1))
 if(lidProgress===Number(lidOpen))return
 lidProgress=T.MathUtils.clamp(lidProgress+(lidOpen?1:-1)*dt/.53,0,1)
 lid.position.x=.155*T.MathUtils.smoothstep(lidProgress,0,1)
}
const pencilButton=document.createElement('button')
pencilButton.hidden=true
let pencil,pencilHome,pencilRaised=false,pencilTime=0
function setPencil(up){
 pencilRaised=up
 setLabel(pencilButton,up?'Đặt bút xuống':'Nhấc bút')
 pencilButton.setAttribute('aria-pressed',String(up))
}
pencilButton.onclick=()=>{
 if(!pencilButton.hidden)setPencil(!pencilRaised)
}
const sketchButton=document.createElement('button')
sketchButton.hidden=true
sketchButton.id='sketchLeaf'
let sketch,strokeTime=0,marginTime=0
const tipOffset=new T.Vector3(-.35,0,.93675).multiplyScalar(.054)
const nib=new T.Vector3(),inkPoint=new T.Vector3()
function makeSketch(){
 // A continuous graphite line in notebook coordinates, sampled at equal distances.
 const path=new T.Path()
 path.moveTo(-82,61)
 path.bezierCurveTo(-69,45,-86,25,-70,-5)
 const rim=a=>{
  const r=1+.041*Math.sin(8*a)+.025*Math.sin(5*a)
  return [-70+37*r*Math.sin(a),-5+31*r*Math.cos(a)]
 }
 for(let i=0;i<=100;i++)path.lineTo(...rim(.24+(2*Math.PI-.48)*i/100))
 path.lineTo(-70,-5)
 for(const a of [5.25,4.46,3.75,3.08,2.33,1.52,.85]){
  const [x,z]=rim(a)
  path.lineTo(-70+(x+70)*.89,-5+(z+5)*.89)
  path.lineTo(-70,-5)
 }
 const points=path.getSpacedPoints(480).map(v=>new T.Vector3(v.x*.001,.01035,v.y*.001))
 const vertices=[],indices=[]
 for(let i=0;i<points.length-1;i++){
  const a=points[i],b=points[i+1],base=4*i
  const angle=Math.atan2(b.z-a.z,b.x-a.x)
  const width=i<180?.00085:.00059
  const dx=Math.cos(angle),dz=Math.sin(angle)
  for(const v of [a,b]){
   const end=v===a?-.00032:.00032
   for(const w of [-width,width])vertices.push(v.x+dx*end-dz*w,v.y,v.z+dz*end+dx*w)
  }
  indices.push(base,base+1,base+2,base+2,base+1,base+3)
 }
 const g=new T.BufferGeometry()
 g.setAttribute('position',new T.Float32BufferAttribute(vertices,3))
 g.setIndex(indices)
 g.computeVertexNormals()
 const line=new T.Mesh(g,new T.MeshStandardMaterial({color:0x34494c,roughness:1}))
 return {line,points}
}
let eraser,eraseTime=0,wasOpen=false,casePan=0
const eraserHome=new T.Vector3()
function startErase(){
 // Reorder the existing ink triangles by contact time for three overlapping passes.
 const {line,points}=sketch
 const index=line.geometry.index
 if(!sketch.inkOrder){
  sketch.inkOrder=index.array.slice()
  const passes=points.slice(0,-1).map((v,i)=>{
   const lane=T.MathUtils.clamp(Math.round((v.x+.098)/.028),0,2)
   const z=T.MathUtils.clamp((v.z+.043)/.106,0,1)
   return {i,time:lane*.85+.7*(lane===1?1-z:z)}
  }).sort((a,b)=>a.time-b.time)
  sketch.times=passes.map(p=>p.time)
  sketch.wipeOrder=index.array.slice()
  passes.forEach(({i},k)=>sketch.wipeOrder.set(index.array.subarray(i*6,i*6+6),k*6))
 }
 index.array.set(sketch.wipeOrder)
 index.needsUpdate=true
 wasOpen=lidOpen
 setLid(true)
 eraseTime=.00001
 pencilButton.hidden=sketchButton.hidden=true
}
function finishErase(done){
 if(!eraseTime)return
 const g=sketch.line.geometry
 g.index.array.set(sketch.inkOrder)
 g.index.needsUpdate=true
 g.setDrawRange(0,g.index.count)
 eraser.position.copy(eraserHome)
 setLid(wasOpen)
 eraseTime=casePan=0
 if(done)clearSketch()
}
function updateErase(dt){
 if(!viewActive||viewTarget!==bookBack){finishErase(eraseTime>=4);return}
 eraseTime+=dt
 const t=eraseTime
 const smooth=T.MathUtils.smoothstep
 const travel=Math.min(t,5.6-t)
 casePan=smooth(travel,0,.58)*(1-smooth(travel,.86,1.58))
 // Both roots face the same direction. Lift clear of the rails before moving across.
 const u=T.MathUtils.clamp(t-1.6,0,2.4)
 const lane=Math.min(2,Math.floor(u/.85)),phase=u-lane*.85
 const along=T.MathUtils.clamp(phase/.7,0,1)
 const across=lane+(lane<2?smooth(phase,.7,.85):0)
 const x=-.098+.028*across
 const z=-.043+.106*(lane===1?1-along:along)
 const move=smooth(travel,.85,1.44)
 eraser.position.set(
  T.MathUtils.lerp(eraserHome.x,pencilCase.position.x-studyBook.position.x+x,move),
  T.MathUtils.lerp(eraserHome.y,.0157,move)+.14*smooth(travel,.6,1.02)*(1-smooth(travel,1.27,1.6)),
  T.MathUtils.lerp(eraserHome.z,z,move))
 const g=sketch.line.geometry
 let count=g.drawRange.start/6
 while(count<sketch.times.length&&sketch.times[count]<=t-1.6)count++
 g.setDrawRange(count*6,g.index.count-count*6)
 if(t>=5.6)finishErase(true)
}
function clearSketch(){
 strokeTime=0
 sketch?.line.removeFromParent()
 setLabel(sketchButton,'Vẽ lá sen')
}
sketchButton.onclick=()=>{
 if(sketchButton.hidden||strokeTime)return
 if(sketch?.line.parent){startErase();return}
 sketch??=makeSketch()
 sketch.line.geometry.setDrawRange(0,0)
 studyBook.add(sketch.line)
 strokeTime=.00001
 sketchButton.hidden=pencilButton.hidden=true
}
function updatePencil(dt){
 if(eraseTime){updateErase(dt);return}
 const ready=!caseView&&viewTarget===bookBack&&viewActive&&viewBlend===1
 setHidden(pencilButton,!ready||!!strokeTime)
 setHidden(sketchButton,!ready||!!strokeTime||!pencilRaised||pencilTime!==1)
 if(!ready&&pencilRaised)setPencil(false)
 if(strokeTime&&!ready)clearSketch()
 const margin=Number(!!sketch?.line.parent&&(!strokeTime||strokeTime>4.45))
 if(!strokeTime&&pencilTime===Number(pencilRaised)&&marginTime===margin)return
 marginTime=T.MathUtils.clamp(marginTime+(margin?1:-1)*dt/.4,0,1)
 const side=T.MathUtils.smoothstep(marginTime,0,1)
 pencilTime=T.MathUtils.clamp(pencilTime+(pencilRaised?1:-1)*dt/.38,0,1)
 const t=T.MathUtils.smoothstep(pencilTime,0,1)
 pencil.position.copy(pencilHome)
 pencil.position.x+=(.026-.066*side)*t
 pencil.position.y+=.042*t+.009*Math.sin(Math.PI*t)
 pencil.rotation.set(.52*t,(.48-.12*side)*t,0,'YXZ')
 if(!strokeTime)return
 strokeTime+=dt
 const contact=T.MathUtils.smoothstep(Math.min(strokeTime,4.9-strokeTime),0,.45)
 const step=Math.floor(T.MathUtils.clamp((strokeTime-.45)/4,0,1)*(sketch.points.length-1))
 sketch.line.geometry.setDrawRange(0,step*6)
 nib.copy(tipOffset).applyQuaternion(pencil.quaternion).add(pencil.position)
 pencil.rotation.set(.52+.39*contact,T.MathUtils.lerp(.48-.12*side,-.19,contact),0,'YXZ')
 inkPoint.copy(sketch.points[step])
 pencil.position.copy(nib.lerp(inkPoint,contact)).sub(inkPoint.copy(tipOffset).applyQuaternion(pencil.quaternion))
 pencil.position.y+=.014*Math.sin(Math.PI*contact)
 if(strokeTime>=4.9){
  strokeTime=0
  setLabel(sketchButton,'Dùng tẩy')
 }
}
const bookBack=document.createElement('button')
bookBack.hidden=true
bookBack.textContent='Esc · Trở lại'
bookBack.onclick=()=>focusView(null)
function tapLute(e){
 if(standingLute){focusView(null);return}
 if(!wallLute||level||seat||flight||viewTarget||holdingKettle||sipTime||basketTravel)return
 const rect=r.domElement.getBoundingClientRect()
 const ray=new T.Raycaster()
 ray.far=1.6
 ray.setFromCamera({x:2*(e.clientX-rect.left)/rect.width-1,y:1-2*(e.clientY-rect.top)/rect.height},c)
 const hit=ray.intersectObject(wallLute)[0]
 if(!hit||hit.object.isInstancedMesh)return
 // Only check the room after hitting the instrument. Hidden floors must not block taps.
 ray.far=hit.distance-.001
 const hits=[]
 s.traverseVisible(o=>{
  if(!hits.length&&o.isMesh&&o.material.visible!==false&&o.material.opacity!==0)
   ray.intersectObject(o,false,hits)
 })
 if(!hits.length)focusView(luteButton,true)
}
function tapDeskKey(e){
 if(viewTarget===bookBack){
  if(!pencilButton.hidden||!lidButton.hidden){
   const rect=r.domElement.getBoundingClientRect()
   const ray=new T.Raycaster()
   ray.setFromCamera({x:2*(e.clientX-rect.left)/rect.width-1,y:1-2*(e.clientY-rect.top)/rect.height},c)
   if(caseView){
    if(ray.intersectObject(pencilCase).length){lidButton.click();return}
   }else if(ray.intersectObject(studyBook)[0]?.object===pencil){pencilButton.click();return}
  }
  focusView(null)
  return
 }
 if(!deskFan||fan!==deskFan||!fan.parent||fanButton.hidden||seat||viewBlend||flight)return
 const rect=r.domElement.getBoundingClientRect()
 const ray=new T.Raycaster()
 ray.far=1.6
 ray.setFromCamera({x:2*(e.clientX-rect.left)/rect.width-1,y:1-2*(e.clientY-rect.top)/rect.height},c)
 const hit=ray.intersectObjects(studyLamp?.parent?[fan,studyLamp,studyBook,pencilCase]:[fan])[0]
 if(!hit)return
 const index=deskKeys.indexOf(hit.object)
 const page=studyBook?.getObjectById(hit.object.id)
 const boxHit=pencilCase?.getObjectById(hit.object.id)
 if(!page&&!boxHit&&index<0&&hit.object!==swingPin&&hit.object!==studySwitch)return
 ray.far=hit.distance-.001
 if(ray.intersectObject(model).length)return
 if(page||boxHit){caseView=!!boxHit;focusView(bookBack)}
 else if(hit.object===studySwitch)studyButton.click()
 else if(hit.object===swingPin)swingButton.click()
 else selectFanMode(index)
}
const studyButton=document.createElement('button'),studyRooms=new Set()
studyButton.hidden=true
swingButton.after(studyButton)
$('seatViews').append(pencilButton,sketchButton,lidButton,bookBack)
const studySpot=new T.SpotLight(0xffde9b,.58,.63,.68,.62,2)
studySpot.position.set(0,0,0)
let studyBook,studyLamp,studySwitch,switchTarget,switchMoving=false
function updateStudySwitch(dt){
 const delta=switchTarget-studySwitch.position.y
 switchMoving=Math.abs(delta)>dt*.03
 studySwitch.position.y=switchMoving?studySwitch.position.y+Math.sign(delta)*dt*.03:switchTarget
 if(beam.parent)beam.shadow.needsUpdate=true
}
function syncStudy(snap=false){
 const on=studyRooms.has(lampKey())
 studyLamp.getObjectByName('StudyGlow').material.emissive.set(on?0xffd88b:0)
 switchTarget=on ? .027 : .030
 switchMoving=!snap
 if(snap)studySwitch.position.y=switchTarget
 studySpot.visible=on
 studyButton.setAttribute('aria-pressed',String(on))
 setLabel(studyButton,on?'J · Tắt đèn học':'J · Bật đèn học')
}
studyButton.onclick=()=>{
 if(studyButton.hidden)return
 const key=lampKey()
 if(studyRooms.has(key))studyRooms.delete(key)
 else studyRooms.add(key)
 syncStudy()
}
function removeStudy(){
 finishErase(false)
 eraser=null
 marginTime=0
 clearSketch()
 sketchButton.hidden=true
 pencilButton.hidden=true
 if(pencil){
  pencil.position.copy(pencilHome)
  pencil.rotation.set(0,0,0,'YXZ')
  pencilTime=0
  setPencil(false)
  pencil=null
 }
 if(viewTarget===bookBack){
  focusView(null)
  viewTarget=null
  viewBlend=0
  c.fov=normalFov
  c.updateProjectionMatrix()
 }
 studyButton.hidden=true
 switchMoving=false
 studySpot.removeFromParent()
 caseView=false
 lidButton.hidden=true
 pencilCase?.removeFromParent()
 lid=null
 studyBook?.removeFromParent()
 studyLamp?.removeFromParent()
}
function placeStudy(){
 removeStudy()
 if(!studyLamp||fan!==deskFan||!fan?.parent)return
 studyLamp.position.set(1.266,a.levels[level]+.75,a.d/2-1.17)
 studySwitch=studyLamp.getObjectByName('StudySwitch')
 studyLamp.getObjectByName('StudyLight').add(studySpot)
 studySpot.target=studyLamp.getObjectByName('StudyAim')
 enableBeamShadow(studyLamp)
 pencil=studyBook.getObjectByName('StudyPencil')
 if(pencil){
  pencilHome=pencil.position.clone()
  setPencil(false)
 }
 studyBook.position.set(1.024,a.levels[level]+.75,a.d/2-1.363)
 studyBook.rotation.y=Math.PI
 enableBeamShadow(studyBook)
 pencilCase.position.copy(studyBook.position)
 pencilCase.position.x=.724
 pencilCase.rotation.y=Math.PI
 eraser=pencilCase.getObjectByName('StudyEraser')
 eraserHome.copy(eraser.position)
 lid=pencilCase.getObjectByName('BambooLid')
 lid.position.x=lidProgress=0
 setLid(false)
 enableBeamShadow(pencilCase)
 s.add(studyLamp,studyBook,pencilCase)
 studyButton.hidden=false
 syncStudy(true)
}
function placeFan(){
 swingButton.hidden=true
 fanButton.hidden=true
 fan?.removeFromParent()
 const desk=level>0&&deskFan&&rects.some(([l,m,n,p])=>
  Math.abs(l+.13)<.002&&Math.abs(n-1.49)<.002&&Math.abs((m+p+a.d)/2-1.17)<.002)
 fan=desk?deskFan:standingFan
 if(!sofa||!fan||!model)return
 if(desk){
  // The existing desk collider already covers the base and full head sweep.
  fan.position.set(.12,a.levels[level]+.75,a.d/2-1.17)
  fan.rotation.y=Math.PI-.43
 }else{
  const u=sofa.u+.115,v=sofa.v+(level?-1.55:1.58)
  const bounds=[u-.27,v-.27,u+.27,v+.27]
  if(rects.some(([l,m,n,p])=>l<bounds[2]&&n>bounds[0]&&m<bounds[3]&&p>bounds[1]))return
  rects=[...rects,bounds]
  fan.position.set(u,a.levels[level],-v)
  fan.rotation.y=level?-2.35:-.78
 }
 rotor=fan.getObjectByName('Canh_quat')
 fanHead=rotor.parent
 const room=lampKey()
 if(!swingRooms.has(room))swingRooms.set(room,{enabled:true,phase:0})
 swing=swingRooms.get(room)
 fanHead.rotation.y=sweepAngle*Math.sin(swing.phase)
 enableBeamShadow(fan)
 s.add(fan)
 fanMode=fanRooms.get(lampKey())||0
 stopPulse=0
 keysMoving=false
 if(desk){
  deskKeys=Array.from({length:4},(_,i)=>fan.getObjectByName('DeskKey'+i))
  const pin=fanHead.getObjectByName('SwingPin')
  if(pin!==swingPin){
   swingPin=pin
   pinRaisedY=pin.position.y
  }
  syncDeskKeys(0,true)
 }
 fanSpeed=[0,5,10,16][fanMode]
 fanButton.hidden=false
 displayFan()
 beam.shadow.needsUpdate=true
}
const fanDelta=new T.Vector3(),fanAxis=new T.Vector3(),beamOrigin=new T.Vector3()
function updateFan(dt){
 if(fanButton.hidden||(!fanMode&&!fanSpeed&&!keysMoving))return
 const controlsMoving=keysMoving
 if(controlsMoving)syncDeskKeys(dt)
 fanSpeed=T.MathUtils.damp(fanSpeed,[0,5,10,16][fanMode],fanMode?4:2.5,dt)
 if(fanSpeed<.025&&!fanMode)fanSpeed=0
 rotor.rotation.z=(rotor.rotation.z-fanSpeed*dt)%(2*Math.PI)
 if(swing.enabled){
  swing.phase=(swing.phase+dt*fanSpeed*.084)%(2*Math.PI)
  fanHead.rotation.y=sweepAngle*Math.sin(swing.phase)
 }
 if(!beam.parent||beam.shadow.needsUpdate)return
 // Include the base keys in the light-cone test while they move.
 const radius=controlsMoving ? .34 : .25
 beam.getWorldPosition(beamOrigin)
 beam.target.getWorldPosition(fanAxis).sub(beamOrigin).normalize()
 rotor.getWorldPosition(fanDelta).sub(beamOrigin)
 const along=fanDelta.dot(fanAxis)
 if(along>-radius&&along<beam.distance+radius&&fanDelta.lengthSq()-along*along<(Math.max(0,along)*Math.tan(beam.angle)+radius)**2)
  beam.shadow.needsUpdate=true
}
function shadeFloor(){
 sofa=findSofa()
 bed=findBed()
 placeBedside()
 placeFan()
 placeStudy()
 setLamp()
 if(shade){s.remove(shade);shade.material.map.dispose();shade.material.dispose();shade.geometry.dispose()}
 const canvas=document.createElement('canvas'),scale=Math.min(60,1024/Math.max(a.w,a.d))
 canvas.width=Math.ceil(a.w*scale);canvas.height=Math.ceil(a.d*scale)
 const brush=canvas.getContext('2d')
 brush.fillStyle='#271a10'
 for(const [l,m,n,p] of rects){
  if((n-l)*(p-m)<.04)continue
  brush.fillRect((l+a.w/2)*scale,(a.d/2-p)*scale,(n-l)*scale,(p-m)*scale)
 }
 const blur=canvas.cloneNode(),dst=blur.getContext('2d')
 dst.filter='blur('+scale*.14+'px)';dst.drawImage(canvas,0,0)
 shade=new T.Mesh(new T.PlaneGeometry(a.w-.24,a.d-.24),new T.MeshBasicMaterial({map:new T.CanvasTexture(blur),opacity:.36,transparent:true,depthWrite:false}))
 shade.rotation.x=-Math.PI/2;shade.position.y=a.levels[level]+.012;s.add(shade)
}
function menu(id,n,label,value){
 let el=$(id);el.replaceChildren()
 for(let i=0;i<n;i++)el.add(new Option(label+(i+1),i))
 el.value=value;el.hidden=n===1
}
// A classic script works on file:// too. Cache the parsed scenes across house changes.
let kitchenPromise
async function parseKitchenProp(key){
 const raw=decodeModel(window.kitchenProps[key])
 const stream=new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))
 return new GLTFLoader().parseAsync(await new Response(stream).arrayBuffer(),'')
}
async function loadKitchen(){
 if(!window.kitchenProps)await new Promise((resolve,reject)=>{
  const script=document.createElement('script')
  script.src='kitchen-props.js'
  script.onload=()=>{script.remove();resolve()}
  script.onerror=()=>{script.remove();reject(new Error(script.src))}
  document.head.append(script)
 })
 const props=await Promise.all([waterReady(), filterReady(), cookerReady(), bowlReady(), rackReady(), kettleReady(), cupReady(), phinReady(), breakfastReady(), sticksReady(), tissueReady(), binReady(), clockReady(), soundbarReady(),parseKitchenProp('tray'),parseKitchenProp('woven'),parseKitchenProp('oil'),parseKitchenProp('flask'),parseKitchenProp('basket'),parseKitchenProp('greens'),parseKitchenProp('board'),parseKitchenProp('pickle'),parseKitchenProp('spoonRest'),parseKitchenProp('deskFan'),parseKitchenProp('study'),parseKitchenProp('notebook'),parseKitchenProp('pencilCase'),parseKitchenProp('lute')])
 delete window.kitchenProps
 return props
}
function kitchenAssets(){
 return kitchenPromise??=loadKitchen().catch(error=>{
  console.error(error)
  kitchenPromise=null
  delete window.kitchenProps
  return null
 })
}
// Only roots fixed to the ground floor. Carried items and the TV screen
// manage their own visibility and must never inherit a cached hidden state.
const floorProps=[]
const lastFloorEye=new T.Vector3()
let floorFiltered=false,kitchenDivider=null
function showFloorProps(){
 if(!floorFiltered)return
 for(const {root} of floorProps)root.visible=true
 floorFiltered=false
}
function cacheFloorProps(){
 // Only the solid ground-floor partition from tour.py, never furniture or doorways.
 kitchenDivider=a.key.startsWith('nha-o/nha-ong-')&&a.walls[0].find(
  ([l,v,r,w])=>l===-.12&&v===.59&&r===1.8&&w===.71)
 if(a.levels.length<2||a.stairs.length!==1)return
 for(const root of [wallClock?.root,soundbar?.root,remote,lotusTray,wovenFan,oilLamp,rattanFlask,marketBasket,limeBoard,pickleJar,spoonRest,dishRack,purifier,
                    tissueBox,tissueBin,breakfast,utensils?.scene,coffeeStation?.root]){
  if(root?.parent!==s)continue
  const box=new T.Box3().setFromObject(root).expandByScalar(.04)
  if(root===lotusTray)box.max.y+=.25
  if(root===coffeeStation?.root)box.max.y+=.3
  if(!box.isEmpty()&&box.max.y<a.levels[1])floorProps.push({root,box})
 }
}
function behindDivider(eye,box,plane){
 const {min,max}=box
 // Eye and bounds are within the solid wall height, so only X needs projecting.
 const floor=a.levels[0]
 if(max.z>=plane-.06||min.y<=floor||max.y>=floor+2.72)return false
 const near=(eye.z-plane)/(eye.z-max.z),far=(eye.z-plane)/(eye.z-min.z)
 const left=eye.x+(min.x-eye.x)*(min.x<eye.x?near:far)
 const right=eye.x+(max.x-eye.x)*(max.x>eye.x?near:far)
 return left>kitchenDivider[0]+.015&&right<kitchenDivider[2]-.015
}
function updateFloorProps(){
 if(!floorProps.length)return
 const eye=c.position,slab=a.levels[1]+.004
 if(beam.parent){showFloorProps();return}
 const ground=eye.y<=slab+.04
 const plane=kitchenDivider?-(kitchenDivider[1]+kitchenDivider[3])/2:Infinity
 if(ground&&(eye.z<=plane+.12||eye.y<=a.levels[0]+.02||eye.y>=a.levels[0]+2.70)){
  showFloorProps()
  return
 }
 if(floorFiltered&&lastFloorEye.equals(eye))return
 floorFiltered=true
 lastFloorEye.copy(eye)
 if(ground){
  for(const {root,box} of floorProps)root.visible=!behindDivider(eye,box,plane)
  return
 }
 // Project the near and far faces of each box onto the solid floor in
 // tour.py. Keep the whole group if any ray could pass the stair opening.
 const left=a.stairs[0]-a.half-.04,right=a.stairs[0]+a.half+.04
 const front=-a.begin+.04,back=-a.end-.04
 const w=a.w/2-.16,d=a.d/2-.16
 for(const {root,box:{min,max}} of floorProps){
  const p=(eye.y-slab)/(eye.y-min.y),q=(eye.y-slab)/(eye.y-max.y)
  const x0=eye.x+(min.x-eye.x)*(min.x<eye.x?q:p)
  const x1=eye.x+(max.x-eye.x)*(max.x>eye.x?q:p)
  const z0=eye.z+(min.z-eye.z)*(min.z<eye.z?q:p)
  const z1=eye.z+(max.z-eye.z)*(max.z>eye.z?q:p)
  root.visible=x0< -w||x1>w||z0< -d||z1>d||
   (x0<=right&&x1>=left&&z0<=front&&z1>=back)
 }
}
async function load(){
 removeStudy()
 pencilCase=null
 studyBook=null
 studyLamp=null
 deskFan=null
 showFloorProps()
 floorProps.length=0
 clearWater()
 returnTorch()
 let id=++seq
 parkCup()
 parkCap()
 parkBasket()
 parkPickle()
 garnish.removeFromParent()
 spoonRest?.removeFromParent()
 pickleJar?.removeFromParent()
 limeBoard?.removeFromParent()
 marketBasket?.removeFromParent()
 rattanFlask?.removeFromParent()
 oilLamp?.removeFromParent()
 wovenFan?.removeFromParent()
 lotusTray?.removeFromParent()
 if(screen)s.remove(screen,remote)
 tv.hidden=true
 clearLamps();doors=[]
 fridge=[]
 fridgePanel.hidden=true
 const original=window.rows[+$('place').value]
 const kitchen=window.kitchens?.find(row=>row.key===original.key)
 const pendingKitchen=kitchen?kitchenAssets():null
 a=kitchen||original;$('msg').textContent='Đang nạp…'
 if(model){s.remove(model);model.traverse(o=>{o.geometry?.dispose();o.material?.map?.dispose();o.material?.dispose()});model=null}
 menu('floor',a.levels.length,'Tầng ',0);menu('unit',a.bays,'Căn ',Math.floor((a.bays-1)/2));reset(false)
 $('size').textContent=+a.w.toFixed(2)+' × '+a.d+' m · '+a.levels.length+' tầng'
 const path=(kitchen?'tham-quan-bep/':'tham-quan/')+a.key
 $('glb').href='../../mo-hinh/'+path+'.glb';$('blend').href='../../file-blender/'+path+'.blend'
 let tag=document.createElement('script')
 tag.src='data/'+(kitchen?'bep-':'')+a.key.split('/')[1]+'.js'
 tag.onload=async()=>{
 tag.remove()
 const encoded=window.data
 window.data=null
 if(id!==seq)return
 const raw=decodeModel(encoded)
 const buf=await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
 if(id!==seq)return
 const g=await new GLTFLoader().parseAsync(buf,'')
 if(id!==seq)return
 const template=await fixtures[/^(nha-|an-uong)/.test(a.key)?0:1]
 if(id!==seq)return
 if(sofa){[remote,cabinet,torch,standingFan]=await Promise.all([remoteReady,bedsideReady,torchReady,fanReady]);if(id!==seq)return;placeTV()}
 if(kitchen){
  const props=await pendingKitchen
  if(id!==seq)return
  if(!props){$('msg').textContent='Thiếu phụ kiện bếp. Chọn lại nhà để thử lại.';return}
  const [item,machine,pot,dishes,rack,kettleModel,cupModel,phinModel,breakfastModel,pairModel,tissueModel,binModel,clockModel,barModel,trayModel,fanModel,oilModel,flaskModel,basketModel,greensModel,boardModel,pickleModel,restModel,deskModel,studyModel,bookModel,caseModel,luteModel]=props
  pencilCase=caseModel.scene
  studyBook=bookModel.scene
  studyLamp=studyModel.scene
  deskFan=deskModel.scene
  dishRack=rack
  dishRack.position.set(.665,a.levels[0]+.886,.49-a.d/2)
  enableBeamShadow(dishRack)
  s.add(dishRack)
  dishRack.getObjectByName('Bowl').getWorldPosition(rackSpot)
  bowl=dishes
  resetTea(cupModel)
  kettle=kettleModel
  hob.add(kettle)
  kettle.add(mist)
  heat=boiled=0
  cupsLeft=kettleCapacity
  mist.visible=false
  setKettle(0)
  placeCooker(pot)
  placePhin(phinModel)
  mountClock(clockModel,g.scene)
  mountLute(luteModel.scene)
  mountSoundbar(barModel)
  lotusTray=trayModel.scene
  mountLotusPot()
  lotusCup=lotusTray.getObjectByName('LotusCup')
  if(lotusCup){
   cupHome.copy(lotusCup.position)
   lotusMark=lotusTray.getObjectByName('Tea3')
   lotusTea=lotusTray.getObjectByName('LotusTea')
   if(lotusMark.parent!==lotusCup)lotusCup.attach(lotusMark)
   if(lotusTea){
    if(lotusTea.parent!==lotusCup){
     lotusCup.attach(lotusTea)
     const indices=[]
     for(let i=1;i<19;i++)indices.push(0,i,i+1)
     lotusTea.geometry.setIndex(indices)
    }
    lotusCount=0
    finishLotusSip()
   }
   parkCup()
  }
  lotusTray.position.set(a.w/2-1.69,a.levels[0]+.426,a.d/2-1.98)
  wovenFan=fanModel.scene
  wovenFan.position.set(a.w/2-1.797,a.levels[0]+.426,a.d/2-1.692)
  wovenFan.rotation.y=-.42
  handHome.copy(wovenFan.position)
  handRest.copy(wovenFan.quaternion)
  handGrip.copy(wovenFan.getObjectByName('FanGrip').position)
  handStart.copy(handGrip).applyQuaternion(handRest).add(handHome)
  parkHandFan()
  mountOilLamp(oilModel.scene)
  rattanFlask=flaskModel.scene
  flaskCork=rattanFlask.getObjectByName('FlaskCork')
  if(flaskCork)corkHome.copy(flaskCork.position)
  flaskCap=rattanFlask.getObjectByName('FlaskCap')
  capHome.copy(flaskCap.position)
  mountFlask(rattanFlask)
  parkCap()
  rattanFlask.position.set(1.18,a.levels[0]+.751,2.89-a.d/2)
  enableBeamShadow(rattanFlask)
  s.add(rattanFlask)
  marketBasket=basketModel.scene
  marketBasket.position.set(.75,a.levels[0]+.457,3.207-a.d/2)
  greensModel.scene.position.y=.228
  marketBasket.add(greensModel.scene)
  basketHome.copy(marketBasket.position)
  marketBasket.getObjectByName('Cam').getWorldPosition(basketGrip)
  enableBeamShadow(marketBasket)
  s.add(marketBasket)
  limeBoard=boardModel.scene
  limeBoard.position.set(1.14,a.levels[0]+.75,2.425-a.d/2)
  enableBeamShadow(limeBoard)
  s.add(limeBoard)
  pickleJar=pickleModel.scene
  pickleJar.position.set(.415,a.levels[0]+.75,2.405-a.d/2)
  enableBeamShadow(pickleJar)
  pickleJar.getObjectByName('PickleGlass').castShadow=false
  pickleLid=pickleJar.getObjectByName('PickleLid')
  lidHome.copy(pickleLid.position)
  pickleLid.attach(pickleJar.getObjectByName('PickleGrip'))
  parkPickle()
  s.add(pickleJar)
  spoonRest=restModel.scene
  spoonRest.position.set(.507,a.levels[0]+.75,2.455-a.d/2)
  s.add(spoonRest)
  spoonRest.getObjectByName('SpoonSeat').getWorldPosition(spoonSeat)
  parkSeasonSpoon()
  enableBeamShadow(spoonRest)
  s.add(lotusTray,wovenFan)
  tissueBox=tissueModel
  tissueBox.position.set(.326,a.levels[0]+.75,2.66-a.d/2)
  enableBeamShadow(tissueBox)
  s.add(tissueBox)
  tissueBin=binModel
  tissueBin.position.set(.411,a.levels[0]+.75,2.844-a.d/2)
  s.add(tissueBin)
  enableBeamShadow(tissueBin)
  binLid=tissueBin.getObjectByName('Lid')
  tissueBin.getObjectByName('Opening').getWorldPosition(binOpening)
  setupTissues()
  breakfast=breakfastModel
  breakfast.position.set(.75,a.levels[0]+.766,2.86-a.d/2)
  utensils=pairModel
  utensils.scene.position.set(.582,a.levels[0]+.75,2.47-a.d/2)
  s.add(utensils.scene)
  enableBeamShadow(utensils.scene)
  enableBeamShadow(breakfast)
  setupRolls()
  seasoned=false
  breakfast.getObjectByName('Sauce').getWorldPosition(seasonTarget)
  restGarnish()
  s.add(breakfast)
  water=item
  purifier=machine
  purifier.position.set(-.38,a.levels[0]+.886,.49-a.d/2)
  enableBeamShadow(purifier)
  s.add(purifier)
 }
 model=g.scene;enableBeamShadow(model);s.add(model);activeTemplate=template;hangLamps(template);if(sofa)shadeFloor()
 if(kitchen)fridge=['Freezer','Chiller'].map(name=>({mesh:model.getObjectByName(name),t:0,open:false}))
 if(kitchen){storeWater();cacheFloorProps()}
 doors=a.doors.map(([u,v,w],i)=>({u,v,w,t:0,open:false,L:model.getObjectByName('Leaf'+i+'L'),R:model.getObjectByName('Leaf'+i+'R')}))
 $('msg').textContent=''}
 tag.onerror=()=>{tag.remove();if(id===seq)$('msg').textContent='Thiếu dữ liệu'}
 document.head.append(tag)
}
$('place').onchange=load
$('unit').onchange=$('floor').onchange=$('go').onclick=()=>reset(true)
$('reset').onclick=()=>reset(false)
$('eye').oninput=()=>$('height').textContent=(+$('eye').value).toFixed(2)+' m'
$('action').onclick=interact
const options=$('options'),miniMap=document.querySelector('aside')
function closePanels(){
 options.setAttribute('aria-expanded','false')
 miniMap.classList.remove('open')
}
options.onclick=()=>{
 const open=options.getAttribute('aria-expanded')==='true'
 closePanels()
 if(!open)options.setAttribute('aria-expanded','true')
}
$('showMap').onclick=()=>{closePanels();miniMap.classList.add('open')}
$('hideMap').onclick=closePanels
document.addEventListener('pointerdown',e=>{
 if(!e.target.closest('#tools,#options,aside'))closePanels()
})
$('reset').addEventListener('click',closePanels)
matchMedia('(max-width:900px)').addEventListener('change',closePanels)
onkeydown=e=>{
 if(!e.repeat&&e.code==='BracketLeft')tune(-1)
 if(!e.repeat&&e.code==='BracketRight')tune(1)
 if(!e.repeat&&e.code==='Equal'&&!e.ctrlKey&&!e.metaKey)clockButton.click()
 if(!e.repeat&&e.code==='Comma'&&!e.ctrlKey&&!e.metaKey&&!e.altKey)(viewTarget===flaskButton?corkButton:drinkLotus).click()
 if(!e.repeat&&e.code==='Period'&&!e.ctrlKey&&!e.metaKey&&!e.altKey)(viewTarget===pickleView?pickleToggle:viewTarget===flaskButton?capButton:cupButton).click()
 if(!e.repeat&&e.code==='Slash'&&!e.ctrlKey&&!e.metaKey&&!e.altKey)(seat?.dining?limeButton:trayButton).click()
 if(e.code==='Escape'){basketUp=false;focusView(null)}
 if(!e.repeat&&(e.code==='Minus'||e.code==='NumpadSubtract'))wipeButton.click()
 if(!e.repeat&&e.code==='Digit8')startCoffee('stir')
 if(!e.repeat&&e.code==='Digit9')startCoffee('drink')
 if(!e.repeat&&(e.code==='Digit0'||e.code==='Numpad0'))rollButton.click()
 if(!e.repeat&&e.code==='Digit7')brewButton.click()
 if(!e.repeat&&e.code==='Digit6')carryKettle()
 if(!e.repeat&&e.code==='Digit5')sipTea.click()
 if(!e.repeat&&e.code==='Digit4')(viewTarget===pickleView?seasonButton:viewTarget===flaskButton?flaskUse:viewTarget===trayButton?refillLotus:pourButton).click()
 if(!e.repeat&&e.code==='Digit3')kettleButton.click()
 if(!e.repeat&&['Digit1','Digit2'].includes(e.code))burners[Number(e.code[5])-1].button.click()
 if(!e.repeat&&e.code==='KeyY')eatButton.click()
 if(!e.repeat&&e.code==='KeyM')carryButton.click()
 if(!e.repeat&&e.code==='KeyI')serveRice.click()
 if(!e.repeat&&e.code==='KeyK')riceLid.click()
 if(!e.repeat&&e.code==='KeyJ'&&!e.ctrlKey&&!e.metaKey&&!e.altKey)(studyButton.hidden?ricePower:studyButton).click()
 if(e.code==='Escape')closePanels()
 if(!e.repeat&&e.code==='KeyP')holdingKettle?fillKettle():refill.click()
 if(!e.repeat&&e.code==='KeyX')takeWater.click()
 if(!e.repeat&&e.code==='KeyU')sipWater.click()
 if(!e.repeat&&e.code==='KeyZ')fridgeButtons[0].click()
 if(!e.repeat&&e.code==='KeyC')fridgeButtons[1].click()
 if(!e.repeat&&e.code==='KeyO')swingButton.click()
 if(!e.repeat&&e.code==='KeyQ')fanButton.click()
 if(!e.repeat&&e.code==='KeyV')pickup.click()
 if(!e.repeat&&e.code==='KeyH')power.click()
 if(!e.repeat&&e.code==='KeyF')drawerButtons[0].click();if(!e.repeat&&e.code==='KeyG'&&!e.ctrlKey&&!e.metaKey&&!e.altKey)(atFlask()?pickleView:atTV()?handButton:drawerButtons[1]).click();if(!e.repeat&&e.code==='KeyB'&&!e.ctrlKey&&!e.metaKey&&!e.altKey)(!basketButton.hidden?basketButton:atFlask()?flaskButton:atTV()?oilButton:bedsideButton).click();if(!e.repeat&&e.code==="KeyT")tv.click();if(!e.repeat&&e.code==="KeyN")$("night").click();if(!e.repeat&&e.code==="KeyL")$("lamp").click();if(e.code==='KeyE'&&!e.repeat)interact();if(e.code==='KeyR')reset(false);keys.add(e.code)}
onkeyup=e=>keys.delete(e.code);onblur=()=>keys.clear()
for(const [i,btn] of [...$('pad').children].entries()){
 let key=['KeyA','KeyW','KeyS','KeyD'][i]
 btn.onpointerdown=e=>{btn.setPointerCapture(e.pointerId);keys.add(key)}
 btn.onlostpointercapture=()=>keys.delete(key)
}
let drag
let deskTap=null
r.domElement.onpointerup=e=>{
 if(deskTap?.pointerId===e.pointerId&&Math.hypot(e.clientX-deskTap.clientX,e.clientY-deskTap.clientY)<5){if(level)tapDeskKey(e);else tapLute(e)}
 deskTap=null
}
r.domElement.onpointerdown=e=>{deskTap=e.button===0&&e.isPrimary&&(level?deskFan&&fan===deskFan:wallLute)?e:null;drag=e;r.domElement.setPointerCapture(e.pointerId);document.activeElement.blur()}
r.domElement.onlostpointercapture=()=>{drag=deskTap=null}
r.domElement.onpointermove=e=>{if(deskTap&&Math.hypot(e.clientX-deskTap.clientX,e.clientY-deskTap.clientY)>=5)deskTap=null;if(drag){if(viewBlend){drag=e;return}yaw-=(e.clientX-drag.clientX)*.005;pitch=T.MathUtils.clamp(pitch-(e.clientY-drag.clientY)*.005,-1.4,1.4);drag=e}}
function nearby(){
 if(level||flight||y> -a.d/2+1.36)return
 return doors.find(o=>Math.abs(x-o.u)<o.w/2+.38&&Math.abs(y-o.v)<2.25)
}
let seat=null,sofa=null,bed=null
function findBed(){
 if(!level||!a.key.startsWith('nha-o/nha-ong-'))return null
 // Match the double bed frame, excluding its quilt and headboard.
 const frame=rects.find(([l,m,n,p])=>Math.abs(n-l-1.55)<.003&&Math.abs(p-m-2)<.003)
 if(!frame)return null
 const [l,m,n,p]=frame
 return {u:(l+n)/2,v:(m+p)/2}
}
function canRest(){
 if(!bed||!model||flight)return false
 const dx=bed.u-x,dy=bed.v-y
 if(dy<-.77||dy>1.8||Math.abs(dx)>1.48)return false
 if(Math.hypot(Math.max(0,Math.abs(dx)-.775),Math.max(0,dy-1))>.8)return false
 return -Math.sin(yaw)*dx+Math.cos(yaw)*dy>.5*Math.hypot(dx,dy)
}
function findSofa(){
 if(!a.key.startsWith('nha-o/nha-ong-'))return null
 // Match the frame in tour.py lounge(), using actual exported collision bounds.
 const frame=rects.find(([l,m,n,p])=>Math.abs(n-l-.87)<.003&&Math.abs(p-m-2.2)<.003)
 if(!frame)return null
 const [l,m,n,p]=frame
 return {u:(l+n)/2-.055,v:(m+p)/2}
}
function canSit(){
 if(!model||!sofa||flight||level!==+$('floor').value)return false
 const dx=sofa.u-x,dy=sofa.v-y
 return dx>.35&&dx<1.52&&Math.abs(dy)<1.48&&
  -Math.sin(yaw)*dx+Math.cos(yaw)*dy>.55*Math.hypot(dx,dy)
}
function updateSeat(dt){
 if(!seat)return
 const q=seat
 q.t=T.MathUtils.clamp(q.t+(q.leaving?-1:1)*dt*1.65,0,1)
 const t=T.MathUtils.smoothstep(q.t,0,1)
 x=T.MathUtils.lerp(q.x,q.targetX,t)
 y=T.MathUtils.lerp(q.y,q.target,t)
 if(q.leaving||q.t<1){
  yaw=q.yaw+q.turn*t
  pitch=T.MathUtils.lerp(q.pitch,q.pitchFrom??q.targetPitch,t)
 }else if(!q.arrived){
  yaw=q.yaw+q.turn;pitch=q.targetPitch;q.arrived=true
 }
 if(q.leaving&&!q.t){seat=null;keys.clear()}
}
const rollButton=document.createElement('button')
rollButton.hidden=true
rollButton.style.cssText='position:fixed;right:12px;top:17%;max-width:43vw;z-index:4;background:#ffda98;color:#163e45'
document.body.append(rollButton)
const sticksReady=()=>parseKitchenProp('sticks').then(({scene})=>{
 const axis=new T.Vector3(0,-.056,-1).normalize()
 const pair=['LeftStick','RightStick'].map((name,i)=>{
  const mesh=scene.getObjectByName(name),sign=i?1:-1
  const direction=new T.Vector3(-.48,.72,-.55+sign*.095).normalize()
  return {mesh,home:mesh.position.clone(),sign,grip:new T.Quaternion().setFromUnitVectors(axis,direction)}
 })
 return {scene,pair}
})
let utensils=null
const stickTarget=new T.Vector3()
function restPair(){
 if(!utensils)return
 for(const {mesh,home} of utensils.pair){
  mesh.position.copy(home)
  mesh.quaternion.identity()
 }
}
function movePair(roll,t){
 const smooth=T.MathUtils.smoothstep
 const blend=smooth(t,-.54,0)*(1-smooth(t,3.16,3.76))
 const gap=.014+.012*(1-smooth(t,.18,.35))
 stickTarget.copy(roll.position).add(breakfast.position).sub(utensils.scene.position)
 stickTarget.y+=.108*(1-smooth(t,0,.23))
 for(const {mesh,home,sign,grip} of utensils.pair){
  mesh.position.lerpVectors(home,stickTarget,blend)
  mesh.position.z+=sign*gap*blend
  mesh.position.y+=.145*Math.sin(Math.PI*blend)
  mesh.quaternion.identity().slerp(grip,blend)
 }
}
const dipPoint=new T.Vector3(),mouthPoint=new T.Vector3()
// Two overlapping crests share one annulus, just inside the 29 mm sauce radius.
const crestGeometry=new T.RingGeometry(.0255,.028,40)
const sauceWaves=Array.from({length:2},()=>{
 const wave=new T.Mesh(crestGeometry,new T.MeshBasicMaterial({
  color:0xffefab,transparent:true,depthWrite:false
 }))
 wave.rotation.x=-Math.PI/2
 wave.position.y=.00045
 wave.visible=false
 wave.raycast=()=>{}
 return wave
})
function sauceWave(index,age,dipping=false){
 const wave=sauceWaves[index]
 const t=age/(dipping ? .48:.42)
 wave.visible=t>=0&&t<1
 if(!wave.visible)return
 const start=dipping ? .48:.1
 wave.scale.setScalar(start+(1-start)*t*(1.6-.6*t))
 wave.material.opacity=.87*(1-t*t)
}
let limeSlice,limeTime=0,limeSpent=false
const limeHome=new T.Vector3(),limeAim=new T.Vector3()
const limeButton=document.createElement('button')
limeButton.hidden=true
limeButton.style.cssText=rollButton.style.cssText+';top:calc(17% + 46px)'
document.body.append(limeButton)
const limeDrop=new T.Mesh(new T.SphereGeometry(.0036,8,5),new T.MeshBasicMaterial({color:0xf4fc8a}))
limeDrop.scale.y=1.75
limeDrop.visible=false
function resetLime(){
 limeTime=0
 limeButton.hidden=true
 limeDrop.visible=false
 if(!limeSlice)return
 limeDrop.position.copy(limeHome)
 limeSlice.position.copy(limeHome)
 limeSlice.rotation.z=0
 limeSlice.scale.z=1
}
limeButton.onclick=()=>{
 if(limeButton.hidden||!atFlask()||viewTarget||rollBusy()||limeSpent)return
 limeTime=.001
 // Local coordinates of the sauce surface relative to the cutting board.
 breakfast.getObjectByName('Sauce').getWorldPosition(limeAim)
 limeBoard.worldToLocal(limeAim)
 limeAim.y+=.107
 limeAim.x+=.026*Math.cos(1.14)
}
function updateLime(dt,seated){
 setHidden(limeButton,!seated)
 if(!seated)return
 if(limeTime){
  const t=limeTime+=dt,smooth=T.MathUtils.smoothstep
  const reach=smooth(t,0,.58)-smooth(t,3.42,4)
  const lift=smooth(t,.76,1.13)-smooth(t,2.87,3.24)
  const cross=smooth(t,1.13,1.8)-smooth(t,2.2,2.87)
  const pinch=smooth(t,1.74,1.94)-smooth(t,2.12,2.32)
  const pos=limeSlice.position.copy(limeHome)
  pos.y+=.19*lift
  pos.lerp(limeAim,cross)
  limeSlice.rotation.z=1.14*cross
  limeSlice.scale.z=1-.32*pinch
  stickTarget.copy(pos).add(limeBoard.position).sub(utensils.scene.position)
  stickTarget.y+=.086*(1-smooth(t,.58,.75)+smooth(t,3.25,3.42))
  const gap=.025*limeSlice.scale.z+.012*(1-smooth(t,.65,.76)+smooth(t,3.24,3.35))
  for(const {mesh,home,sign,grip} of utensils.pair){
   mesh.position.lerpVectors(home,stickTarget,smooth(reach,.32,.86))
   mesh.position.z+=sign*gap*reach
   mesh.position.y+=.205*Math.sin(Math.PI*reach)
   mesh.quaternion.identity().slerp(grip,reach)
  }
  // Each drop reaches the surface at the end of its 200 ms fall.
  sauceWave(0,t-2)
  sauceWave(1,t-2.2)
  limeDrop.visible=t>=1.8&&t<2.2
  if(limeDrop.visible){
   const fall=((t-1.8)*5)%1
   limeDrop.position.copy(limeAim)
   limeDrop.position.x-=.026*Math.cos(1.14)
   const rim=.026*Math.sin(1.14)
   limeDrop.position.y-=rim+(.107-rim)*fall*fall
  }
  reachCache.spot=null
  if(beam.visible)beam.shadow.needsUpdate=true
  if(t>=4){resetLime();restPair();limeSpent=true}
 }
 setDisabled(limeButton,rollBusy()||limeSpent)
 setLabel(limeButton,limeSpent?'Đã vắt chanh':limeTime?'Đang vắt…':'/ · Vắt chanh')
}
// The tip travels from +38 mm to -4 mm. Invert smoothstep at the waterline.
const contactFraction=.5-Math.sin(Math.asin(1-2*38/42)/3)
const dipIn=1.34+.37*contactFraction,dipOut=1.92+.33*(1-contactFraction)
let rolls=[],rollIndex=0,rollTime=0
function resetRolls(){
 for(const wave of sauceWaves)wave.visible=false
 resetLime()
 if(rollTime){
  const {mesh,home}=rolls[rollIndex]
  mesh.visible=true
  mesh.position.copy(home)
  mesh.rotation.z=0
 }
 rollTime=0
 restPair()
 rollButton.hidden=true
 reachCache.spot=null
}
function setupRolls(){
 breakfast.getObjectByName('Sauce').add(...sauceWaves)
 limeSlice=limeBoard.getObjectByName('LimeSlice')
 limeHome.copy(limeSlice.position)
 limeSpent=false
 limeDrop.position.copy(limeHome)
 limeBoard.add(limeDrop)
 rollIndex=0
 rolls=Array.from({length:4},(_,i)=>{
  const mesh=breakfast.getObjectByName('Roll'+i)
  mesh.visible=true
  const home=mesh.position.clone()
  return {mesh,home,length:breakfast.getObjectByName('Tip'+i).position.x-home.x}
 })
 restPair()
}
function rollBusy(){
 return !!(wipeTime||limeTime||rollTime||seat?.bite||coffeeStation?.action||water?.parent===c)
}
rollButton.onclick=()=>{
 if(viewTarget||!seat?.dining||!seat.arrived||seat.leaving||rollBusy()||rollIndex>=rolls.length)return
 rollTime=.001
}
function updateRolls(dt){
 if(!breakfast)return
 const seated=seat?.dining&&seat.arrived&&!seat.leaving&&!viewTarget
 updateLime(dt,seated)
 setHidden(rollButton,!seated)
 if(!seated)return
 if(rollTime){
  rollTime+=dt
  const t=rollTime-.54
  sauceWave(0,t-dipIn,true)
  sauceWave(1,t-dipOut,true)
  const {mesh,home,length}=rolls[rollIndex]
  const smooth=T.MathUtils.smoothstep
  const transfer=smooth(t,.55,1.34),dip=smooth(t,1.34,1.71)-smooth(t,1.92,2.25)
  const eat=smooth(t,2.23,3.16)
  // Pivot the roll around its centre, keeping its near end over the sauce.
  const angle=-1.12*transfer*(1-eat)
  dipPoint.copy(breakfast.getObjectByName('Sauce').position)
  dipPoint.x-=length*Math.cos(angle)
  dipPoint.y+=.042*(1-dip)-length*Math.sin(angle)-.004
  mesh.position.copy(home)
  mesh.position.y+=.088*smooth(t,.32,.73)
  mesh.position.lerp(dipPoint,transfer)
  mouthPoint.set(0,-.054,-.136).applyQuaternion(c.quaternion).add(c.position)
  breakfast.worldToLocal(mouthPoint)
  mesh.position.lerp(mouthPoint,eat)
  mesh.position.y+=.078*Math.sin(Math.PI*eat)
  mesh.rotation.z=angle
  movePair(mesh,t)
  mesh.visible=t<3.16
  reachCache.spot=null
  if(beam.visible)beam.shadow.needsUpdate=true
  if(t>=3.76){
   mesh.position.copy(home)
   mesh.rotation.z=0
   restPair()
   rollIndex++
   rollTime=0
  }
 }
 const top=rollTime?'73%':'17%'
 if(rollButton.style.top!==top)rollButton.style.top=top
 setDisabled(rollButton,rollBusy()||rollIndex===4)
 setLabel(rollButton,rollTime?(rollTime<1.88?'Đang gắp…':rollTime<2.77?'Đang chấm…':'Đang ăn…'):
  rollIndex===4?'Đã ăn hết bánh':water.parent===c?'Cất chai nước trước':'0 · Gắp bánh · '+(4-rollIndex)+'/4')
}

let tissueBox=null,tissueBin=null,binLid=null,disposing=false
const binOpening=new T.Vector3()
const binReady=()=>parseKitchenProp('bin').then(g=>g.scene)
const wipeButton=document.createElement('button')
wipeButton.hidden=true
wipeButton.style.cssText='position:fixed;left:12px;top:calc(17% + 46px);z-index:4;max-width:41vw;background:#ffda98;color:#163e45'
document.body.append(wipeButton)
let wipeTime=0,nextSheet,usedSheet
const sheetStart=new T.Vector3(),sheetEnd=new T.Vector3(),wipeTarget=new T.Vector3()
const foldRotation=new T.Quaternion().setFromEuler(new T.Euler(-Math.PI/2,.16,0))
function resetWipe(){
 disposing=false
 if(binLid)binLid.rotation.x=0
 wipeTime=0
 wipeButton.hidden=true
 if(!usedSheet)return
 usedSheet.removeFromParent()
 nextSheet.scale.y=1
 nextSheet.visible=true
 reachCache.spot=null
}
function setupTissues(){
 nextSheet=tissueBox.getObjectByName('Tissue')
 usedSheet??=nextSheet.clone()
 usedSheet.castShadow=false
 nextSheet.getWorldPosition(sheetStart)
 sheetEnd.copy(tissueBox.position)
 sheetEnd.add(new T.Vector3(.02,0,-.12))
 // Rest the lowest pleat on the table after folding.
 const vertices=usedSheet.geometry.attributes.position
 let bottom=Infinity
 for(let i=0;i<vertices.count;i++){
  wipeTarget.fromBufferAttribute(vertices,i)
  wipeTarget.set(wipeTarget.x*.46,wipeTarget.y*.54,wipeTarget.z*.38).applyQuaternion(foldRotation)
  bottom=Math.min(bottom,wipeTarget.y)
 }
 sheetEnd.y-=bottom
 resetWipe()
}
wipeButton.onclick=()=>{
 if(viewTarget||!tissueBox||!seat?.dining||!seat.arrived||seat.leaving||rollBusy())return
 wipeTime=.001
 disposing=usedSheet.parent===s
 if(disposing)return
 nextSheet.visible=false
 usedSheet.position.copy(sheetStart)
 usedSheet.quaternion.identity()
 usedSheet.scale.setScalar(1)
 s.add(usedSheet)
}
function disposeTissue(t){
 const smooth=T.MathUtils.smoothstep
 const lift=smooth(t,0,.52),travel=smooth(t,.38,1.1)
 // Clear the dispenser before moving across it and release over the opening.
 binLid.rotation.x=1.83*(smooth(t,.12,.78)-smooth(t,1.49,2.12))
 usedSheet.position.copy(sheetEnd).lerp(binOpening,travel)
 usedSheet.position.y+=.237*lift-.135*travel
 const falling=T.MathUtils.clamp((t-1.12)/.28,0,1)
 usedSheet.position.y-=.196*falling*falling
 usedSheet.scale.set(.46-.12*lift,.54-.13*lift,.38+.15*lift)
 usedSheet.quaternion.copy(foldRotation)
 usedSheet.rotateZ(lift*.49)
 if(beam.visible)beam.shadow.needsUpdate=true
 reachCache.spot=null
 if(t>=2.12)resetWipe()
}
function updateWipe(dt){
 if(!tissueBox)return
 const seated=seat?.dining&&seat.arrived&&!seat.leaving&&!viewTarget
 setHidden(wipeButton,!seated)
 if(!seated)return
 if(disposing){
  wipeTime+=dt
  disposeTissue(wipeTime)
 }else if(wipeTime){
  wipeTime+=dt
  const t=wipeTime
  const smooth=T.MathUtils.smoothstep
  const pull=smooth(t,0,.51),approach=smooth(t,.47,1.29)
  const lower=smooth(t,2.42,3.38),fold=smooth(t,2.5,3.25)
  nextSheet.visible=t>.12
  nextSheet.scale.y=smooth(t,.12,.61)
  const fovScale=Math.tan(c.fov*Math.PI/360)
  const distance=Math.max(.108,.069/c.aspect)/fovScale
  wipeTarget.set(.02*Math.sin(4*Math.PI*smooth(t,1.29,2.42)),-.087,-distance)
  wipeTarget.applyQuaternion(c.quaternion).add(c.position)
  usedSheet.position.copy(sheetStart)
  usedSheet.position.y+=.15*pull
  usedSheet.position.lerp(wipeTarget,approach).lerp(sheetEnd,lower)
  usedSheet.position.y+=.095*Math.sin(Math.PI*approach)+.12*Math.sin(Math.PI*lower)
  usedSheet.quaternion.identity().slerp(c.quaternion,approach).slerp(foldRotation,fold)
  const shrink=1-.26*approach-.28*fold
  usedSheet.scale.set(shrink,1-.23*approach-.23*fold,1-.62*fold)
  if(beam.visible)beam.shadow.needsUpdate=true
  if(t>=3.38){wipeTime=0;reachCache.spot=null}
 }
 setDisabled(wipeButton,rollBusy())
 setLabel(wipeButton,disposing?"Đang dọn…":wipeTime?(wipeTime<1.29?'Đang rút khăn…':wipeTime<2.42?'Đang lau…':'Đang gấp khăn…'):usedSheet.parent===s?'− · Dọn khăn':'− · Rút khăn')
}

const tissueReady=()=>parseKitchenProp('tissue').then(g=>g.scene)
let breakfast=null
const breakfastReady=()=>parseKitchenProp('breakfast').then(g=>g.scene)
const phinReady=()=>parseKitchenProp('phin').then(g=>prepareGlass(g.scene))
const brewButton=document.createElement('button')
brewButton.hidden=true
brewButton.style.cssText='position:fixed;left:12px;top:17%;z-index:4;max-width:41vw;background:#ffda98;color:#163e45'
document.body.append(brewButton)
const coffeeDrop=new T.Mesh(new T.SphereGeometry(.003,8,6),new T.MeshBasicMaterial({color:0x542210}))
coffeeDrop.scale.y=1.5
const coffeeButton=document.createElement('button')
coffeeButton.hidden=true
coffeeButton.style.cssText=brewButton.style.cssText
document.body.append(coffeeButton)
const stirrer=new T.Group()
const spoonMetal=new T.MeshStandardMaterial({color:0xbad2d6,metalness:.35,roughness:.25})
const stem=new T.Mesh(new T.CylinderGeometry(.0025,.0017,.108,8),spoonMetal)
stem.position.y=.059
const scoop=new T.Mesh(new T.SphereGeometry(1,12,8),spoonMetal)
scoop.scale.set(.009,.014,.002)
stirrer.add(stem,scoop)

// Share the teaspoon geometry but keep its pose independent of the coffee.
const seasonSpoon=new T.Group(),seasonBowl=scoop.clone(),seasonStem=stem.clone()
seasonBowl.rotation.x=Math.PI/2
seasonStem.position.set(0,.053,-.032)
seasonStem.rotation.x=-.39
seasonSpoon.add(seasonBowl,seasonStem)
const seasonButton=document.createElement('button')
seasonButton.style.cssText='position:fixed;bottom:32%;right:10px;z-index:4;background:#ffda98;color:#163e45'
seasonButton.hidden=true
document.body.append(seasonButton)
const garnish=new T.Group(),seasonTarget=new T.Vector3(),seasonStart=new T.Vector3()
const chili=new T.MeshStandardMaterial({color:0xe53316}),garlic=new T.MeshStandardMaterial({color:0xffedac})
for(const sign of [-1,0,1]){
 const piece=new T.Mesh(scoop.geometry,sign?chili:garlic)
 piece.scale.set(.004,.002,.003)
 piece.position.set(sign*.003,0,sign*.007)
 piece.rotation.y=sign*.65
 garnish.add(piece)
}
const spoonSeat=new T.Vector3(),restAngle=-1.11
function parkSeasonSpoon(){
 spoonRest.add(seasonSpoon)
 seasonSpoon.position.subVectors(spoonSeat,spoonRest.position)
 seasonSpoon.rotation.set(restAngle,0,0)
}
let seasonTime=0,seasoned=false
function restGarnish(){
 if(seasoned){
  breakfast.getObjectByName('Sauce').add(garnish)
  garnish.position.set(.012,.0018,-.005)
 }else{
  pickleJar.add(garnish)
  garnish.position.set(0,.081,0)
 }
}
function stopSeasoning(){
 seasonButton.hidden=true
 if(!seasonTime)return
 seasonTime=0
 parkSeasonSpoon()
 restGarnish()
 sauceWaves[0].visible=false
 reachCache.spot=null
}
seasonButton.onclick=()=>{
 if(!pickleReady()||!pickleOpen||pickleTravel!==1||seasonTime||seasoned)return
 seasonStart.copy(pickleJar.position)
 seasonTime=.001
 s.attach(seasonSpoon)
 s.add(garnish)
}
function seasonFollow(t){
 return T.MathUtils.smoothstep(t,1.15,2.33)-T.MathUtils.smoothstep(t,3.6,4.42)
}
function updateSeasoning(dt,ready){
 if(!ready){stopSeasoning();return}
 setHidden(seasonButton,!pickleOpen||pickleTravel!==1)
 setDisabled(seasonButton,!!seasonTime||seasoned)
 setLabel(seasonButton,seasoned?'Đã thêm tỏi ớt':seasonTime?'Đang múc…':'4 · Múc tỏi ớt')
 if(!seasonTime)return
 const t=(seasonTime+=dt)-.68,smooth=T.MathUtils.smoothstep
 const cross=smooth(t,1.15,2.33)
 const pos=seasonSpoon.position.lerpVectors(seasonStart,seasonTarget,cross)
 pos.y+=.255-.18*(smooth(t,0,.59)-smooth(t,.68,1.15))
 pos.y-=.218*(smooth(t,2.33,2.84)-smooth(t,3.13,3.62))
 pos.y+=.04*Math.sin(Math.PI*cross)
 seasonSpoon.rotation.z=-1.28*(smooth(t,2.73,2.99)-smooth(t,3.12,3.45))
 // Lift clear of the rim before crossing. Lower vertically into the ceramic rest.
 const outgoing=t<0
 const phase=outgoing?t+.68:4.97-t
 if(phase<.68||t>3.62){
  const height=pos.y
  pos.lerp(spoonSeat,1-smooth(phase,.33,outgoing ? .68:1.35))
  pos.y=T.MathUtils.lerp(spoonSeat.y,height,smooth(phase,0,outgoing ? .56:.77))
 }
 seasonSpoon.rotation.x=restAngle*(1-smooth(phase,.08,.45))
 if(beam.visible)beam.shadow.needsUpdate=true
 if(t<.68){
  garnish.position.copy(seasonStart)
  garnish.position.y+=.081
 }else if(!seasoned){
  const fall=smooth(t,2.88,3.13)
  garnish.position.copy(pos)
  garnish.position.y+=.006
  garnish.position.lerp(seasonTarget,fall)
  garnish.position.x+=.012*fall
  garnish.position.y+=.0018*fall
  garnish.position.z-=.005*fall
  if(t>=3.13){seasoned=true;restGarnish()}
 }
 sauceWave(0,t-3.13)
 reachCache.spot=null
 if(t>=4.97)stopSeasoning()
}
const latte=new T.Color(0xb96832),coffeeTarget=new T.Vector3()
const coffeeAngle=new T.Euler(),coffeeRotation=new T.Quaternion()
function prepareGlass(root){
 const glass=new T.Group()
 root.add(glass)
 const milk=root.getObjectByName('Milk'),liquid=root.getObjectByName('Coffee')
 glass.add(root.getObjectByName('Thân'),milk,liquid)
 // Preserve the original vertex colours for the next house.
 for(const layer of [milk,liquid])layer.userData.original=layer.geometry.attributes.color.clone()
 const wall=new T.Mesh(new T.CylinderGeometry(.032,.032,.067,28,1,true),
  new T.MeshStandardMaterial({color:0xc7f5fc,roughness:.15,transparent:true,opacity:.12,depthWrite:false}))
 wall.position.y=.0395
 glass.add(wall)
 root.userData.glass=glass
 return root
}
function mixColour(layer,f){
 const a=layer.geometry.attributes.color,b=layer.userData.original
 for(let i=0;i<a.count;i++)a.setXYZ(i,
  T.MathUtils.lerp(b.getX(i),latte.r,f),T.MathUtils.lerp(b.getY(i),latte.g,f),T.MathUtils.lerp(b.getZ(i),latte.b,f))
 a.needsUpdate=true
}
function startCoffee(action){
 const q=coffeeStation
 if(viewTarget||wipeTime||limeTime||rollTime||!q||q.time!==10||q.action||q.done||!seat?.dining||!seat.arrived||seat.leaving||seat.bite||
    water.parent===c||action!==(q.mixed?'drink':'stir'))return
 q.action=action
 q.elapsed=0
}
coffeeButton.onclick=()=>startCoffee(coffeeStation?.mixed?'drink':'stir')
function updateCoffee(q,dt){
 const smooth=T.MathUtils.smoothstep
 if(q.action){
  const t=q.elapsed+=dt
  if(q.action==='stir'){
   const turn=smooth(t,.45,2.45),angle=turn*Math.PI*8
   stirrer.visible=true
   stirrer.position.set(.012*Math.cos(angle),.022+.087*(1-smooth(t,0,.45)+smooth(t,2.45,2.95)),.012*Math.sin(angle))
   stirrer.rotation.set(.14*Math.sin(angle),-angle,-.14*Math.cos(angle),'ZXY')
   mixColour(q.liquid,turn)
   mixColour(q.milk,turn)
   if(t>=2.95){
    stirrer.visible=false
    q.milk.visible=false
    q.liquid.position.y=.006
    q.liquid.scale.y=.051/.038
    q.mixed=true
    q.action=null
   }
  }else{
   const phase=Math.min(t,2.8-t),lift=smooth(phase,0,1)
   const tilt=smooth(phase,.9,1.35),amount=1-smooth(t,1.04,1.84)
   coffeeTarget.set(.02*(1-tilt),-.085+.03*tilt,-Math.max(.23-.08*tilt,.107/c.aspect))
   coffeeTarget.applyQuaternion(c.quaternion).add(c.position)
   q.root.worldToLocal(coffeeTarget)
   q.glass.position.copy(coffeeTarget).multiplyScalar(lift)
   q.glass.position.y+=.08*Math.sin(Math.PI*lift)
   coffeeRotation.setFromEuler(coffeeAngle.set(tilt*(.45+.78*(1-amount)),yaw,0,'YXZ'))
   q.glass.quaternion.identity().slerp(coffeeRotation,lift)
   q.liquid.scale.y=.051/.038*amount
   q.liquid.visible=amount>0
   if(t>=2.8){q.done=true;q.action=null}
  }
  reachCache.spot=null
 }
 setDisabled(coffeeButton,!!wipeTime||!!limeTime||!!rollTime||!!q.action||q.done||!!seat?.bite||water.parent===c)
 setLabel(coffeeButton,q.done?'Đã uống hết':q.action==='stir'?'Đang khuấy…':q.action==='drink'?'Đang uống…':
  q.mixed?'9 · Uống cà phê':'8 · Khuấy sữa')
}

let coffeeStation=null
function placePhin(root){
 root.position.set(.642,a.levels[0]+.751,2.58-a.d/2)
 const liquid=root.getObjectByName('Coffee'),filter=root.getObjectByName('Filter'),lid=root.getObjectByName('Nap')
 filter.position.set(0,.075,0)
 lid.position.set(0,.14,0)
 liquid.visible=coffeeDrop.visible=false
 root.add(coffeeDrop)
 s.add(root)
 const glass=root.userData.glass,milk=root.getObjectByName('Milk')
 glass.position.set(0,0,0)
 glass.quaternion.identity()
 root.add(stirrer)
 stirrer.visible=false
 milk.visible=true
 liquid.position.y=.019
 liquid.scale.y=1
 mixColour(milk,0)
 mixColour(liquid,0)
 coffeeStation={root,glass,milk,liquid,filter,lid,time:0,mixed:false,done:false}
}
brewButton.onclick=()=>{
 if(!wipeTime&&!limeTime&&!rollTime&&!brewButton.hidden&&coffeeStation&&!coffeeStation.time&&!seat?.bite)coffeeStation.time=.001
}
function updatePhin(dt){
 if(!coffeeStation)return
 const q=coffeeStation
 const seated=seat?.dining&&seat.arrived&&!seat.leaving&&!viewTarget
 setHidden(brewButton,!seated||q.time===10)
 setHidden(coffeeButton,!seated||q.time!==10)
 setDisabled(brewButton,!!wipeTime||!!limeTime||!!rollTime||!!q.time||!!seat?.bite)
 if(!q.time){setLabel(brewButton,'7 · Pha cà phê');return}
 if(q.time===10){updateCoffee(q,dt);return}
 const t=q.time=Math.min(10,q.time+dt)
 const fill=T.MathUtils.clamp((t-.4)/7.6,0,1)
 q.liquid.visible=fill>0
 q.liquid.scale.y=Math.max(.001,fill)
 coffeeDrop.visible=t<8
 if(coffeeDrop.visible){
  const phase=(t*2.5)%1
  coffeeDrop.position.set(0,.075-(.056-.038*fill)*phase*phase,0)
 }else{
  const smooth=T.MathUtils.smoothstep
  const move=smooth(t,8.4,9.6)
  const h=.075+.08*smooth(t,8,8.5)-.155*smooth(t,9.5,10)
  q.filter.position.set(-.094*move,h,.24*move)
  q.lid.position.copy(q.filter.position)
  q.lid.position.y+=.065
 }
 reachCache.spot=null
 setLabel(brewButton,t===10?'Cà phê đã pha':t>=8?'Đang nhấc phin…':'Đang pha · '+Math.floor(fill*100)+'%')
}

function byDiningChair(){
 if(!cooker||level||seat||flight||carrying||transfer)return false
 const dx=.75-x,dy=a.d/2-2.08-y,d=Math.hypot(dx,dy)
 return d<1.38&&dy<.22&&dy*Math.cos(yaw)-dx*Math.sin(yaw)>.6*d
}
const eatButton=document.createElement('button')
eatButton.hidden=true
eatButton.style.cssText=carryButtonStyle()
function carryButtonStyle(){return 'position:fixed;right:12px;top:44%;z-index:4;max-width:42vw;background:#ffda98;color:#163e45'}
document.body.append(eatButton)
const spoon=new T.Group(),silver=new T.MeshStandardMaterial({color:0xcbd3d6,metalness:.32,roughness:.31})
const spoonEnd=new T.Mesh(new T.SphereGeometry(1,14,8),silver)
spoonEnd.scale.set(.021,.005,.032)
const handle=new T.Mesh(new T.BoxGeometry(.012,.005,.125),silver)
handle.position.z=.081
const bite=new T.Mesh(new T.SphereGeometry(1,14,8),new T.MeshStandardMaterial({color:0xffefd5}))
bite.scale.set(.018,.011,.026);bite.position.y=.009
spoon.add(spoonEnd,handle,bite)
function showPortion(){
 const mound=bowl.userData.parts.mound
 const n=riceState.bites??3
 mound.visible=n>0
 mound.scale.set(.057,.024*n/3,.057)
 mound.position.y=.057-(3-n)*.005
 beam.shadow.needsUpdate=true
}
eatButton.onclick=()=>{
 if(wipeTime||limeTime||rollTime||coffeeStation?.action||eatButton.hidden||eatButton.disabled||!seat?.dining||seat.bite||!riceState.bites)return
 seat.bite=.001
 s.add(spoon)
}
function updateMeal(dt){
 const active=!viewTarget&&seat?.dining&&seat.arrived&&!seat.leaving&&riceState.atTable&&riceState.served
 setHidden(eatButton,!active)
 if(!active){if(spoon.parent)spoon.removeFromParent();return}
 if(seat.bite){
  const prev=seat.bite,t=Math.min(1,prev+dt/1.23)
  const lift=T.MathUtils.smoothstep(t,0,.46)*(1-T.MathUtils.smoothstep(t,.56,1))
  spoon.position.copy(tableSpot)
  spoon.position.y+=.084
  spoon.position.lerp(c.position,lift)
  spoon.position.y+=.054*Math.sin(lift*Math.PI)-.075*lift
  spoon.position.z+=.099*lift
  spoon.rotation.set(.12,-2.06,.03)
  bite.visible=t<.5
  if(prev<.5&&t>=.5){riceState.bites--;showPortion()}
  seat.bite=t===1?0:t
  if(!seat.bite)spoon.removeFromParent()
 }
 const n=riceState.bites
 setDisabled(eatButton,!!wipeTime||!!limeTime||!!rollTime||!!coffeeStation?.action||!!seat.bite||!n||water.parent===c)
 const label=water.parent===c?'Cất chai nước trước':seat.bite?'Đang ăn…':n?'Y · Ăn cơm · '+n+'/3':'Đã ăn hết'
 if(eatButton.textContent!==label)eatButton.textContent=label
}
function interact(){
 if(standingLute)return
 if(basketTravel||basketUp||sipTime||holdingKettle)return
 if(byDiningChair()){
  const angle=Math.PI-yaw
  seat={x,y,yaw,pitch,t:0,dining:true,turn:Math.atan2(Math.sin(angle),Math.cos(angle)),targetX:c.aspect<.65 ? .714 : .75,target:a.d/2-(c.aspect<.65 ? 2.01 : 2.08),targetPitch:-.68}
  keys.clear()
  return
 }
 if(wipeTime||limeTime||rollTime||seat?.bite||coffeeStation?.action)return
 if(seat){
  if(seat.t===1&&!seat.leaving){
   seat.leaving=true
   seat.turn=Math.atan2(Math.sin(yaw-seat.yaw),Math.cos(yaw-seat.yaw))
   seat.pitchFrom=pitch
  }
  return
 }
 if(canRest()){
  const angle=Math.PI-yaw
  seat={x,y,yaw,pitch,t:0,lying:true,turn:Math.atan2(Math.sin(angle),Math.cos(angle)),
   targetX:bed.u+(x<bed.u?-.3875:.3875),target:bed.v+.66,targetPitch:.21}
  keys.clear()
  return
 }
 if(canSit()&&!facingSwitch()){
  const target=sofa.v+(y<sofa.v?-.443:.443)
  const facingTV=!level&&screen?.parent
  const angle=(facingTV?Math.atan2(sofa.u-screen.position.x,-screen.position.z-target):Math.PI/2)-yaw
  seat={x,y,yaw,pitch,t:0,turn:Math.atan2(Math.sin(angle),Math.cos(angle)),targetX:sofa.u,targetPitch:facingTV ? .045 : -.15,target}
  keys.clear()
  return
 }
 if(facingSwitch())return $('lamp').click()
 const o=nearby()
 if(o && (y>o.v+.3||y<o.v-o.w/2-.26))o.open=!o.open
}
let fridge=[]
const fridgePanel=document.createElement('div')
fridgePanel.hidden=true
fridgePanel.style.cssText=drawerPanel.style.cssText
document.body.append(fridgePanel)
const fridgeButtons=['Z','C'].map((key,i)=>{
 const btn=document.createElement('button')
 btn.onclick=()=>{
  if(fridgePanel.hidden||!fridge[i]||inSwing(x,y))return
  fridge[i].open=!fridge[i].open
 }
 fridgePanel.append(btn)
 return btn
})
const waterReady=()=>parseKitchenProp('water').then(g=>g.scene)
const takeWater=document.createElement('button'),sipWater=document.createElement('button')
fridgePanel.append(takeWater)
$('lamp').after(sipWater)
const portions=new Map()
let water=null,drinking=0,waterAspect=0
const cookerReady=()=>parseKitchenProp('cooker').then(({scene:pot})=>{
 const rim=new T.Mesh(new T.CylinderGeometry(.139,.139,.002,32),new T.MeshStandardMaterial({color:0x36474c}))
 rim.position.y=.213
 const rice=new T.Mesh(new T.SphereGeometry(.124,24,10),new T.MeshStandardMaterial({color:0xffefd0}))
 rice.position.y=.214
 const grains=new T.InstancedMesh(new T.SphereGeometry(1,6,4),rice.material,100)
 const grain=new T.Object3D()
 for(let i=0;i<100;i++){
  const t=i*2.39996,r=.116*Math.sqrt(i/100)
  grain.position.set(Math.cos(t)*r,.214+.017*Math.sqrt(1-(r/.124)**2),Math.sin(t)*r)
  grain.scale.set(.006,.003,.003)
  grain.rotation.y=t*3
  grain.updateMatrix()
  grains.setMatrixAt(i,grain.matrix)
 }
 const led=new T.Mesh(new T.SphereGeometry(.009,10,6),new T.MeshBasicMaterial())
 led.position.set(0,.124,.169)
 const plate=new T.Mesh(new T.CylinderGeometry(.128,.128,.009,32),new T.MeshStandardMaterial({color:0xb0c7ca,metalness:.25,roughness:.55}))
 plate.position.set(0,-.022,.15)
 const vents=new T.InstancedMesh(new T.CylinderGeometry(.004,.004,.002,8),rim.material,12)
 for(let i=0;i<12;i++){
  const angle=i*Math.PI/6
  vents.setMatrixAt(i,new T.Matrix4().makeTranslation(.088*Math.cos(angle),-.005,.088*Math.sin(angle)))
 }
 plate.add(vents)
 pot.getObjectByName('Nap').add(plate)
 pot.add(rim,rice,grains,led)
 pot.userData.parts={lid:pot.getObjectByName('Nap'),rice,grains,led}
 enableBeamShadow(pot)
 return pot
})
const riceRooms=new Map(),ricePanel=document.createElement('div')
const riceLid=document.createElement('button'),ricePower=document.createElement('button')
ricePanel.style.cssText=drawerPanel.style.cssText
ricePanel.hidden=true
const serveRice=document.createElement('button')
ricePanel.append(riceLid,ricePower,serveRice)
let bowl,scooping=0,carrying=false,transfer=0
const carryButton=document.createElement('button')
carryButton.hidden=true
carryButton.style.cssText='position:fixed;right:12px;top:48%;z-index:4;max-width:42vw;background:#ffda98;color:#163e45'
document.body.append(carryButton)
const counterSpot=new T.Vector3(),tableSpot=new T.Vector3(),handSpot=new T.Vector3(),fromSpot=new T.Vector3()
const sinkSpot=new T.Vector3()
const rinseWater=new T.Mesh(new T.CylinderGeometry(.005,.008,.17,9),
 new T.MeshBasicMaterial({color:0x84ddf9,transparent:true,opacity:.75,depthWrite:false}))
const drops=new T.InstancedMesh(new T.SphereGeometry(.003,5,4),rinseWater.material,12)
const splashMatrix=new T.Matrix4()
rinseWater.add(drops)
let rinsing=0
function nearSink(){
 if(!carrying||transfer||level||flight||seat||riceState.bites!==0)return false
 const dx=sinkSpot.x-x,dy=-sinkSpot.z-y,d=Math.hypot(dx,dy)
 return dy>.3&&d<1.35&&dy*Math.cos(yaw)-dx*Math.sin(yaw)>.89*d
}
function stopRinse(){
 rinsing=0
 rinseWater.removeFromParent()
 if(bowl)bowl.rotation.set(0,0,0)
}
function rinseBowl(dt){
 if(!nearSink()||!clearReach(sinkSpot)){stopRinse();return}
 rinsing=Math.min(1,rinsing+dt/2.3)
 const t=rinsing,arc=T.MathUtils.smoothstep(t,0,.2)*(1-T.MathUtils.smoothstep(t,.8,1))
 bowl.position.lerpVectors(handSpot,sinkSpot,arc)
 bowl.position.y+=.065*Math.sin(arc*Math.PI)
 const phase=T.MathUtils.smoothstep(t,.2,.8)
 const tip=Math.sin(Math.PI*T.MathUtils.smoothstep(t,.68,.81))
 bowl.position.y+=.05*tip
 bowl.rotation.z=.38*Math.sin(phase*4*Math.PI)+1.12*tip
 bowl.rotation.x=.2*Math.sin(phase*Math.PI*2)
 const flow=t>.2&&t<.72
 rinseWater.visible=flow
 if(flow){
  for(let i=0;i<drops.count;i++){
   const f=(t*9+i*.373)%1,a=i*2.4
   splashMatrix.makeTranslation(.052*f*Math.sin(a),-.07+.12*f*(1-f),.052*f*Math.cos(a))
   drops.setMatrixAt(i,splashMatrix)
  }
  drops.instanceMatrix.needsUpdate=true
 }
 if(t===1){riceState.clean=true;stopRinse()}
}
const rackReady=()=>parseKitchenProp('rack').then(g=>g.scene)
let dishRack,fromAngle=0
const rackSpot=new T.Vector3()
function bowlHome(){
 return riceState.onRack?rackSpot:riceState.atTable?tableSpot:counterSpot
}
// One depth-tested marker for all four kitchen interactions.
const bowlSpots=[counterSpot,tableSpot,rackSpot,sinkSpot]
let selectedSpot=null
function makeSpotMarker(){
 const canvas=document.createElement('canvas')
 canvas.width=canvas.height=256
 const ctx=canvas.getContext('2d')
 ctx.translate(128,128)
 ctx.lineCap='round'
 for(const [width,color] of [[18,'#123834'],[10,'white']]){
  ctx.strokeStyle=color
  ctx.lineWidth=width
  for(let i=0;i<4;i++){
   ctx.rotate(Math.PI/2)
   ctx.beginPath()
   ctx.arc(0,0,96,.09,Math.PI/2-.09)
   ctx.stroke()
  }
 }
 const tex=new T.CanvasTexture(canvas)
 const marker=new T.Mesh(new T.PlaneGeometry(.244,.244),
  new T.MeshBasicMaterial({map:tex,transparent:true,depthWrite:false,toneMapped:false}))
 marker.rotation.x=-Math.PI/2
 marker.visible=false
 s.add(marker)
 return marker
}
const spotMarker=makeSpotMarker()
const sight=new T.Vector3(),towardSpot=new T.Vector3(),projectedSpot=new T.Vector3()
// Test only the selected spot, not every item or the carried bowl itself.
const reachRay=new T.Raycaster(),reachDirection=new T.Vector3(),reachHits=[]
const reachCache={origin:new T.Vector3(),spot:null,clear:false}
const basketButton=document.createElement('button')
basketButton.hidden=true
basketButton.style.cssText=carryButtonStyle()+';top:36%'
document.body.append(basketButton)
const basketHome=new T.Vector3(),basketGrip=new T.Vector3(),basketAim=new T.Vector3()
let basketTravel=0,basketUp=false
function parkBasket(){
 if(marketBasket)marketBasket.position.copy(basketHome)
 basketUp=false
 basketTravel=0
 basketButton.hidden=true
 reachCache.spot=null
}
function canLiftBasket(){
 if(!marketBasket?.parent||level||flight||seat||holdingKettle||carrying||transfer||
    scooping||sipTime||pourTime||fillTime||rollBusy())return false
 // Approach from the aisle on either side, never across the table or chair back.
 const dx=x-basketHome.x,dz=-y-basketHome.z
 if(Math.abs(dx)<.42||Math.abs(dz)>.42||dx*dx+dz*dz>1.04)return false
 c.updateMatrixWorld()
 basketAim.copy(basketGrip).project(c)
 return basketAim.z<1&&Math.abs(basketAim.x)<.85&&Math.abs(basketAim.y)<.9&&clearReach(basketGrip)
}
basketButton.onclick=()=>{
 if(basketButton.hidden||(!basketTravel&&!canLiftBasket()))return
 basketUp=!basketUp
}
function updateBasket(dt){
 if(!basketTravel&&!basketUp&&!canLiftBasket()){setHidden(basketButton,true);return}
 setHidden(basketButton,false)
 setLabel(basketButton,basketUp?'B · Đặt lại ghế':'B · Nhấc giỏ')
 if(basketTravel===Number(basketUp))return
 const t=basketTravel=T.MathUtils.clamp(basketTravel+dt*(basketUp?1.35:-1.65),0,1)
 const pos=marketBasket.position.copy(basketHome)
 pos.y+=.54*T.MathUtils.smoothstep(t,0,.83)
 pos.x+=Math.sign(x-basketHome.x)*.14*T.MathUtils.smoothstep(t,.64,1)
 reachCache.spot=null
 beam.shadow.needsUpdate=true
}
function clearReach(spot){
 if(reachCache.spot===spot&&reachCache.origin.equals(c.position))return reachCache.clear
 reachCache.origin.copy(c.position)
 reachCache.spot=spot
 reachDirection.copy(spot).sub(c.position)
 // Aim just above the worktop. The rack anchor is already at the inverted bowl's foot.
 reachDirection.y+=spot===rackSpot?0:.04
 reachRay.far=reachDirection.length()-.015
 reachRay.set(c.position,reachDirection.normalize())
 reachHits.length=0
 for(const root of [model,cooker,purifier,dishRack,kettle,teaCup,coffeeStation.root,breakfast,utensils.scene,tissueBox,tissueBin,rattanFlask,marketBasket,limeBoard,pickleJar,spoonRest]){
  if(root===marketBasket&&spot===basketGrip)continue
  root.updateMatrixWorld()
  root.traverseVisible(node=>{
   if(node.parent!==mist&&!reachHits.length&&node.isMesh)node.raycast(reachRay,reachHits)
  })
  if(reachHits.length)break
 }
 reachCache.clear=!reachHits.length
 reachHits.length=0
 return reachCache.clear
}
function bowlTarget(){
 if(basketTravel||basketUp||holdingKettle||sipTime||!cooker||!riceState.served||level||seat||flight||transfer)return
 if(rinsing&&nearSink())return clearReach(sinkSpot)?sinkSpot:null
 c.updateMatrixWorld()
 sight.set(0,0,-1).applyQuaternion(c.quaternion)
 let best,score=-1
 for(const spot of bowlSpots){
  if(spot===rackSpot&&!riceState.clean)continue
  if(spot===sinkSpot&&!nearSink())continue
  if(!carrying&&spot!==bowlHome())continue
  const dx=spot.x-x,dy=-spot.z-y,d=Math.hypot(dx,dy)
  if(d>1.53||d<.05||(dy*Math.cos(yaw)-dx*Math.sin(yaw))/d<.55)continue
  projectedSpot.copy(spot).project(c)
  if(Math.abs(projectedSpot.x)>.98||Math.abs(projectedSpot.y)>.98)continue
  towardSpot.subVectors(spot,c.position)
  const dot=towardSpot.normalize().dot(sight)
  if(dot<.69)continue
  const rank=dot+(spot===selectedSpot ? .009 : 0)
  if(rank>score){best=spot;score=rank}
 }
 return best&&clearReach(best)?best:null
}
function markSpot(spot){
 selectedSpot=spot
 spotMarker.visible=!!spot&&!carryButton.disabled
 if(!spotMarker.visible)return
 spotMarker.position.copy(spot)
 spotMarker.position.y+=spot===rackSpot?-.059:.007
 spotMarker.material.color.setHex(carrying?0xffd35c:0x5fffd8)
}
carryButton.onclick=()=>{
 if(holdingKettle||pourTime||sipTime)return
 const spot=bowlTarget()
 if(!spot||water.parent===c||fillTime)return
 if(spot===sinkSpot){
  if(rinsing||riceState.clean)return
  rinsing=.001
  rinseWater.position.copy(sinkSpot)
  rinseWater.position.y+=.113
  rinseWater.visible=false
  s.add(rinseWater)
  return
 }
 if(rinsing)return
 fromSpot.copy(bowl.position)
 fromAngle=bowl.rotation.z
 if(carrying){
  riceState.atTable=spot===tableSpot
  riceState.onRack=spot===rackSpot
 }
 carrying=!carrying
 transfer=.001
 carryButton.hidden=true
 bowl.traverse(o=>{if(o.isMesh)o.castShadow=false})
 beam.shadow.needsUpdate=true
}
function updateBowl(dt){
 if(!cooker)return
 const spot=bowlTarget()
 setHidden(carryButton,!spot)
 if(spot){
  const busy=water.parent===c||!!fillTime
  setDisabled(carryButton,busy||!!rinsing||(spot===sinkSpot&&!!riceState.clean))
  const label=busy?'Cất chai nước trước':spot===sinkSpot?(rinsing?'Đang rửa…':riceState.clean?'Chén đã sạch':'M · Rửa chén'):!carrying?(spot===rackSpot?'M · Lấy chén':'M · Bưng chén'):spot===rackSpot?'M · Úp chén':spot===tableSpot?'M · Đặt lên bàn':'M · Đặt lại bếp'
  if(carryButton.textContent!==label)carryButton.textContent=label
 }
 markSpot(spot)
 if(!carrying&&!transfer)return
 handSpot.set(Math.min(.12,c.aspect*.12),-.16,-.36).applyQuaternion(c.quaternion).add(c.position)
 if(rinsing){rinseBowl(dt);if(rinsing)return}
 const target=carrying?handSpot:bowlHome()
 if(!transfer){bowl.position.copy(target);return}
 transfer=Math.min(1,transfer+dt*2.5)
 bowl.position.lerpVectors(fromSpot,target,T.MathUtils.smoothstep(transfer,0,1))
 bowl.position.y+=.12*Math.sin(Math.PI*transfer)
 bowl.rotation.z=T.MathUtils.lerp(fromAngle,target===rackSpot?Math.PI:0,T.MathUtils.smoothstep(transfer,.15,.85))
 if(transfer===1){
  transfer=0
  if(!carrying){enableBeamShadow(bowl);beam.shadow.needsUpdate=true}
 }
}
const bowlReady=()=>parseKitchenProp('bowl').then(({scene})=>{
 const paddle=scene.getObjectByName('Paddle')
 const mound=new T.Mesh(new T.SphereGeometry(1,20,10),new T.MeshStandardMaterial({color:0xffefd5}))
 mound.position.y=.057
 mound.scale.set(.057,.024,.057)
 const scoop=mound.clone()
 scoop.scale.set(.037,.017,.028)
 scoop.position.y=.015
 paddle.add(scoop)
 scene.add(mound)
 scene.userData.parts={paddle,mound,scoop}
 enableBeamShadow(scene)
 return scene
})
serveRice.onclick=()=>{
 if(holdingKettle||pourTime||sipTime)return
 if(ricePanel.hidden||scooping||!riceState.done||!riceState.open||riceState.t!==1)return
 scooping=.001
}
function posePaddle(t){
 const {paddle,mound,scoop}=bowl.userData.parts
 // Move from the counter to the pot, tip over the bowl and return.
 const segment=Math.min(2,Math.floor(t*3)),u=t*3-segment
 const k=T.MathUtils.smoothstep(u,0,1)
 const positions=[[-.125,.006,0],[.52,.233,-.223],[0,.112,0],[-.125,.006,0]]
 const from=positions[segment],to=positions[segment+1]
 paddle.position.lerpVectors(new T.Vector3(...from),new T.Vector3(...to),k)
 paddle.position.y+=Math.sin(u*Math.PI)*(segment===2?.07:.165)
 paddle.rotation.z=-.46*Math.sin(Math.PI*t)
 paddle.rotation.x=2.12*T.MathUtils.smoothstep(t,.59,.68)*(1-T.MathUtils.smoothstep(t,.68,.81))
 scoop.visible=t>=1/3&&t<.66
 mound.visible=riceState.served||t>=.66
 beam.shadow.needsUpdate=true
}
document.body.append(ricePanel)
const hob=new T.Group(),burners=[]
const gasPanel=document.createElement('div')
gasPanel.id='gasPanel'
gasPanel.style.cssText='position:fixed;right:12px;max-width:42vw;z-index:4;text-align:right'
gasPanel.hidden=true
document.body.append(gasPanel)
const brass=new T.MeshStandardMaterial({color:0xc28b49,metalness:.58,roughness:.36})
const cap=new T.MeshStandardMaterial({color:0x262c32,roughness:.56})
const jet=new T.ConeGeometry(.006,.032,6).translate(0,.016,0)
const blue=new T.MeshBasicMaterial({color:0x36caff})
const crown=new T.CylinderGeometry(.061,.063,.009,32)
const cover=new T.CylinderGeometry(.049,.05,.013,32)
const support=new T.BoxGeometry(.014,.043,.055)
for(const [i,side] of ['Trái','Phải'].entries()){
 const base=new T.Group()
 base.position.x=i*.32-.16
 const rim=new T.Mesh(crown,brass),top=new T.Mesh(cover,cap)
 rim.position.y=.0045;top.position.y=.013
 const fire=new T.InstancedMesh(jet,blue,28)
 fire.position.y=.009
 const pose=new T.Object3D()
 for(let j=0;j<fire.count;j++){
  const angle=j*Math.PI*2/fire.count
  pose.position.set(.056*Math.sin(angle),0,.056*Math.cos(angle))
  pose.rotation.set(.33,angle,0,'YXZ')
  pose.scale.y=.88+.12*Math.cos(11*angle)
  pose.updateMatrix()
  fire.setMatrixAt(j,pose.matrix)
 }
 const grate=new T.InstancedMesh(support,cap,4)
 for(let j=0;j<4;j++){
  const angle=(j+.5)*Math.PI/2
  pose.position.set(.091*Math.sin(angle),.0215,.091*Math.cos(angle))
  pose.rotation.set(0,angle,0)
  pose.scale.setScalar(1)
  pose.updateMatrix()
  grate.setMatrixAt(j,pose.matrix)
 }
 base.add(rim,top,fire,grate);hob.add(base)
 const button=document.createElement('button')
 button.style.cssText='padding:6px 9px;margin:2px;font-size:13px'
 gasPanel.append(button)
 const burner={fire,button,mode:0,set(mode){
  this.mode=mode
  fire.visible=!!mode
  button.textContent=(i+1)+' · '+side+' · '+['Tắt','Nhỏ','Lớn'][mode]
  button.style.background=mode?'#86eaff':'#ffda98'
  button.style.color='#163e45'
 }}
 burner.set(0)
 button.onclick=()=>{if(!holdingKettle&&!gasPanel.hidden&&!pourTime&&!sipTime&&!((boiled||!cupsLeft)&&i===kettleSide))burner.set((burner.mode+1)%3)}
 burners.push(burner)
}
const kettleReady=()=>parseKitchenProp('kettle').then(g=>g.scene)
let kettle,kettleSide=0,heat=0,boiled=0
const kettleButton=document.createElement('button')
kettleButton.style.cssText='font-size:13px;padding:6px;margin:2px;background:#fff0cc;color:#163e45'
gasPanel.append(kettleButton)
const mist=new T.Group()
const puff=new T.SphereGeometry(1,8,6)
for(let i=0;i<6;i++)mist.add(new T.Mesh(puff,new T.MeshBasicMaterial({color:0xffffff,transparent:true,depthWrite:false})))
mist.position.set(-.166,.158,0)
const cupReady=()=>parseKitchenProp('cup').then(g=>g.scene)
let teaCup,pourTime=0,teaLevel=0,teaReady=false
const pourButton=document.createElement('button')
pourButton.style.cssText=kettleButton.style.cssText
gasPanel.append(pourButton)
const teaSurface=new T.Mesh(new T.CircleGeometry(1,32),new T.MeshStandardMaterial({color:0xb66616,roughness:.22}))
teaSurface.rotation.x=-Math.PI/2
const pourJet=new T.Mesh(new T.CylinderGeometry(.003,.004,1,8),new T.MeshBasicMaterial({color:0xb8ebfc,transparent:true,opacity:.8}))
const tip=new T.Vector3()
let cupBody,sipTime=0
const sipTarget=new T.Vector3(),sipRotation=new T.Quaternion(),sipAngles=new T.Euler()
const sipTea=document.createElement('button')
sipTea.style.cssText=kettleButton.style.cssText
sipTea.hidden=true
gasPanel.append(sipTea)
function returnCup(){
 if(!cupBody)return
 cupBody.position.set(0,0,0)
 cupBody.quaternion.identity()
 teaSurface.rotation.x=-Math.PI/2
 sipTime=0
 reachCache.spot=null
}
sipTea.onclick=()=>{
 if(holdingKettle||gasPanel.hidden||pourTime||sipTime||teaLevel!==1||burners.some(b=>b.mode)||
    carrying||transfer||scooping||water?.parent===c)return
 if(Math.hypot(teaCup.position.x+hob.position.x-x,teaCup.position.z+hob.position.z+y)>1.05)return
 sipTime=.001
}
function updateSip(dt){
 if(!sipTime)return
 sipTime+=dt
 const smooth=T.MathUtils.smoothstep
 const t=Math.min(sipTime,2.8-sipTime)
 const reach=smooth(t,.12,.97),lift=smooth(t,0,.32)
 const drink=smooth(sipTime,1.06,1.83)
 const tilt=smooth(t,.94,1.34)
 const distance=Math.max(.235-.08*tilt,.147/c.aspect)
 sipTarget.set(.008*(1-tilt),-.083+.019*tilt,-distance)
 sipTarget.applyQuaternion(c.quaternion).add(c.position)
 teaCup.worldToLocal(sipTarget)
 cupBody.position.copy(sipTarget).multiplyScalar(reach)
 cupBody.position.y+=.105*lift*(1-reach)
 const angle=tilt*(.22+.78*drink)
 sipRotation.setFromEuler(sipAngles.set(angle,yaw,0,'YXZ'))
 cupBody.quaternion.identity().slerp(sipRotation,reach)
 teaLevel=1-drink
 teaSurface.visible=teaLevel>0
 teaSurface.position.y=.016+.04*teaLevel
 teaSurface.scale.setScalar(.025+.0105*Math.sqrt(teaLevel))
 teaSurface.rotation.x=-Math.PI/2-angle
 reachCache.spot=null
 if(sipTime>=2.8)returnCup()
}

function resetTea(cup){
 teaCup=cup
 hob.add(cup,pourJet)
 cup.position.set(.22,-.029,.247)
 cupBody=cup.getObjectByName('Cup')
 cupBody.add(teaSurface)
 returnCup()
 pourTime=teaLevel=0
 pourJet.visible=teaSurface.visible=teaReady=false
}
pourButton.onclick=()=>{
 if(holdingKettle||gasPanel.hidden||pourTime||sipTime||teaLevel||!cupsLeft||!teaReady||burners.some(b=>b.mode))return
 pourTime=.001
}
function updateTea(dt){
 if(pourTime){
  pourTime+=dt
  // Lift before crossing the grate. Reverse the same path after filling.
  const t=Math.min(pourTime,3.6-pourTime)
  const lift=T.MathUtils.smoothstep(t,0,.45)
  const travel=T.MathUtils.smoothstep(t,.32,.91)
  const tilt=T.MathUtils.smoothstep(t,.77,1.16)*1.04
  kettle.rotation.set(0,T.MathUtils.lerp(kettleSide?2.36:.78,Math.PI/2,travel),tilt,'YXZ')
  mist.quaternion.copy(kettle.quaternion).invert()
  tip.copy(mist.position).applyQuaternion(kettle.quaternion)
  kettle.position.set(T.MathUtils.lerp(kettleSide ? .16 : -.16,teaCup.position.x-tip.x,travel),
   .043+.181*lift,travel*(teaCup.position.z-tip.z))
  reachCache.spot=null
  pourJet.visible=t>=1.16
  if(pourJet.visible){
   teaLevel=Math.min(1,(pourTime-1.16)/1.24)
   teaSurface.visible=true
   teaSurface.position.y=.016+.04*teaLevel
   teaSurface.scale.setScalar(.025+.0105*Math.sqrt(teaLevel))
   const high=kettle.position.y+tip.y,low=teaCup.position.y+teaSurface.position.y
   pourJet.position.set(teaCup.position.x,(low+high)/2,teaCup.position.z)
   pourJet.scale.y=high-low
  }
  if(pourTime>=2.4){teaLevel=1;teaSurface.position.y=.056;teaSurface.scale.setScalar(.0355)}
  if(pourTime>=3.6){
   pourTime=0
   setKettle(kettleSide)
   if(--cupsLeft===0){teaReady=false;heat=boiled=0}
  }
 }
 const busy=!!(pourTime||sipTime)
 if(kettleButton.hidden!==busy){
  kettleButton.hidden=busy
  for(const b of burners)b.button.hidden=busy
 }
 const full=teaLevel===1&&!pourTime
 setHidden(sipTea,!sipTime&&!full)
 setDisabled(sipTea,!!sipTime||burners.some(b=>b.mode)||Math.hypot(teaCup.position.x+hob.position.x-x,teaCup.position.z+hob.position.z+y)>1.05)
 const title=sipTime?'Đang uống…':sipTea.disabled?'Tắt bếp và lại gần':'5 · Uống trà (Tách đã đầy)'
 if(sipTea.textContent!==title)sipTea.textContent=title
 setHidden(pourButton,!teaReady||!!sipTime||full)
 setDisabled(pourButton,!!(pourTime||teaLevel||burners.some(b=>b.mode)))
 const label=pourTime?'Đang rót…':'4 · Rót trà ('+cupsLeft+'/'+kettleCapacity+')'
 if(pourButton.textContent!==label)pourButton.textContent=label
}

function setKettle(side){
 mist.quaternion.identity()
 kettleSide=side
 kettle.position.set(side ? .16 : -.16,.043,0)
 kettle.rotation.set(0,side?2.36:.78,0,'YXZ')
 reachCache.spot=null
}
kettleButton.onclick=()=>{
 if(!cupsLeft){carryKettle();return}
 if(!holdingKettle&&!gasPanel.hidden&&!pourTime&&!sipTime&&!burners.some(b=>b.mode)&&!boiled)setKettle(1-kettleSide)
}
const kettleCapacity=4
let cupsLeft=kettleCapacity,holdingKettle=false,kettleFill=0
const kettleAction=document.createElement('button')
kettleAction.id='kettleAction'
kettleAction.hidden=true
kettleAction.style.cssText='position:fixed;right:12px;top:39%;max-width:45vw;z-index:5;background:#ffda98;color:#163e45'
document.body.append(kettleAction)
function poseHeldKettle(){
 c.add(kettle)
 kettle.rotation.set(0,.36,0)
 kettle.position.set(Math.min(.15,c.aspect*.18),-.268,-.49)
 reachCache.spot=null
}
function restoreKettle(){
 if(!holdingKettle)return
 if(kettleFill)stream.removeFromParent()
 kettleFill=0
 holdingKettle=false
 hob.add(kettle)
 setKettle(kettleSide)
 kettleAction.hidden=true
}
function atKettle(){
 const dx=hob.position.x+(kettleSide ? .16 : -.16)-x,dy=-hob.position.z-y
 const d=Math.hypot(dx,dy)
 return !level&&!flight&&!seat&&dy>.29&&d<1.18&&pitch<-.08&&dy*Math.cos(yaw)-dx*Math.sin(yaw)>.78*d
}
function carryKettle(){
 if(!hob.parent||!atKettle()||kettleFill||pourTime||sipTime||burners.some(b=>b.mode))return
 if(holdingKettle){restoreKettle();return}
 if(cupsLeft||gasPanel.hidden||fillTime||drinking||carrying||transfer||scooping||water.parent===c)return
 holdingKettle=true
 poseHeldKettle()
}
function fillKettle(){
 if(!holdingKettle||cupsLeft||kettleFill||!byFilter()||fillTime)return
 const spout=purifier.getObjectByName('Spout')
 // The open end of the kettle spout faces the dispenser, outside its tray.
 spout.add(kettle,stream)
 kettle.rotation.set(0,-1.06,0)
 kettle.position.copy(mist.position).applyQuaternion(kettle.quaternion).negate()
 kettle.position.y-=.088
 stream.scale.y=.088
 stream.position.set(0,-.044,0)
 kettleFill=2.4
}
kettleAction.onclick=()=>{
 if(holdingKettle&&!cupsLeft&&byFilter())fillKettle()
 else carryKettle()
}
function updateKettleAction(dt){
 const near=byFilter()
 if(kettleFill){
  kettleFill=Math.max(0,kettleFill-dt)
  if(!near||!kettleFill){
   if(near)cupsLeft=kettleCapacity
   stream.removeFromParent()
   kettleFill=0
   poseHeldKettle()
  }
 }
 setHidden(kettleAction,!holdingKettle)
 if(!holdingKettle)return
 const canFill=near&&!cupsLeft
 setDisabled(kettleAction,!!kettleFill||(!canFill&&!atKettle()))
 const label=kettleFill?'Đang châm ấm…':canFill?'P · Châm đầy ấm':atKettle()?'6 · Đặt lại ấm':
  cupsLeft?'Ấm đầy · Về bếp':'Ấm cạn · Đến máy lọc'
 if(kettleAction.textContent!==label)kettleAction.textContent=label
}

function updateKettle(dt){
 const burner=burners[kettleSide]
 if(burner.mode){
  heat=Math.min(1,heat+dt/(burner.mode===2?8:16))
  if(heat>=1){burner.set(0);boiled=4;teaReady=true}
 }else if(boiled)boiled=Math.max(0,boiled-dt)
 else heat=Math.max(0,heat-dt/24)
 updateTea(dt)
 for(let i=0;i<2;i++)setDisabled(burners[i].button,!!pourTime||(!cupsLeft||!!boiled)&&i===kettleSide)
 mist.visible=heat>.78
 if(mist.visible)mist.children.forEach((m,i)=>{
  const t=(flameTime*1.25+i/6)%1
  m.position.set(-.035*t,.14*t,.009*Math.sin(t*7))
  m.scale.setScalar(.007+.023*t)
  m.material.opacity=(heat-.78)*1.4*Math.sin(t*Math.PI)
 })
 setDisabled(kettleButton,!!pourTime||!!boiled||burners.some(b=>b.mode)||(!cupsLeft&&!atKettle()))
 const label=!cupsLeft?(burners.some(b=>b.mode)?'Tắt bếp để lấy ấm':atKettle()?'6 · Mang ấm cạn':'Đến gần ấm cạn'):boiled?'Nước đã sôi':burner.mode?'Đun ấm · '+Math.floor(heat*100)+'%':
  kettleButton.disabled?'Tắt bếp để dời ấm':'3 · Dời ấm sang '+(kettleSide?'trái':'phải')
 if(kettleButton.textContent!==label)kettleButton.textContent=label
}

let flameTime=0
function updateGas(dt){
 if(!hob.parent)return
 const dx=hob.position.x-x,dy=-hob.position.z-y,d=Math.hypot(dx,dy)
 const away=level||flight||seat||dy<.29||d>1.52
 updateKettleAction(dt)
 setHidden(gasPanel,!!(holdingKettle||away||carrying||transfer||scooping||water?.parent===c||
  pitch>-.08||dy*Math.cos(yaw)-dx*Math.sin(yaw)<.89*d))
 flameTime+=dt
 for(const b of burners){
  if(!b.mode)continue
  if(away){b.set(0);continue}
  b.fire.scale.y=(b.mode===1 ? .48 : 1.24)*(1+.055*Math.sin(flameTime*21+b.mode))
 }
 updateKettle(dt)
}

let cooker=null,riceState
function placeCooker(pot){
 cooker=pot
 cooker.position.set(1.68,a.levels[0]+.886,.52-a.d/2)
 s.add(cooker)
 hob.position.set(1.14,a.levels[0]+.915,.49-a.d/2)
 s.add(hob)
 if(!riceRooms.has(a.key))riceRooms.set(a.key,{open:false,t:0,mode:0,done:false})
 riceState=riceRooms.get(a.key)
 counterSpot.set(1.16,a.levels[0]+.886,.743-a.d/2)
 sinkSpot.set(.16,a.levels[0]+.932,.5-a.d/2)
 tableSpot.set(.75,a.levels[0]+.767,2.44-a.d/2)
 const station=new T.Group()
 station.position.copy(counterSpot)
 station.add(bowl.userData.parts.paddle)
 bowl.userData.station=station
 bowl.position.copy(bowlHome())
 bowl.rotation.z=riceState.onRack?Math.PI:0
 enableBeamShadow(bowl)
 s.add(station,bowl)
 posePaddle(0)
 if(riceState.served)showPortion()
 setRiceDisplay()
}
function setRiceDisplay(){
 reachCache.spot=null
 const {mode,done,t}=riceState
 const {lid,rice,grains,led}=cooker.userData.parts
 lid.rotation.x=-1.78*T.MathUtils.smoothstep(t,0,1)
 rice.scale.y=done ? .137 : .02
 rice.visible=t>0&&!riceState.served
 grains.visible=done&&t>0&&!riceState.served
 led.material.color.set([0x31494e,0xff522b,0xffd34a][mode])
 beam.shadow.needsUpdate=true
}
riceLid.onclick=()=>{
 if(ricePanel.hidden||scooping||riceState.mode===1)return
 riceState.open=!riceState.open
}
ricePower.onclick=()=>{
 if(ricePanel.hidden||riceState.t||riceState.open||riceState.mode===1)return
 if(!riceState.mode&&(carrying||transfer||riceState.onRack||riceState.atTable))return
 riceState.mode=riceState.mode===2?0:1
 if(riceState.mode===1){
  riceState.done=false
  riceState.served=false
  riceState.bites=3
  showPortion()
  posePaddle(0)
  riceState.end=performance.now()+8000
 }
 setRiceDisplay()
}
function updateCooker(dt){
 if(!cooker)return
 const q=riceState,seconds=Math.ceil((q.end-performance.now())/1000)
 if(scooping){
  scooping=Math.min(1,scooping+dt/2.1)
  posePaddle(scooping)
  if(scooping===1){
   q.served=true;q.bites=3;q.clean=false;showPortion();q.done=false;scooping=0
   setRiceDisplay()
  }
 }
 if(q.mode===1&&seconds<=0){
  q.mode=2;q.done=true;setRiceDisplay()
 }
 if(q.t!==Number(q.open)){
  q.t=T.MathUtils.clamp(q.t+dt*(q.open?2:-2),0,1)
  setRiceDisplay()
 }
 const dx=cooker.position.x-x,dy=-cooker.position.z-y,d=Math.hypot(dx,dy)
 setHidden(ricePanel,!!(sipTime||level||flight||seat||dy<.28||d>1.48||dy*Math.cos(yaw)-dx*Math.sin(yaw)<.8*d))
 if(ricePanel.hidden)return
 setHidden(serveRice,!q.done||q.t!==1||!q.open)
 setDisabled(serveRice,!!scooping)
 const serving=scooping?'Đang xới…':'I · Xới cơm'
 if(serveRice.textContent!==serving)serveRice.textContent=serving
 setDisabled(riceLid,q.mode===1||!!scooping)
 const missing=!q.mode&&(carrying||transfer||q.onRack||q.atTable)
 setDisabled(ricePower,q.t||q.open||q.mode===1||missing)
 const lid=q.open?'K · Đóng nắp':'K · Mở nắp'
 const label=missing?'Đặt chén lại bếp':q.mode===1?'Đang nấu · '+seconds+' s':q.mode===2?'J · Tắt giữ ấm':'J · Nấu cơm'
 if(ricePower.textContent!==label)ricePower.textContent=label
 if(riceLid.textContent!==lid)riceLid.textContent=lid
}
const filterReady=()=>parseKitchenProp('filter').then(g=>g.scene)
let purifier=null,fillTime=0
const refill=document.createElement('button')
refill.id='refill'
refill.hidden=true
refill.style.cssText='position:fixed;left:12px;bottom:25%;z-index:4;background:#ffda98;color:#163e45'
document.body.append(refill)
const stream=new T.Mesh(new T.CylinderGeometry(.004,.005,1,8),new T.MeshBasicMaterial({color:0x9fe7ff}))
function byFilter(){
 if(!purifier||level||flight||seat)return false
 const dx=purifier.position.x-x,dy=-purifier.position.z-y
 const distance=Math.hypot(dx,dy)
 return dy>.29&&distance<1.45&&dy*Math.cos(yaw)-dx*Math.sin(yaw)>.8*distance
}
refill.onclick=()=>{
 if(!byFilter()||water.parent!==c||drinking||fillTime||(portions.get(a.key)??4)>=4)return
 const tray=purifier.getObjectByName('Tray'),spout=purifier.getObjectByName('Spout')
 tray.add(water)
 water.position.set(0,0,0)
 water.rotation.set(0,0,0)
 water.getObjectByName('Nap').visible=false
 enableBeamShadow(water)
 const gap=spout.position.y-tray.position.y-.19
 stream.scale.y=gap
 stream.position.set(0,-gap/2,0)
 spout.add(stream)
 beam.shadow.needsUpdate=true
 fillTime=(4-portions.get(a.key))*.45+.45
 sipWater.hidden=true
}
function updateRefill(dt){
 const near=byFilter()
 if(fillTime){
  fillTime=Math.max(0,fillTime-dt)
  if(!near||!fillTime){
   if(near)portions.set(a.key,4)
   fillTime=0
   stream.removeFromParent()
   c.add(water)
   water.traverse(o=>{if(o.isMesh)o.castShadow=false})
   waterPose(0)
   beam.shadow.needsUpdate=true
   sipWater.hidden=false
   waterLabel()
  }
 }
 setHidden(refill,!near||!!drinking||(!fillTime&&water.parent!==c))
 if(refill.hidden)return
 const full=(portions.get(a.key)??4)===4
 setDisabled(refill,!!fillTime||full)
 const label=fillTime?'Đang châm nước…':full?'Chai đã đầy':'P · Châm đầy chai'
 if(refill.textContent!==label)refill.textContent=label
}
function clearWater(){
 for(const wave of sauceWaves)wave.removeFromParent()
 resetWipe()
 resetRolls()
 utensils?.scene.removeFromParent();utensils=null
 soundbar?.root.removeFromParent();soundbar=null
 wallClock?.root.removeFromParent();wallClock=null
 if(wallLute){
  wallLute.removeFromParent()
  wallLute=null
  luteBounds.length=0
 }
 tissueBin?.removeFromParent();tissueBin=binLid=null
 tissueBox?.removeFromParent();tissueBox=null
 breakfast?.removeFromParent();breakfast=null
 coffeeStation?.root.removeFromParent();coffeeStation=null;brewButton.hidden=true;coffeeButton.hidden=true
 restoreKettle()
 reachCache.spot=null
 markSpot(null)
 dishRack?.removeFromParent()
 stopRinse()
 bowl?.userData.station?.removeFromParent()
 carrying=false;transfer=0;carryButton.hidden=true
 bowl?.removeFromParent();scooping=0
 returnCup()
 pourTime=0
 hob.removeFromParent();gasPanel.hidden=true
 for(const b of burners)b.set(0)
 cooker?.removeFromParent();cooker=null;ricePanel.hidden=true
 fillTime=0
 refill.hidden=true
 stream.removeFromParent()
 purifier?.removeFromParent()
 purifier=null
 water?.removeFromParent()
 water=null
 drinking=0
 takeWater.hidden=sipWater.hidden=true
}
function waterPose(t){
 const lift=T.MathUtils.smoothstep(t,.2,.49)*(1-T.MathUtils.smoothstep(t,.63,.84))
 const twist=T.MathUtils.smoothstep(t,0,.18)*(1-T.MathUtils.smoothstep(t,.84,1))
 waterAspect=c.aspect
 const cap=water.getObjectByName('Nap')
 cap.rotation.y=twist*6
 cap.position.y=.195+twist*.036
 cap.visible=twist<.99
 const tilt=lift*1.83
 water.rotation.x=tilt
 water.position.set(Math.min(.155,c.aspect*.17)*(1-lift),-.003-.084*lift-.195*Math.cos(tilt),-.39+.29*lift-.195*Math.sin(tilt))
}
function storeWater(){
 const hinge=fridge[1].mesh.position
 s.add(water)
 waterPose(0)
 water.position.set(hinge.x+.53,a.levels[0]+.944,hinge.z-.2)
 enableBeamShadow(water)
 beam.shadow.needsUpdate=true
 sipWater.hidden=true
 takeWater.textContent='X · Lấy chai nước'
}
function waterLabel(){
 const n=portions.get(a.key)??4
 setDisabled(sipWater,!n||!!drinking)
 sipWater.textContent=drinking?'Đang uống…':n?'U · Uống nước · '+n+'/4':'Chai đã hết nước'
}
takeWater.onclick=()=>{
 if(holdingKettle||pourTime||sipTime)return
 if(carrying||transfer||!water||fillTime||drinking||fridgePanel.hidden||!fridge[1]?.open||fridge[1].t!==1)return
 if(water.parent===c)return storeWater()
 c.add(water)
 water.traverse(o=>{if(o.isMesh)o.castShadow=false})
 beam.shadow.needsUpdate=true
 waterPose(0)
 takeWater.textContent='X · Cất chai nước'
 sipWater.hidden=false
 waterLabel()
}
sipWater.onclick=()=>{
 if(!water||water.parent!==c||drinking||portions.get(a.key)===0)return
 drinking=.001
 waterLabel()
}
function updateWater(dt){
 if(!water)return
 setHidden(takeWater,carrying||!!transfer||!fridge[1].open||fridge[1].t!==1||!!drinking)
 if(water.parent!==c||(!drinking&&waterAspect===c.aspect))return
 if(drinking){
  const next=drinking+dt/1.65
  if(drinking<.55&&next>=.55)portions.set(a.key,(portions.get(a.key)??4)-1)
  drinking=next>=1?0:next
  if(!drinking)waterLabel()
 }
 waterPose(drinking)
}
function inSwing(u,v){
 const hinge=fridge[0].mesh.position
 return Math.hypot(u-hinge.x,v+hinge.z)<1.15
}
function fridgeBlocked(u,v){
 for(const door of fridge){
  if(door.t!==Number(door.open)&&inSwing(u,v))return true
  const p=door.mesh.position,dx=u-p.x,dy=-v-p.z
  const angle=-door.mesh.rotation.y,cs=Math.cos(angle),sn=Math.sin(angle)
  const along=T.MathUtils.clamp(dx*cs+dy*sn,0,.805)
  if(Math.hypot(dx-along*cs,dy-along*sn)<radius+.085)return true
 }
 return false
}
function updateFridge(dt){
 if(!fridge.length)return
 const p=fridge[0].mesh.position,dx=p.x+.4-x,dy=-p.z-y
 setHidden(fridgePanel,!!(level||flight||seat||dy<.08||Math.hypot(dx,dy)>1.85||
  dy*Math.cos(yaw)-dx*Math.sin(yaw)<.55*Math.hypot(dx,dy)))
 for(const [i,d] of fridge.entries()){
  if(d.t!==Number(d.open)){
   d.t=T.MathUtils.clamp(d.t+dt*(d.open?1.7:-1.7),0,1)
   reachCache.spot=null
   d.mesh.rotation.y=-Math.PI*.5*T.MathUtils.smoothstep(d.t,0,1)
   beam.shadow.needsUpdate=true
  }
  if(fridgePanel.hidden)continue
  const btn=fridgeButtons[i],wait=inSwing(x,y)
  setHidden(btn,wait&&i===1)
  setDisabled(btn,wait)
  const label=wait?'Lùi khỏi cánh tủ':(i?'C':'Z')+' · '+(d.open?'Đóng':'Mở')+(i?' ngăn mát':' ngăn đá')
  if(btn.textContent!==label)btn.textContent=label
 }
}
function updateDoors(dt){
 for(const o of doors){
  o.t=T.MathUtils.clamp(o.t+dt*(o.open?1.55:-1.55),0,1)
  const angle=o.t*o.t*(3-2*o.t)*Math.PI/2
  if(o.L.rotation.y!==-angle)beam.shadow.needsUpdate=true
  o.L.rotation.y=-angle;o.R.rotation.y=angle
 }
 const o=nearby(),btn=$('action')
 if(standingLute){setHidden(btn,true);return}
 if(seat||byDiningChair()||canRest()||canSit()&&!facingSwitch()){
  setHidden(btn,!!seat&&(seat.t<1||seat.leaving||!!seat.bite||!!wipeTime||!!limeTime||!!rollTime))
  setLabel(btn,seat?(seat.lying?'E · Rời giường':'E · Đứng dậy'):byDiningChair()?'E · Ngồi vào bàn':canRest()?'E · Nằm nghỉ':'E · Ngồi sofa')
  return
 }
 if(facingSwitch()){
  setHidden(btn,false)
  setLabel(btn,off.has(lampKey())?'E · Bật đèn':'E · Tắt đèn')
  return
 }
 setHidden(btn,!o)
 if(o)setLabel(btn,y<=o.v+.3&&y>=o.v-o.w/2-.26?'Đứng xa cánh cửa để đóng':'E  ·  '+(o.open?'Đóng cửa':'Mở cửa'))
}
const radius=.235
function blocked(u,v,boxes){
 return boxes.some(([l,m,n,p])=>Math.max(0,l-u,u-n)**2+Math.max(0,m-v,v-p)**2<radius**2)
}
function move(u,v){
 if(Math.abs(u)>a.w/2-.31||v>a.d/2-.31||v< -a.d/2+(level?.32:-7))return
 const {begin,end,half,stairs,levels}=a
 if(flight){
  if(Math.abs(u-flight.cx)>half-.29)return
  if(v>=end||v<=begin){
   const dest=flight.from+(v>=end?1:0)
   if(blocked(u,v,a.walls[dest]))return
   level=dest;rects=a.walls[level];$('floor').value=level;flight=null;shadeFloor()
  }
 }else{
  if(blocked(u,v,rects)||(!level&&(fridgeBlocked(u,v)||blocked(u,v,luteBounds))))return
  if(!level){
   for(const o of doors){
    const dx=Math.abs(u-o.u)
    if(o.t<.98&&dx<o.w/2+.24&&v>o.v-o.w/2-.29&&v<o.v+.33)return
    if(dx<o.w/2+.25&&Math.abs(v-o.v)<.27&&(dx>o.w/2-.25||o.t<.98))return
    if(dx<o.w/2+.25&&v<o.v+.24&&v>o.v-o.w/2-.24&&
       ((o.t>0&&o.t<.98)||(o.t>=.98&&dx>o.w/2-.25)))return
   }
  }
  for(const cx of stairs){
   if(Math.abs(u-cx)>half+.25)continue
   const aligned=Math.abs(u-cx)<=half-.29
   if(v>begin&&v<end){
    if(!aligned)return
    if(y<=begin&&level<levels.length-1)flight={cx,from:level}
    else if(y>=end&&level>0)flight={cx,from:level-1}
    else return
   }else if((Math.abs(v-begin)<.23&&(!aligned||level===levels.length-1))||
            (Math.abs(v-end)<.23&&(!aligned||!level)))return
  }
 }
 if(a.bays>1&&!level&&y< -a.d/2&&v>=-a.d/2){
  const j=doors.findIndex(o=>Math.abs(u-o.u)<o.w/2)
  if(j>=0&&j!==+$('unit').value){
   $('unit').value=j
   start=doors[j].u
   clearLamps()
   hangLamps(activeTemplate)
  }
 }
 x=u;y=v
}
function feet(){
 if(flight){
  const z=a.levels[flight.from],h=a.levels[flight.from+1]-z
  const t=(y-a.begin)/(a.end-a.begin)
  return z+h*t+.012*Math.sin(t*a.count*Math.PI*2)
 }
 if(level)return a.levels[level]
 const apron=a.key.startsWith('nha-vung-mien')||a.key.endsWith('nha-ton-hien')?2.65:a.entry<0?1.7:a.w>10?2.35:.42
 return a.levels[0]*T.MathUtils.smoothstep(y+a.d/2,-apron,-apron*.52)
}
function map(){
 ctx.clearRect(0,0,180,158);ctx.save();ctx.translate(90,61)
 let f=Math.min(164/a.w,134/(a.d+6));ctx.scale(f,-f)
 ctx.fillStyle='#557672';ctx.fillRect(-a.w/2,-a.d/2,a.w,a.d)
 ctx.fillStyle='#e0e5d5'
 for(let [l,m,n,p] of rects)ctx.fillRect(l,m,n-l,p-m)
 for(const cx of a.stairs){
  ctx.fillStyle='#dd994d';ctx.fillRect(cx-a.half,a.begin,2*a.half,a.end-a.begin)
  ctx.fillStyle='#563926'
  for(let i=1;i<a.count;i+=2)ctx.fillRect(cx-a.half,a.begin+i*(a.end-a.begin)/a.count,2*a.half,.065)
 }
 ctx.translate(x,y);ctx.rotate(yaw);ctx.scale(1/f,1/f)
 ctx.fillStyle='#ffb750';ctx.beginPath();ctx.moveTo(0,8);ctx.lineTo(-5,-5);ctx.lineTo(5,-5);ctx.fill();ctx.restore()
}
function draw(t){
 requestAnimationFrame(draw)
 let dt=Math.min(.05,(t-prev)*.001);prev=t
 updateSeat(dt)
 setHidden(tvControls,!(atTV()&&screen?.parent&&!viewBlend&&!viewActive))
 setHidden(tv,tvControls.hidden)
 let k=q=>+keys.has(q)
 if(!viewBlend&&document.activeElement!==handSpeed)yaw+=dt*1.8*(k('ArrowLeft')-k('ArrowRight'))
 let u=k('KeyD')-k('KeyA'),v=k('KeyW')-k('KeyS'),d=dt*(k('ShiftLeft')?3.6:1.66)/Math.max(1,Math.hypot(u,v))
 let X=x+d*(u*Math.cos(yaw)-v*Math.sin(yaw)),Y=y+d*(v*Math.cos(yaw)+u*Math.sin(yaw))

 updateDrawers(dt)
 updateFridge(dt)
 updateWater(dt)
 updateRefill(dt)
 updateCooker(dt)
 updateGas(dt)
 updateDoors(dt)
 if((u||v)&&basketUp)basketUp=false
 if(model&&!seat&&!sipTime&&!basketTravel&&!standingLute&&viewTarget!==bookBack){
  move(X,y)
  if(!flight)for(const cx of a.stairs){
   const approach=Y>y&&level<a.levels.length-1&&y<=a.begin&&a.begin-y<.78
   const descend=Y<y&&level>0&&y>=a.end&&y-a.end<.78
   if((approach||descend)&&Math.abs(x-cx)<a.half)
    move(x+T.MathUtils.clamp(cx-x,-dt*2.6,dt*2.6),y)
  }
  move(x,Y)
 }
 const inside=y> -a.d/2
 const eye=Number($('eye').value)
 c.position.set(x,feet()+T.MathUtils.lerp(eye,seat?.lying ? .86 : 1.19+(eye-1.6)*.42,seat?T.MathUtils.smoothstep(seat.t,0,1):0),-y)
 c.rotation.set(pitch,yaw,0,'YXZ');updateSeatView(dt);if(pencil)updatePencil(dt);if(lid)updateCase(dt);updatePickle(dt);updateCap(dt);updateLotusCup(dt);updateRemote(dt);sky(dt);updateHandFan(dt)
 if(model)setLabel($('msg'),seat?(seat.lying?'Nằm nghỉ · Tầng ':seat.dining?'Bàn ăn · Tầng ':'Sofa · Tầng ')+(level+1):flight?'Cầu thang · '+(flight.from+1)+' ↔ '+(flight.from+2):(inside?'Bên trong':'Trước cửa')+' · Tầng '+(level+1))
 updateSip(dt)
 updateBasket(dt)
 updateBowl(dt)
 updateClock()
 updateWipe(dt)
 updateRolls(dt)
 updateMeal(dt)
 updatePhin(dt)
 refreshBeam()
 if(switchMoving)updateStudySwitch(dt)
 updateFan(dt)
 updateFloorProps();map();r.render(s,c)
}
const requestedPlace=new URLSearchParams(location.search).get('place')
const initialPlace=window.rows.findIndex(row=>row.key===requestedPlace)
$('place').value=initialPlace<0?1:initialPlace
load();requestAnimationFrame(draw)








