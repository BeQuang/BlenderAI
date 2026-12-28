const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs'),assert=require('node:assert/strict')
// Optional deterministic pixel comparison for translucent surfaces on MSAA devices.
const angle=process.argv.find(arg=>arg.startsWith('--angle='))?.split('=')[1]
if(angle)assert(['swiftshader','d3d11'].includes(angle))
const raw=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const hires=process.argv.includes('--double-size')
const probe=process.argv.includes('--probe-front')
const trace=process.argv.includes('--trace-glass')
const noMSAA=hires||process.argv.includes('--no-msaa')
const src=noMSAA?raw.replace('antialias:true','antialias:false'):raw
const js=es.buildSync({stdin:{contents:src+`
window.floorRenderer=()=>{
 const gl=r.getContext(),ext=gl.getExtension('WEBGL_debug_renderer_info')
 return {renderer:ext?gl.getParameter(ext.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER),
  samples:gl.getParameter(gl.SAMPLES),size:[gl.drawingBufferWidth,gl.drawingBufferHeight]}
}
window.compareFloor=({trace,probe})=>{
 const glass=[oilLamp.getObjectByName('Chimney'),pickleJar.getObjectByName('PickleGlass')]
 const glNames=glass.map(o=>o.name)

 const gl=r.getContext(),size=4*gl.drawingBufferWidth*gl.drawingBufferHeight
 const control=new Uint8Array(size),before=new Uint8Array(size),after=new Uint8Array(size)
 const render=buf=>{
  r.render(s,c)
  gl.readPixels(0,0,gl.drawingBufferWidth,gl.drawingBufferHeight,gl.RGBA,gl.UNSIGNED_BYTE,buf)
  return [r.info.render.calls,r.info.render.triangles]
 }
 const sample=(label,u,v,height,angle,tilt)=>{
  c.position.set(u,height,-v)
  c.rotation.set(tilt,angle,0,'YXZ')
  showFloorProps()
  render(control)
  const base=render(before)
  updateFloorProps()
  const opt=render(after)
  let repeatDiff=0
  for(let i=0;i<size;i+=4)if(control[i]!==before[i]||control[i+1]!==before[i+1]||control[i+2]!==before[i+2])repeatDiff++
  let diff=0
  for(let i=0;i<size;i+=4)if(before[i]!==after[i]||before[i+1]!==after[i+1]||before[i+2]!==after[i+2])diff++
  const kept=floorProps.filter(o=>o.root.visible).length
  const changes=[]
  if(trace&&(diff||repeatDiff)){
   const w=gl.drawingBufferWidth,h=gl.drawingBufferHeight,ray=new T.Raycaster()
   const candidates=[]
   s.traverseVisible(o=>{if(o.isMesh)candidates.push(o)})
   for(let i=0;i<size&&changes.length<100;i+=4){
    const rgb=buf=>buf[i]*65536+buf[i+1]*256+buf[i+2]
    if(rgb(control)===rgb(before)&&rgb(before)===rgb(after))continue
    const x=i/4%w,y=Math.floor(i/4/w)
    ray.setFromCamera({x:2*(x+.5)/w-1,y:2*(y+.5)/h-1},c)
    const hit=ray.intersectObjects(candidates,false).slice(0,3).map(({object:o})=>o.name||o.parent.name||o.geometry.type)
    changes.push([x,y,hit.join('/'),...[control,before,after].map(buf=>rgb(buf).toString(16))])
   }
  }
  const result={label,base,opt,diff,repeatDiff,kept}
  if(probe){
   result.changes=changes
   result.rays=changes.map(([x,y])=>{
    const ray=new T.Raycaster()
    ray.setFromCamera({x:2*(x+.5)/gl.drawingBufferWidth-1,y:2*(y+.5)/gl.drawingBufferHeight-1},c)
    return ray.intersectObjects([model,...floorProps.map(o=>o.root)]).slice(0,8).map(h=>[h.object.name,h.point.toArray().map(v=>+v.toFixed(4))])
   })
   result.restored=[]
   // The slab covers the remote from this pose. Check the filtered image
   // against the same scene with only the remote removed, even on a clean GPU.
   result.remoteCulled=!remote.visible
   showFloorProps()
   remote.visible=false
   render(control)
   remote.visible=true
   updateFloorProps()
   result.remoteOnlyDiff=0
   for(let i=0;i<size;i+=4){
    if(control[i]!==after[i]||control[i+1]!==after[i+1]||control[i+2]!==after[i+2])result.remoteOnlyDiff++
   }
   for(const [index,{root}] of floorProps.entries()){
    if(root.visible)continue
    root.visible=true
    render(control)
    root.visible=false
    let changed=0
    for(let i=0;i<size;i+=4)if(control[i]!==after[i]||control[i+1]!==after[i+1]||control[i+2]!==after[i+2])changed++
    if(!changed)continue
    const pixels=()=>changes.map(([x,y])=>{
     const offset=4*(y*gl.drawingBufferWidth+x)
     return Array.from(control.slice(offset,offset+3))
    })
    const entry={index,name:root.name,changed,calls:r.info.render.calls-opt[0],pixels:pixels()}
    // A diagnostic solid colour identifies leaks through opaque surfaces.
    const saved=[],marker=new T.MeshBasicMaterial({color:0xff00ff,toneMapped:false,fog:false})
    try{
     root.visible=true
     root.traverse(o=>{if(o.isMesh){saved.push([o,o.material]);o.material=marker}})
     render(control)
     entry.marked=pixels()
     root.visible=false
     render(control)
     entry.hidden=pixels()
    }finally{
     for(const [o,m] of saved)o.material=m
     root.visible=false
     marker.dispose()
    }
    result.restored.push(entry)
   }
   return result
  }
  if(trace){
   result.changes=changes
   // Re-render each pose with one or both glass surfaces omitted. Never
   // exclude their pixels from the production comparison above.
   result.isolation={}
   for(const mask of [1,2,3]){
    glass.forEach((o,k)=>o.visible=!(mask&(1<<k)))
    showFloorProps()
    render(control)
    render(before)
    updateFloorProps()
    render(after)
    let repeat=0,filtered=0
    for(let i=0;i<size;i+=4){
     for(let j=i;j<i+3;j++)if(control[j]!==before[j]){repeat++;break}
     for(let j=i;j<i+3;j++)if(after[j]!==before[j]){filtered++;break}
    }
    result.isolation[mask===3?'both':glNames[mask-1]]={repeat,filtered}
   }
   glass.forEach(o=>o.visible=true)
  }
  return result
 }
 if(probe)return [sample('front1',a.entry,-a.d/2+.72,a.levels[1]+1.6,-.18,-.67)]
 const tests=[]
 for(const [f,h] of a.levels.entries()){
  tests.push(sample('front'+f,a.entry,-a.d/2+.72,h+1.6,-.18,-.67))
  tests.push(sample('rear'+f,0,a.d/2-.9,h+1.6,Math.PI,-.66))
  if(f)tests.push(sample('landing'+f,a.stairs[0],a.end+.35,h+1.6,Math.PI,-.94))
 }
 for(const k of [.24,.56,.87]){
  const v=a.begin+k*(a.end-a.begin)
  tests.push(sample('stairs'+k,a.stairs[0],v,1.6+T.MathUtils.lerp(a.levels[0],a.levels[1],k),Math.PI,-.78))
 }
 // Aim at the table from the entrance, lounge and both edges of the divider.
 for(const u of [0,.84,-.8,1.96,-1.45]){
  for(const v of [-a.d/2+.72,-1.55,.18]){
   const angle=Math.atan2(u-.75,a.d/2-2.65-v)
   tests.push(sample('divider '+u+' '+v,u,v,a.levels[0]+1.6,angle,-.17))
  }
 }
 for(const height of [1.25,1.95]){
  for(const u of [-.29,-.14,.01,1.68,1.82,1.94]){
   tests.push(sample('edge '+height+' '+u,u,.17,a.levels[0]+height,Math.atan2(u-.75,a.d/2-2.82),-.27))
  }
 }
 c.position.set(.84,a.levels[0]+1.6,1.55)
 updateFloorProps()
 const hidden=()=>floorProps.filter(o=>!o.root.visible).length
 const count=hidden()
 if(!count)throw Error('expected partition')
 setBeam(true)
 updateFloorProps()
 if(hidden())throw Error('missing flashlight shadow casters')
 setBeam(false)
 updateFloorProps()
 if(hidden()!==count)throw Error('stale filter')
 tests.push(sample('return',-.7,1.45,a.levels[0]+1.6,-.65,-.3))
 return tests
}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge',args:angle?['--use-angle='+angle]:[]})
 try{
 const p=await b.newPage({viewport:hires?{width:1280,height:840}:{width:640,height:420}})
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 const stats=[],devices=[]
 for(let i=1;i<=(probe?1:3);i++){
 if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')
 const device=await p.evaluate(()=>floorRenderer())
 if(angle)assert(device.renderer.toLowerCase().includes(angle),'Renderer fallback: '+device.renderer)
 assert(noMSAA?device.samples===0:device.samples>0,'Unexpected MSAA configuration')
 devices.push(device)
 const tests=await p.evaluate(v=>compareFloor(v),{trace:trace||probe,probe})
 stats.push(tests)
 console.table(tests)
 }
 const mode=probe?(noMSAA?'probe':'probe-msaa'):trace?'glass':hires?'double':noMSAA?'bench':'msaa'
 const path='.tour-tools/floor-'+mode+(angle?'-'+angle:'')
 const rows=stats.flat()
 const summary={browser:b.version(),...devices[0],views:rows.length,
  changed:rows.filter(t=>t.diff).length,repeatChanged:rows.filter(t=>t.repeatDiff).length,
  worst:Math.max(...rows.map(t=>t.diff)),repeatWorst:Math.max(...rows.map(t=>t.repeatDiff))}
 assert(devices.every(device=>JSON.stringify(device)===JSON.stringify(devices[0])))
 console.log(JSON.stringify(summary))
 fs.writeFileSync(path+'.json',JSON.stringify(stats,null,2))
 fs.writeFileSync(path+'-summary.json',JSON.stringify(summary,null,2))
 if(probe){
  console.log(JSON.stringify(rows[0]))
  assert(rows[0].remoteCulled&&rows[0].opt[0]<rows[0].base[0])
  if(noMSAA)assert.equal(rows[0].remoteOnlyDiff,0,'Other objects also changed the reference image')
  return
 }
 if(trace){
  for(const key of ['Chimney','PickleGlass','both']){
   const rows=stats.flat().map(t=>t.isolation[key])
   console.log('Hidden',key,rows.reduce((n,v)=>n+v.repeat,0),rows.reduce((n,v)=>n+v.filtered,0))
  }
 }
 assert(stats.flat().every(t=>!t.diff&&t.opt[0]<=t.base[0]))
 assert(stats.every(rows=>rows.some(t=>t.base[0]>t.opt[0])&&rows.at(-1).kept===18&&
  rows.some(t=>t.label.startsWith('divider')&&t.base[0]>t.opt[0])))
 }finally{await b.close()}
})()
