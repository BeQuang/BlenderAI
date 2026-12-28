// Ánh sáng của Làng mẫu, thêm ba thứ mà three.js không có sẵn:
//  1. Khối "thấy trời": lúc mở làng, đo xem mỗi chỗ thấy được bao nhiêu bầu trời, để gầm mái, trong nhà, dưới tán cây tối đi đúng mức.
//  2. Bóng nắng xa: một ảnh bóng lớn vẽ một lần cho cả làng, nên nhà ở xa cũng có bóng.
//  3. Bước cuối trên ảnh: bóng khe nhỏ, quầng sáng nhẹ, chỉnh màu.
import * as T from 'three';

const GOC_O = new T.Vector3(-128, -.4, -106), CO_O = new T.Vector3(256, 12, 216), SO_O = [512, 16, 432]; // vùng đo: góc, cỡ (m), số ô x, y, z
const chung = {
  oTroi: { value: null }, coTroi: { value: 0 }, gocO: { value: GOC_O }, coO: { value: CO_O },
  bongXaAnh: { value: null }, bongXaMa: { value: new T.Matrix4() }, coBongXa: { value: 0 },
  huongNangTg: { value: new T.Vector3(0, 1, 0) }, mauHat: { value: new T.Color('#e0c9a0') }, mauQuangNang: { value: new T.Color(0, 0, 0) },
};

const KHAI = `
uniform highp sampler3D oTroi; uniform float coTroi; uniform vec3 gocO, coO, mauHat;
uniform highp sampler2DShadow bongXaAnh; uniform mat4 bongXaMa; uniform float coBongXa;
uniform vec3 huongNangTg, mauQuangNang;
vec3 viTriTg() { return cameraPosition - vViewPosition * mat3(viewMatrix); }
float thayTroi(vec3 p, vec3 n) {
  vec3 q = (p + n * .62 - gocO) / coO; q.y = max(q.y, .04);
  if (q.x < 0. || q.x > 1. || q.z < 0. || q.z > 1. || q.y > 1.) return 1.;
  return clamp(texture(oTroi, q.xzy).r / (.62 + .34 * max(n.y, 0.)), 0., 1.);
}
#ifdef USE_SHADOWMAP
#if NUM_DIR_LIGHT_SHADOWS > 0
float bongXa(vec4 gan, vec3 n) {
  vec3 g = abs(gan.xyz / gan.w * 2. - 1.); float ngoai = smoothstep(.86, .98, max(g.x, g.y));
  if (coBongXa < .5 || ngoai <= 0.) return 1.;
  vec4 c = bongXaMa * vec4(viTriTg() + n * .12, 1.); vec2 h = vec2(1. / 4096., -1. / 4096.) * .75; c.z -= .0006;
  if (c.x < 0. || c.x > 1. || c.y < 0. || c.y > 1.) return 1.;
  float b = .25 * (texture(bongXaAnh, c.xyz + vec3(h.xx, 0.)) + texture(bongXaAnh, c.xyz + vec3(h.xy, 0.)) + texture(bongXaAnh, c.xyz + vec3(h.yx, 0.)) + texture(bongXaAnh, c.xyz + vec3(h.yy, 0.)));
  return mix(1., b, ngoai);
}
#endif
#endif
void main() {`;
const NEN = `
#include <aomap_fragment>
{ vec3 nTg = normalize(normal * mat3(viewMatrix)); float tr = mix(1., thayTroi(viTriTg(), nTg), coTroi);
  float kin = .16 + .84 * pow(tr, 1.1);
  vec3 hat = mauHat * (1. - tr) * (.12 + tr) * .8; // sáng hắt từ sân, tường ở chỗ nửa kín
  reflectedLight.indirectDiffuse *= kin + hat; reflectedLight.indirectSpecular *= kin * kin; }`;
const SUONG = T.ShaderChunk.fog_fragment.replace('gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );', `
  float veNang = max(dot(normalize(-vViewPosition * mat3(viewMatrix)), huongNangTg), 0.);
  gl_FragColor.rgb = mix(gl_FragColor.rgb, fogColor + mauQuangNang * pow(veNang, 6.), fogFactor);`);
