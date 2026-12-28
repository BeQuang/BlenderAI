const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={channel(){return [screen.userData.channel,screen.material.map.uuid,screen.material.map.version]},approach(sign){
 const u=sofa.u-.85,v=sofa.v+sign*.92
 if(blocked(u,v,rects))throw Error('blocked '+a.key+' '+level)
 x=u;y=v;yaw=-Math.PI/2;pitch=0
 return [x,y]
},state(){return [x,y,seat?.t??-1,c.position.y-a.levels[level]]}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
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
 for(let f=0;f<=0;f++){
 await p.setViewportSize(i===2?{width:360,height:740}:{width:950,height:600})
 await p.click('#go')
 for(const sign of [1]){
 const start=await p.evaluate(d=>qa.approach(d),sign)
 await p.waitForSelector('#action:text("Ngồi sofa")')
 await p.keyboard.press('e')
 await p.waitForSelector('#action:text("Đứng dậy")')

 const state=()=>p.evaluate(()=>qa.channel())
 await p.click('#tvControls button:first-child')
 const startChannel=await state()
 if(startChannel[0]!==0)throw Error('initial')
 await p.keyboard.press('[')
 if((await state())[0]!==2)throw Error('previous')
 await p.screenshot({path:'.tour-tools/terraces-'+i+'.png'})
 await p.click('[aria-label="Kênh sau"]')
 if((await state())[0]!==0)throw Error('wrap')
 await p.keyboard.press(']')
 await p.waitForSelector('text=Hội An')
 const selected=await state()
 await p.waitForTimeout(300)
 await p.screenshot({path:'.tour-tools/lanterns-'+i+'.png'})
 if(selected[0]!==1||selected[1]!==startChannel[1]||(await state())[2]!==selected[2])throw Error('texture')
 await p.keyboard.press('t')
 await p.keyboard.press(']')
 await p.keyboard.press('t')
 if((await state())[0]!==1)throw Error('power')
 await p.keyboard.press('=')
 await p.waitForSelector('#tvControls',{state:'hidden'})
 await p.keyboard.press(']')
 if((await state())[0]!==1)throw Error('zoom')
 await p.keyboard.press('Escape')
 await p.waitForSelector('#tvControls')
 await p.keyboard.press('e')
 await p.waitForFunction(()=>qa.state()[2]===-1)
 console.log('OK',i)
 }
 }
 }
 }finally{await b.close()}
})()
