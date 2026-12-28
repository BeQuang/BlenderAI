const {chromium}=require('playwright-core'),es=require('esbuild'),fs=require('fs')
const src=fs.readFileSync('script-blender/vn26/tour.js','utf8')
const js=es.buildSync({stdin:{contents:src+`
window.qa={probe(){
const ray=new T.Raycaster()
const out=[]
for(let i=.3;i<3.31;i+=.1){
 const row=[]
 for(let h=.9;h<2.45;h+=.1){
 ray.set(new T.Vector3(-a.w/2+.9,a.levels[0]+h,a.d/2-i),new T.Vector3(-1,0,0))
 const hit=ray.intersectObject(model)[0]
 row.push(hit?Math.round((hit.point.x+a.w/2)*100):'-')
 }
 out.push([i.toFixed(1),...new Set(row)].join(' '))
}
return [a.w,a.d,out,rects.filter(r=>r[0]<-a.w/2+.45&&r[1]<-a.d/2+3.4)]
}}`,resolveDir:process.cwd()+'/script-blender/vn26'},bundle:true,alias:{three:'./trang-xem/thu-vien/three.module.js'},write:false}).outputFiles[0].text
;(async()=>{
 const b=await chromium.launch({channel:'msedge'})
 try{
 const p=await b.newPage({viewport:{width:950,height:600}})
 p.setDefaultTimeout(15000)
 p.on('pageerror',console.log)
 await p.route('**/tour.js',r=>r.fulfill({body:js,contentType:'text/javascript'}))
 await p.goto('http://127.0.0.1:5180/tham-quan/index.html')
 for(let i=1;i<=3;i++){
 await p.setViewportSize(i===2?{width:360,height:740}:{width:950,height:600});if(i>1)await p.selectOption('#place',''+i)
 await p.waitForSelector('text=Trước cửa')
 for(let f=0;f<=0;f++){
 if(await p.inputValue('#floor')!=='0')throw Error('floor')
 await p.click('#go')
 console.log(JSON.stringify(await p.evaluate(()=>qa.probe())))
 }
 }
 }finally{await b.close()}
})()