const DEN = (() => {
  const c = T.ShaderChunk.lights_fragment_begin, i = c.indexOf('getShadow( directionalShadowMap'), j = c.indexOf(';', i) + 1;
  if (i < 0) { console.warn('Không gắn được bóng xa: three.js đã đổi'); return c; }
  return `${c.slice(0, j)}\n directLight.color *= bongXa( vDirectionalShadowCoord[ i ], normalize(normal * mat3(viewMatrix)) );${c.slice(j)}`;
})();

const daGan = new WeakSet();
export function ganVatLieu(goc) { // chèn phần sáng vào mọi vật liệu có nhận đèn
  goc.traverse((h) => { for (const m of [h.material].flat()) {
    if (!m || daGan.has(m) || !(m.isMeshStandardMaterial || m.isMeshLambertMaterial)) continue;
    daGan.add(m);
    const truoc = m.onBeforeCompile, thuong = truoc === T.Material.prototype.onBeforeCompile, dauNguoi = h.isSkinnedMesh && !(m.alphaTest > 0) && !m.transparent, khoa = thuong ? (dauNguoi ? 'sang-nguoi' : 'sang') : `${m.name}|${m.uuid.slice(0, 8)}`; // vật liệu thường dùng chung chương trình tô, đỡ phải dịch lại
    m.onBeforeCompile = (s, v) => {
      truoc.call(m, s, v);
      Object.assign(s.uniforms, chung);
      s.fragmentShader = s.fragmentShader.replace('void main() {', KHAI).replace('#include <aomap_fragment>', NEN).replace('#include <lights_fragment_begin>', DEN).replace('#include <fog_fragment>', dauNguoi ? `${SUONG}\ngl_FragColor.a = .5;` : SUONG); // đánh dấu người cho bước cuối
    };
    m.customProgramCacheKey = () => khoa;
    m.needsUpdate = true;
  } });
}

// Vẽ riêng độ sâu của nhà, cây, đồ vật đứng yên. Người và cỏ không tính.
function veSau(ve, canh, tinh, may, dich) {
  const an = [], cu = new Map();
  for (const h of canh.children) if (h.visible && !tinh.has(h)) { h.visible = false; an.push(h); }
  for (const h of tinh) { cu.set(h, h.material); h.material = /^la/.test(h.material.name) ? (veSau[h.material.name] ??= new T.MeshDepthMaterial({ map: h.material.map, alphaTest: .42, side: T.DoubleSide })) : (veSau.dac ??= new T.MeshDepthMaterial({ side: T.DoubleSide })); }
  const nen = canh.background, suong = canh.fog, tuDong = ve.shadowMap.autoUpdate, canBong = ve.shadowMap.needsUpdate;
  canh.background = canh.fog = null; ve.shadowMap.autoUpdate = ve.shadowMap.needsUpdate = false;
  ve.setRenderTarget(dich); ve.clear(); ve.render(canh, may);
  canh.background = nen; canh.fog = suong; ve.shadowMap.autoUpdate = tuDong; ve.shadowMap.needsUpdate = canBong;
  for (const [h, m] of cu) h.material = m;
  for (const h of an) h.visible = true;
}
function mayTu(huong, r, giua) { // máy chiếu song song nhìn xuống làng từ hướng cho trước
  const m = new T.OrthographicCamera(-r, r, r, -r, 1, 420);
  if (Math.abs(huong.y) > .99) m.up.set(0, 0, 1);
  m.position.copy(giua).addScaledVector(huong, 210); m.lookAt(giua); m.updateMatrixWorld(); m.updateProjectionMatrix();
  return m;
}
const sau = (n, soSanh) => { const d = new T.DepthTexture(n, n, T.UnsignedIntType); if (soSanh) { d.compareFunction = T.LessEqualCompare; d.minFilter = d.magFilter = T.LinearFilter; } return new T.WebGLRenderTarget(n, n, { depthTexture: d, format: T.RedFormat, generateMipmaps: false }); };
const VE = new T.Matrix4().set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1);
const GIUA = new T.Vector3(0, 2, 2);
const tamVe = new T.Mesh(new T.PlaneGeometry(2, 2)), mayVe = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1), canhVe = new T.Scene(); tamVe.frustumCulled = false; canhVe.add(tamVe);
const VS = 'varying vec2 uvn; void main() { uvn = uv; gl_Position = vec4(position.xy, 0., 1.); }';
function veTam(ve, vl, dich, lop = 0) { tamVe.material = vl; ve.setRenderTarget(dich, lop); ve.render(canhVe, mayVe); }

