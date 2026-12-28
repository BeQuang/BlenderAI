const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={lamp(){return [!!carriedFrom,!!beam.parent,torch.visible]},stand(d){
 x=cabinet.position.x;y=-cabinet.position.z-d;yaw=0;pitch=-.78
 if(blocked(x,y,rects))throw Error('blocked start')
},status(){
 return [drawers[0].mesh.position.z-drawers[0].base,drawers[1].mesh.position.z-drawers[1].base,blocked(x,-cabinet.position.z-.55,rects)]
},check(){
 const u=cabinet.position.x,v=-cabinet.position.z
 if(!cabinet.parent||!blocked(u,v,rects)||blocked(u,v-.55,rects))throw Error('collision')
 yaw=-.45;pitch=-.36
 return !!bedsideLight.parent
},approach(sign){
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

 await p.evaluate(()=>qa.stand(.54))
 await p.waitForSelector('text=Lùi lại một bước')
 await p.keyboard.press('f')
 await p.evaluate(()=>qa.stand(1.15))
 await p.waitForSelector('text=Mở ngăn trên')
 const check=async(u,l)=>{
 const [a,b,blocked]=await p.evaluate(()=>qa.status())
 if(Math.abs(a-u)>.001||Math.abs(b-l)>.001||blocked!==!!(u||l))throw Error(JSON.stringify([a,b,blocked]))
 }
 await check(0,0)
 await p.keyboard.press('f')
 await p.waitForFunction(()=>qa.status()[0]>.22199)
 await check(.222,0)
 const verify=async(expected)=>{
 const got=await p.evaluate(()=>qa.lamp())
 if(String(got)!==String(expected))throw Error('torch '+got)
 }
 await p.waitForSelector('text=Lấy đèn pin')
 if(i===1)await p.screenshot({path:'.tour-tools/torch.png'})
 await p.keyboard.press('v')
 await verify([true,true,false])
 if(i===1){await p.keyboard.press('n');await p.keyboard.press('l');await p.waitForTimeout(900);await p.screenshot({path:'.tour-tools/torch-beam.png'})}
 await p.keyboard.press('h')
 await verify([true,false,false])
 await p.click('text=Bật đèn pin')
 await verify([true,true,false])
 await p.keyboard.press('f')
 await p.waitForFunction(()=>qa.status()[0]===0)
 await p.keyboard.press('v')
 await verify([true,true,false])
 await p.selectOption('#floor','0')
 await p.waitForSelector('text=Tắt đèn pin')
 await p.selectOption('#floor',''+f)
 await p.evaluate(()=>qa.stand(1.15))
 await verify([true,true,false])
 await p.waitForSelector('text=Mở ngăn trên')
 await p.keyboard.press('f')
 await p.click('text=Cất đèn pin')
 await verify([false,false,true])
 await p.click('text=Mở ngăn dưới')
 await p.waitForFunction(()=>qa.status()[1]>.22199)
 await check(.222,.222)
 await p.click('text=Đóng ngăn trên')
 await p.waitForFunction(()=>qa.status()[0]===0)
 await check(0,.222)
 await p.keyboard.press('g')
 await p.waitForFunction(()=>qa.status()[1]===0)
 await check(0,0)
 console.log(i,f,'OK')
 }
 }
 }finally{await b.close()}
})()

