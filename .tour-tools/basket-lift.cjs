const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
let src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={
 approach(sign){
  const u=basketHome.x+sign*.7,v=-basketHome.z-.14
  if(blocked(u,v,rects))throw Error('blocked '+sign)
  x=u;y=v;yaw=sign*1.37;pitch=-.64
 },
 visible:()=>!basketButton.hidden,
 up:()=>basketTravel===1,
 down:()=>!basketTravel&&!basketUp&&marketBasket.position.equals(basketHome),
 sweep(){
  const box=new T.Box3().setFromObject(marketBasket)
  box.min.y+=.001
  const region=box.clone().expandByVector(new T.Vector3(.14,.54,0))
  const triangles=[]
  model.updateMatrixWorld()
  model.traverse(o=>{
   if(!o.isMesh)return
   const g=o.geometry,p=g.attributes.position,idx=g.index
   for(let i=0;i<(idx?idx.count:p.count);i+=3){
    const tri=new T.Triangle()
    ;[tri.a,tri.b,tri.c].forEach((v,k)=>v.fromBufferAttribute(p,idx?idx.getX(i+k):i+k).applyMatrix4(o.matrixWorld))
    if(region.intersectsTriangle(tri))triangles.push(tri)
   }
  })
  const sample=new T.Box3(),parts=[],delta=new T.Vector3()
  marketBasket.traverse(o=>{
   if(!o.isMesh)return
   const g=o.geometry,p=g.attributes.position,idx=g.index
   for(let i=0;i<(idx?idx.count:p.count);i+=3){
    const part=new T.Box3(),points=[]
    for(let k=i;k<i+3;k++)points.push(new T.Vector3().fromBufferAttribute(p,idx?idx.getX(k):k).applyMatrix4(o.matrixWorld))
    part.setFromPoints(points);part.tri=new T.Triangle(...points)
    part.min.y=Math.max(part.min.y,box.min.y)
    if(!part.isEmpty()){const sweep=part.clone().expandByVector(new T.Vector3(.14,.54,0));part.near=triangles.filter(tri=>sweep.intersectsTriangle(tri));if(part.near.length)parts.push(part)}
   }
  })
  const ray=new T.Ray(),hit=new T.Vector3(),dir=new T.Vector3()
  function crosses(a,b){
   return [[a.a,a.b],[a.b,a.c],[a.c,a.a]].some(([start,end])=>{
    const len=dir.subVectors(end,start).length()
    ray.set(start,dir.normalize())
    return ray.intersectTriangle(b.a,b.b,b.c,false,hit)&&hit.y>box.min.y&&start.distanceTo(hit)<=len
   })
  }
  for(let i=0;i<=200;i++){
   basketUp=i<=100
   updateBasket(.01/(basketUp?1.35:1.65))
   delta.copy(marketBasket.position).sub(basketHome);for(const part of parts){sample.copy(part).translate(delta)
   for(const tri of part.near)if(sample.intersectsTriangle(tri)){
    const t=part.tri.clone()
    for(const v of [t.a,t.b,t.c])v.add(delta)
    if(crosses(t,tri)||crosses(tri,t))throw Error('collision '+i+JSON.stringify(hit))
   }
   }
  }
  parkBasket()
  return triangles.length
 }
}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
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


 for(const sign of [1,-1]){
  await p.evaluate(s=>qa.approach(s),sign)
  await p.waitForFunction(()=>qa.visible())
  console.log(i,sign,await p.evaluate(()=>qa.sweep()))
  await p.waitForFunction(()=>qa.visible())
  await p.keyboard.press('b')
  await p.waitForFunction(()=>qa.up())
  if(sign===1)await p.screenshot({path:'.tour-tools/basket-lift-'+i+'.png'})
  if(sign===1)await p.getByText('B · Đặt lại ghế',{exact:true}).click()
  else await p.keyboard.press('Escape')
  await p.waitForFunction(()=>qa.down())
 }
 await p.keyboard.press('b')
 await p.waitForFunction(()=>qa.up())
 await p.keyboard.down('w')
 await p.waitForFunction(()=>qa.down())
 await p.keyboard.up('w')
 await p.evaluate(()=>qa.approach(1))
 await p.waitForFunction(()=>qa.visible())
 await p.keyboard.press('b')
 await p.waitForFunction(()=>qa.up())
 await p.keyboard.press('r')
 await p.waitForFunction(()=>qa.down())
 await p.waitForFunction(()=>!qa.visible())
 console.log(i,'OK')
 }
 }finally{await b.close()}
})()