export function doTroi(ve, canh, tinh) {
  const N = 51, d = sau(1280), k = new T.WebGL3DRenderTarget(SO_O[0], SO_O[2], SO_O[1], { format: T.RedFormat, type: T.UnsignedByteType, depthBuffer: false, minFilter: T.LinearFilter, magFilter: T.LinearFilter });
  k.texture.wrapS = k.texture.wrapT = k.texture.wrapR = T.ClampToEdgeWrapping;
  const vl = new T.ShaderMaterial({ vertexShader: VS, transparent: true, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneFactor, depthTest: false, depthWrite: false,
    uniforms: { sauAnh: { value: d.depthTexture }, ma: { value: new T.Matrix4() }, gocO: { value: GOC_O }, coO: { value: CO_O }, lop: { value: 0 }, phan: { value: Math.round(255 / N) / 255 } },
    fragmentShader: `varying vec2 uvn; uniform sampler2D sauAnh; uniform mat4 ma; uniform vec3 gocO, coO; uniform float lop, phan;
      void main() { vec3 p = gocO + coO * vec3(uvn.x, lop, uvn.y); vec4 q = ma * vec4(p, 1.); gl_FragColor = vec4(q.z - .0006 <= texture2D(sauAnh, q.xy).r ? phan : 0.); }` });
  const tuXoa = ve.autoClear, mauXoa = ve.getClearColor(new T.Color()), aXoa = ve.getClearAlpha(); ve.autoClear = false; ve.setClearColor(0, 0);
  for (let l = 0; l < SO_O[1]; l++) { ve.setRenderTarget(k, l); ve.clear(); }
  const h = new T.Vector3();
  for (let i = 0; i < N; i++) { // rải đều nửa vòm trời, bỏ dải sát chân trời
    const y = .12 + .88 * (i + .5) / N, a = i * 2.39996, r = Math.sqrt(1 - y * y); h.set(Math.cos(a) * r, y, Math.sin(a) * r);
    const m = mayTu(h, 172, GIUA); veSau(ve, canh, tinh, m, d);
    vl.uniforms.ma.value.copy(VE).multiply(m.projectionMatrix).multiply(m.matrixWorldInverse);
    for (let l = 0; l < SO_O[1]; l++) { vl.uniforms.lop.value = (l + .5) / SO_O[1]; veTam(ve, vl, k, l); }
  }
  ve.setRenderTarget(null); ve.autoClear = tuXoa; ve.setClearColor(mauXoa, aXoa); d.depthTexture.dispose(); d.dispose(); vl.dispose();
  chung.oTroi.value = k.texture; chung.coTroi.value = 1;
  // giữ lớp cao 1,6 m trong bộ nhớ thường, để mắt quen dần khi vào chỗ tối
  const phang = new T.WebGLRenderTarget(SO_O[0], SO_O[2], { depthBuffer: false }), chep = new T.ShaderMaterial({ vertexShader: VS, depthTest: false, uniforms: { k: { value: k.texture } }, fragmentShader: 'varying vec2 uvn; uniform highp sampler3D k; void main() { gl_FragColor = vec4(texture(k, vec3(uvn, .165)).r); }' });
  veTam(ve, chep, phang); oSo = new Uint8Array(SO_O[0] * SO_O[2] * 4); ve.readRenderTargetPixels(phang, 0, 0, SO_O[0], SO_O[2], oSo); ve.setRenderTarget(null); phang.dispose(); chep.dispose();
}
let oSo;
export function thayTroi(x, z) { if (!oSo) return 1; const i = Math.floor((x - GOC_O.x) / CO_O.x * SO_O[0]), j = Math.floor((z - GOC_O.z) / CO_O.z * SO_O[2]); return i < 0 || j < 0 || i >= SO_O[0] || j >= SO_O[2] ? 1 : oSo[(j * SO_O[0] + i) * 4] / 255; }

