global.window={};require('../trang-xem/tham-quan/list.js')
let count=0
for(let a of window.rows){
for(let [i,rs] of a.walls.entries()){
 for(let j=0;j<a.bays;j++){
 count++
 let x=a.entry+(j-Math.floor((a.bays-1)/2))*a.w/a.bays
 let hits=rs.filter(([l,m,n,p])=>x>l-.235&&x<n+.235&&p> -a.d/2+(i?.485:-4.14)&&m< -a.d/2+1.1)
 if(hits.length)console.log(a.name,i,j,hits.slice(0,2))
 }
}}
console.log(count)
