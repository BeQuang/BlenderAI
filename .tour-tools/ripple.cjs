const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
.replace(' updateRolls(dt)\r\n',' if(!window.closeup)updateRolls(dt)\r\n')
.replace('map();r.render(s,c)', 'map();if(window.closeup&&breakfast){const center=breakfast.getObjectByName("Sauce").getWorldPosition(new T.Vector3());c.position.copy(center).add(new T.Vector3(.035,.081,.046));c.lookAt(center)}r.render(s,c)')
const js=es.buildSync({stdin:{contents:src+`
window.qa={
 sweep(hz){
  const sauce=breakfast.getObjectByName('Sauce')
  if(sauceWaves.some(w=>w.parent!==sauce||w.castShadow||w.geometry!==crestGeometry||w.visible))throw Error('mount')
  const dt=1/hz
  let total=0
  for(let k=-1;k<4;k++){
   if(k<0)limeButton.click()
   else rollButton.click()
   const active=[false,false]
   let prev=.1
   while(limeTime||rollTime){
    updateRolls(dt)
    let dy=0
    if(k>=0){
     const {mesh,length}=rolls[k]
     dy=mesh.position.y+length*Math.sin(mesh.rotation.z)-sauce.position.y
    }
    sauceWaves.forEach((w,i)=>{
     if(!w.visible)return
     if(!active[i]){
      if(k<0){
       const delay=limeTime-(2+i*.2)
       if(delay<0||delay>dt+.00001)throw Error('drop '+delay)
      }else if(i===0?prev<0||dy>.00001:prev>0||dy<-.00001)throw Error('dip '+[k,i,prev,dy])
      total++
      active[i]=true
     }
     if(w.scale.x*.028>=.029||w.material.opacity<=0||w.position.y>=.001)throw Error('bounds')
    })
    prev=dy
   }
   if(sauceWaves.some(w=>w.visible)||!active.every(Boolean))throw Error('missing crest '+k)
  }
  if(total!==10)throw Error('count '+total)
  setupRolls()
  updateRolls(0)
  return [total,crestGeometry.uuid]
 },
 close(){
  window.closeup=true
  limeButton.click()
  updateRolls(2.295)
  if(!sauceWaves.every(w=>w.visible))throw Error('overlap')
 },
 reset(){window.closeup=false;return sauceWaves.every(w=>!w.visible)&&!limeTime&&!rollTime},
 walk(){
 function go(u,v){
 const X=x,Y=y,n=Math.ceil(Math.hypot(u-X,v-Y)/.04)
 for(let i=1;i<=n;i++)move(X+(u-X)*i/n,Y+(v-Y)*i/n)
 if(Math.hypot(x-u,y-v)>.01||flight)throw Error([x,y,u,v].join(','))
 }
 go(x,-a.d/2-1.8);interact();updateDoors(1)
 go(x,-a.d/2+.8);go(-.68,y);go(x,a.d/2-1.37)
 const p=fridge[0].mesh.position
 go(.75,y);yaw=Math.PI;pitch=-.68
}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:1080,height:720}})
 p.setDefaultTimeout(15000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 if(i===2)await p.setViewportSize({width:360,height:740});if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')

 await p.evaluate(()=>qa.walk())


 await p.keyboard.press('e')
 await p.waitForSelector('text=Vắt chanh')
 for(const hz of [20,60,120])console.log(i,hz,await p.evaluate(hz=>qa.sweep(hz),hz))
 await p.evaluate(()=>qa.close())
 await p.waitForTimeout(300)
 await p.screenshot({path:'.tour-tools/ripple-'+i+'.png'})
 await p.keyboard.press('r')
 if(!await p.evaluate(()=>qa.reset()))throw Error('reset')
 }
 }finally{await b.close()}
})()
