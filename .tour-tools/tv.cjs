const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={approach(sign){
 const u=sofa.u-.85,v=sofa.v+sign*.92
 if(blocked(u,v,rects))throw Error('blocked '+a.key+' '+level)
 x=u;y=v;yaw=-Math.PI/2;pitch=0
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
 for(let f=0;f<=1;f++){
 await p.selectOption('#floor',''+f)
 await p.click('#go')
 for(const sign of [1]){
 const start=await p.evaluate(d=>qa.approach(d),sign)
 await p.waitForSelector('#action:text("Ngồi sofa")')
 await p.keyboard.press('e')
 await p.waitForSelector('#action:text("Đứng dậy")')
 const end=await p.evaluate(()=>qa.state())
 if(Math.abs(end[3]-1.19)>.01)throw Error('height')
 await p.keyboard.down('w');await p.waitForTimeout(80);await p.keyboard.up('w')
 if(JSON.stringify(end)!==JSON.stringify(await p.evaluate(()=>qa.state())))throw Error('drift')
 if(!f){
 await p.keyboard.press('t')
 await p.waitForSelector('button[aria-pressed=true]')
 await p.waitForTimeout(150)
 if(i===1)await p.screenshot({path:'.tour-tools/tv.png'})
 await p.click('button[aria-pressed=true]')
 await p.waitForSelector('button[aria-pressed=false]')
 }else if(await p.locator('button[aria-pressed]').isVisible())throw Error('upstairs')
 await p.click('#action')
 await p.waitForFunction(()=>qa.state()[2]===-1)
 const back=await p.evaluate(()=>qa.state());if(Math.hypot(start[0]-back[0],start[1]-back[1])>.00001)throw Error('return '+start+' '+back)
 console.log(i,f,sign,'OK')
 }
 }
 }
 }finally{await b.close()}
})()

