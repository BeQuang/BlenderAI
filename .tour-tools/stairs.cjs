const {chromium}=require('playwright-core'),{pathToFileURL}=require('url'),es=require('esbuild')
const src=require('fs').readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+'\nwindow.test={move,feet,interact,updateDoors,get state(){return {x,y,level,flight,a,doors}},look(v,p){yaw=v;pitch=p}}',resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
const b=await chromium.launch({channel:'msedge'});try{
const p=await b.newPage({viewport:{width:1250,height:780}})
p.on('pageerror',console.log);p.setDefaultTimeout(10000)
await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
await p.goto(pathToFileURL(process.cwd()+'/trang-xem/tham-quan/index.html').href)
await p.waitForFunction(()=>window.test?.state.doors.length)
for(let i of [1,...Array.from({length:38},(_,j)=>j).filter(j=>j!==1)]){
if(i!==1)await p.selectOption('#place',''+i)
await p.waitForFunction(()=>window.test.state.doors.length>0)
const check=await p.evaluate(()=>{
const {a,doors}=test.state
function go(u,v){
 let {x,y}=test.state,n=Math.ceil(Math.hypot(u-x,v-y)/.055)
 for(let j=1;j<=n;j++)test.move(x+(u-x)*j/n,y+(v-y)*j/n)
 if(Math.hypot(test.state.x-u,test.state.y-v)>.01)throw Error(JSON.stringify([u,v,test.state.x,test.state.y]))
}
window.goXY=go
let results=[]
for(let j=0;j<a.bays;j++){
 document.querySelector('#unit').value=j;document.querySelector('#reset').click()
 let {x}=test.state,v=-a.d/2
 try{
 go(x,v-1.8)
 if(!doors[j].open){test.interact();test.updateDoors(1)}
 go(x,v+.75)
 if(!a.stairs.length)continue
 let cx=a.stairs[j],side=cx+a.half+.53
 go(cx,v+.75)
 for(let f=1;f<a.levels.length;f++){
 go(cx,a.end+.45)
 if(test.state.level!==f)throw Error('level')
 if(f<a.levels.length-1){
 go(side,a.end+.45);go(side,a.begin-.43);go(cx,a.begin-.43)
 }
 }
 for(let f=a.levels.length-2;f>=0;f--){
 go(cx,a.begin-.43)
 if(test.state.level!==f)throw Error('down')
 if(f>0){go(side,a.begin-.43);go(side,a.end+.45);go(cx,a.end+.45)}
 }
 }catch(e){results.push([j,e.message])}
}
return [a.key,results]
})
console.log(JSON.stringify(check))
if(i===1){
 await p.evaluate(()=>{test.look(0,.13)})
 await p.waitForTimeout(180);await p.screenshot({path:'.tour-tools/step.png'})
 await p.evaluate(()=>{goXY(-1.9,2.55);test.look(-2.47,-.51)})
 await p.waitForTimeout(180);await p.screenshot({path:'.tour-tools/top.png'})
}
}
}finally{await b.close()}
})()
