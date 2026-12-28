const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={approach(sign){
 const u=bed.u+sign*.38,v=bed.v-1.42
 if(blocked(u,v,rects))throw Error('blocked '+a.key+' '+level)
 x=u;y=v;yaw=0;pitch=0
 return [x,y]
},state(){return [x,y,seat?.t??-1,c.position.y-a.levels[level]]}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:950,height:600}})
 p.setDefaultTimeout(5000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')
 for(let f=1;f<=i;f++){
 await p.selectOption('#floor',''+f)
 await p.click('#go')
 for(const sign of [-1,1]){
 const start=await p.evaluate(d=>qa.approach(d),sign)
 await p.waitForSelector('#action:text("Nằm nghỉ")')
 await p.keyboard.press('e')
 await p.waitForSelector('#action:text("Rời giường")')
 const end=await p.evaluate(()=>qa.state())
 if(Math.abs(end[0]-(.73+sign*.3875))>.001||Math.abs(end[1]-await p.evaluate(()=>window.rows[+document.querySelector('#place').value].d/2-.59))>.001)throw Error('pillow')
 if(Math.abs(end[3]-.86)>.01)throw Error('height')
 await p.keyboard.down('w');await p.waitForTimeout(80);await p.keyboard.up('w')
 if(JSON.stringify(end)!==JSON.stringify(await p.evaluate(()=>qa.state())))throw Error('drift')
 if(i===1&&f===1&&sign===1)await p.screenshot({path:'.tour-tools/bed.png'})
 await p.click('#action')
 await p.waitForFunction(()=>qa.state()[2]===-1)
 const back=await p.evaluate(()=>qa.state());if(Math.hypot(start[0]-back[0],start[1]-back[1])>.00001)throw Error('return '+start+' '+back)
 console.log(i,f,sign,'OK')
 }
 }
 }
 }finally{await b.close()}
})()

