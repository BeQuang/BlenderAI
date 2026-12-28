const {chromium}=require('playwright-core'),assert=require('assert/strict'),{pathToFileURL}=require('url')
;(async()=>{
const browser=await chromium.launch({channel:'msedge'})
try{
for(const [width,height,touch] of [[360,740,true],[812,375,true],[320,568,true],[950,600,false],[1366,768,false]]){
 const page=await browser.newPage({viewport:{width,height},hasTouch:touch,offline:true})
 page.setDefaultTimeout(5000)
 await page.goto(pathToFileURL(process.cwd()+'/trang-xem/tham-quan/index.html').href)
 await page.waitForSelector('text=Trước cửa')
 await page.keyboard.press('q')
 const heights=await page.evaluate(()=>['header','footer'].map(t=>document.querySelector(t).offsetHeight))
 console.log(width,heights)
 if(process.argv.includes('--before')){await page.close();continue}
 if(touch){
  assert(heights[0]<=60&&heights[1]<=60)
  await page.tap('#options')
  await page.selectOption('#floor','1')
  await page.tap('#lamp')
  await page.tap('#showMap')
  await page.waitForSelector('#map')
  await page.tap('#hideMap')
  await page.tap('#options')
  await page.tap('#reset')
  await page.waitForSelector('text=Trước cửa')
  await page.tap('#go')
  await page.waitForSelector('text=Bên trong')
  await page.tap('#options')
  await page.keyboard.press('Escape')
  assert.equal(await page.getAttribute('#options','aria-expanded'),'false')
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width)
  if(width===360||height===375)await page.screenshot({path:'.tour-tools/hud-'+width+'.png'})
 }else{
  const map=await page.locator('aside').boundingBox(),bar=await page.locator('footer').boundingBox()
  assert(bar.x+bar.width<map.x)
 }
 await page.close()
}
}finally{await browser.close()}
})()