let anhXa;
export function doNang(ve, canh, tinh, huong, d) {
  anhXa ??= sau(4096, true);
  const m = mayTu(huong, 150, GIUA); veSau(ve, canh, tinh, m, anhXa); ve.setRenderTarget(null);
  chung.bongXaMa.value.copy(VE).multiply(m.projectionMatrix).multiply(m.matrixWorldInverse);
  chung.bongXaAnh.value = anhXa.depthTexture; chung.coBongXa.value = 1;
  chung.huongNangTg.value.copy(huong); chung.mauHat.value.set(d.hat); chung.mauQuangNang.value.set(d.nang).multiplyScalar(d.quang);
}

// ---------- bước cuối trên ảnh ----------
export class HauKy {
  constructor(ve) {
    this.ve = ve; this.co = new T.Vector2();
    const vl = (u, f) => new T.ShaderMaterial({ vertexShader: VS, uniforms: u, fragmentShader: `varying vec2 uvn;\n${f}`, depthTest: false, depthWrite: false });
    const v = (x = null) => ({ value: x });
    this.khe = vl({ sau: v(), chieu: v(new T.Matrix4()), nguoc: v(new T.Matrix4()), diem: v(new T.Vector2()) }, `
      uniform highp sampler2D sau; uniform mat4 chieu, nguoc; uniform vec2 diem;
      vec3 vt(vec2 u) { vec4 p = nguoc * vec4(vec3(u, textureLod(sau, u, 0.).r) * 2. - 1., 1.); return p.xyz / p.w; }
      void main() {
        float d = texture2D(sau, uvn).r; if (d >= .99999) { gl_FragColor = vec4(1.); return; }
        vec3 p = vt(uvn), r = vt(uvn + vec2(diem.x, 0.)), l = vt(uvn - vec2(diem.x, 0.)), t = vt(uvn + vec2(0., diem.y)), b = vt(uvn - vec2(0., diem.y));
        vec3 dx = abs(r.z - p.z) < abs(l.z - p.z) ? r - p : p - l, dy = abs(t.z - p.z) < abs(b.z - p.z) ? t - p : p - b, n = normalize(cross(dx, dy));
        float R = clamp(.42 + .012 * -p.z, .42, 1.1), cung = R * chieu[1][1] * .5 / -p.z, xoay = 6.2832 * fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715)))), s = 0.;
        cung = min(cung, .16); float ti = diem.x / diem.y;
        for (int i = 0; i < 12; i++) { float k = (float(i) + .5) / 12., a = xoay + float(i) * 2.39996; vec3 q = vt(uvn + vec2(cos(a) * ti, sin(a)) * cung * sqrt(k)) - p; float e = dot(q, q); s += max(0., dot(q, n) - .012 * -p.z * .25 - .006) / (e + .012) * smoothstep(R * R, 0., e) * .5; }
        s *= mix(.22, 1., smoothstep(.6, 4., -p.z)); // nhìn sát mặt người: giảm, nếu không da bị vệt sọc
        gl_FragColor = vec4(clamp(1. - s * R * .62, 0., 1.), -p.z, 0., 1.);
      }`);
    this.loc = vl({ anh: v(), diem: v(new T.Vector2()) }, `uniform sampler2D anh; uniform vec2 diem;
      void main() { vec3 c = vec3(0.); for (int x = -1; x <= 1; x += 2) for (int y = -1; y <= 1; y += 2) c += min(texture2D(anh, uvn + vec2(x, y) * diem).rgb, vec3(12.)); c *= .25; float l = max(c.r, max(c.g, c.b)); gl_FragColor = vec4(c * smoothstep(1.1, 3., l), 1.); }`);
    this.mo = vl({ anh: v(), diem: v(new T.Vector2()) }, `uniform sampler2D anh; uniform vec2 diem;
      void main() { vec3 c = texture2D(anh, uvn).rgb * .227; c += (texture2D(anh, uvn + diem * 1.385).rgb + texture2D(anh, uvn - diem * 1.385).rgb) * .316; c += (texture2D(anh, uvn + diem * 3.231).rgb + texture2D(anh, uvn - diem * 3.231).rgb) * .0703; gl_FragColor = vec4(c, 1.); }`);
    this.cuoi = vl({ anh: v(), khe: v(), quang: v(), diem: v(new T.Vector2()), dem: v(0), sau: v(), nguoc: v(new T.Matrix4()) }, `
      uniform sampler2D anh, khe, quang; uniform highp sampler2D sau; uniform mat4 nguoc; uniform vec2 diem; uniform float dem;
      void main() {
        vec4 c4 = texture2D(anh, uvn); vec3 c = c4.rgb; vec4 v4 = nguoc * vec4(0., 0., texture2D(sau, uvn).r * 2. - 1., 1.); float z = -v4.z / v4.w;
        float a = 0., w = 0.; for (int x = 0; x < 4; x++) for (int y = 0; y < 4; y++) { vec2 k = textureLod(khe, uvn + (vec2(x, y) - 1.5) * diem, 0.).rg; float g = 1. / (.02 + abs(k.g - z) / max(z, .1)); a += k.r * g; w += g; }
        a = mix(a / w, 1., smoothstep(45., 90., z)); a = mix(a, 1., .45 * smoothstep(.5, 2.2, dot(c, vec3(.3, .6, .1))));
        a = mix(a, 1., .68 * clamp(2. - 2. * c4.a, 0., 1.)); // người: hai chân, tay sát thân che nhau quá tay thành vệt đen
        c *= mix(vec3(a), vec3(1.), (1. - a) * vec3(.16, .08, .03));
        c += texture2D(quang, uvn).rgb * .1;
        gl_FragColor = vec4(c, 1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        vec3 s = gl_FragColor.rgb; float l = dot(s, vec3(.2126, .7152, .0722));
        s = mix(vec3(l), s, .92); s = mix(s, s * s * (3. - 2. * s), .22 * (1. - dem));
        vec2 e = uvn - .5; s *= 1. - .3 * dot(e, e);
        s += (fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715)))) - .5) / 255.;
        gl_FragColor.rgb = s;
      }`);
    this.cuoi.toneMapped = true;
  }
  datCo() {
    const { x: w, y: h } = this.ve.getDrawingBufferSize(this.co);
    if (this.anh?.width === w && this.anh.height === h && this.anh.samples === (this.mau ?? 4)) return;
    this.bo();
    const d = new T.DepthTexture(w, h, T.UnsignedIntType), t = (a, b, o) => new T.WebGLRenderTarget(Math.max(1, a >> 0), Math.max(1, b >> 0), { type: T.HalfFloatType, depthBuffer: false, ...o });
    this.anh = t(w, h, { depthBuffer: true, depthTexture: d, samples: this.mau ?? 4 });
    this.aKhe = t(w / 2, h / 2, { format: T.RGFormat, minFilter: T.NearestFilter, magFilter: T.NearestFilter });
    this.q1 = t(w / 4, h / 4); this.q2 = t(w / 4, h / 4);
  }
  bo() { for (const k of ['anh', 'aKhe', 'q1', 'q2']) { this[k]?.depthTexture?.dispose(); this[k]?.dispose(); this[k] = null; } }
  ve1(canh, may, dem) {
    const { ve } = this; this.datCo();
    const bong = [ve.shadowMap.autoUpdate]; ve.setRenderTarget(this.anh); ve.render(canh, may); this.soLieu = { ...ve.info.render };
    ve.shadowMap.autoUpdate = false;
    let u = this.khe.uniforms; u.sau.value = this.anh.depthTexture; u.chieu.value.copy(may.projectionMatrix); u.nguoc.value.copy(may.projectionMatrixInverse); u.diem.value.set(1 / this.aKhe.width, 1 / this.aKhe.height); veTam(ve, this.khe, this.aKhe);
    u = this.loc.uniforms; u.anh.value = this.anh.texture; u.diem.value.set(1 / this.anh.width, 1 / this.anh.height); veTam(ve, this.loc, this.q1);
    u = this.mo.uniforms;
    for (const r of [1, 2.6]) { u.anh.value = this.q1.texture; u.diem.value.set(r / this.q1.width, 0); veTam(ve, this.mo, this.q2); u.anh.value = this.q2.texture; u.diem.value.set(0, r / this.q1.height); veTam(ve, this.mo, this.q1); }
    u = this.cuoi.uniforms; u.anh.value = this.anh.texture; u.khe.value = this.aKhe.texture; u.quang.value = this.q1.texture; u.sau.value = this.anh.depthTexture; u.nguoc.value.copy(may.projectionMatrixInverse); u.diem.value.set(1 / this.aKhe.width, 1 / this.aKhe.height); u.dem.value = dem ? 1 : 0; veTam(ve, this.cuoi, null);
    ve.shadowMap.autoUpdate = bong[0];
  }
}
