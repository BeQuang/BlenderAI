// World-space grain keeps the surface continuous across tile boundaries.
const waterTime={value:0},seen=new Set();
model.traverse(o=>{
 if(!o.isMesh)return;
 for(const mat of [o.material].flat()){
  if(seen.has(mat))continue;
  seen.add(mat);
  const water=/^(water|426b63|486e6a|3a625e|54756a)$/.test(mat.name);
  if(!water&&!/^(land|local|main|trail|artery|Đất sân|cfb48f)$/.test(mat.name))continue;
  mat.customProgramCacheKey=()=>water?'river':'soil';
  mat.onBeforeCompile=s=>{
   s.uniforms.timeCL=waterTime;
   s.vertexShader='varying vec3 posCL;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nposCL=(modelMatrix*vec4(transformed,1.)).xyz;');
   s.fragmentShader=`varying vec3 posCL;
    uniform float timeCL;
    float rndCL(vec2 p){vec3 q=fract(p.xyx*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
    float grainCL(vec2 p){vec2 i=floor(p),u=fract(p);u=u*u*(3.-2.*u);
     return mix(mix(rndCL(i),rndCL(i+vec2(1,0)),u.x),mix(rndCL(i+vec2(0,1)),rndCL(i+1.),u.x),u.y);}
   `+s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n'+(water?`
    vec2 uvCL=posCL.xz*vec2(6.,.95);
    float rCL=grainCL(uvCL+timeCL*.62)*.56+grainCL(uvCL*2.3-timeCL*.7)*.44;
    diffuseColor.rgb*=.72+.53*rCL;
    diffuseColor.rgb+=vec3(.24,.32,.36)*(smoothstep(.69,.93,rCL)+.5*pow(1.-abs(normalize(cameraPosition-posCL).y),5.));
   `:`
    vec2 uvCL=posCL.xz;
    diffuseColor.rgb*=.72+.26*grainCL(uvCL*.34)+.17*grainCL(uvCL*2.)+.13*grainCL(uvCL*30.);
   `));
  };
 }
});
const sky=new T.Mesh(new T.SphereGeometry(300,32,16),new T.ShaderMaterial({
 side:T.BackSide,depthWrite:false,
 vertexShader:'varying vec3 dir;void main(){dir=position;gl_Position=projectionMatrix*viewMatrix*vec4(cameraPosition+position,1.);}',
 fragmentShader:`varying vec3 dir;void main(){vec3 v=normalize(dir);
 gl_FragColor=vec4(mix(vec3(.584,.784,.855),vec3(.118,.447,.83),smoothstep(0.,.52,v.y)),1.);
 #include <colorspace_fragment>
 }`
}));
sky.frustumCulled=false;sky.renderOrder=-10;scene.add(sky);
