// Vật liệu dùng chung cho cả làng: mỗi loại tải một lần, mọi mô hình cùng tên vật liệu dùng lại.
import * as T from 'three';

const quan = new T.LoadingManager(), tai = new T.TextureLoader(quan);
// Xong khi mọi ảnh dùng chung đã tải (chờ tối đa 15 giây, thiếu ảnh nào thì vẫn mở làng).
export const xongAnh = { then: (xong) => { if (!quan.dangTai) return xong(); let r = () => { r = () => {}; xong(); }; quan.onLoad = () => { quan.dangTai = false; r(); }; setTimeout(() => r(), 15000); } };
quan.onStart = () => { quan.dangTai = true; }; quan.onLoad = () => { quan.dangTai = false; };
export const gio = { value: 0 };
let lech = 4;
export const datNet = (n) => { lech = n; };
const kho = new Map();

// Trang mở từ máy chủ: thư mục gốc có trang-xem/ hay không đều tìm đúng chat-lieu/.
export const GOC = new URL('../', import.meta.url).href; // thư mục chứa lang-mau.html

export function anh(ten, mau) {
  const t = tai.load(`${GOC}chat-lieu/${ten}`);
  t.wrapS = t.wrapT = T.RepeatWrapping;
  t.flipY = false;
  t.anisotropy = lech;
  if (mau) t.colorSpace = T.SRGBColorSpace;
  return t;
}

function gioThoi(m, manh) {
  m.onBeforeCompile = (s) => {
    s.uniforms.gio = gio;
    s.vertexShader = `uniform float gio;\n${s.vertexShader}`.replace('#include <begin_vertex>', `#include <begin_vertex>
      #ifdef USE_INSTANCING
        vec3 goc = instanceMatrix[3].xyz;
      #elif defined(USE_BATCHING)
        vec3 goc = batchingMatrix[3].xyz;
      #else
        vec3 goc = vec3(0.);
      #endif
      float cao = max(0., position.y - ${manh > .03 ? '0.' : '1.2'});
      transformed.xz += ${manh.toFixed(3)} * cao * vec2(sin(gio * 1.3 + goc.x * .7 + position.x * .8 + position.y * .5), cos(gio * 1.1 + goc.z * .6 + position.z * .8));`);
  };
  return m;
}

const TRON = { nhua: [.45, 0], 'da-nguoi': [.58, 0], thep: [.28, .9], kinh: [.06, .2], nuoc: [.05, 0], bien: [.5, 0] };
export function vatLieu(ten) {
  if (kho.has(ten)) return kho.get(ten);
  let m;
  if (ten === 'la') {
    m = gioThoi(new T.MeshLambertMaterial({ color: new T.Color(1.35, 1.35, 1.2), map: anh('la-mau.png', true), alphaTest: .42, vertexColors: true, side: T.FrontSide }), .012);
    m.side = T.DoubleSide;
    m.shadowSide = T.DoubleSide;
    const truoc = m.onBeforeCompile;
    m.onBeforeCompile = (s) => { // mặt sau lá giữ pháp tuyến theo tán, thêm chút sáng xuyên lá
      truoc(s);
      s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', 'vec3 normal = normalize( vNormal );\nvec3 nonPerturbedNormal = normal;').replace('#include <opaque_fragment>', 'outgoingLight += diffuseColor.rgb * diffuseColor.rgb * 1.1 * directLightColorLa;\n#include <opaque_fragment>').replace('void main() {', 'uniform vec3 directLightColorLa;\nvoid main() {');
      s.uniforms.directLightColorLa = xuyenLa;
    };
  } else if (ten === 'la-that') {
    m = laThat({}, .012);
  } else if (ten === 'den') {
    m = new T.MeshStandardMaterial({ color: '#fff', emissive: '#ffdca0', emissiveIntensity: .3, vertexColors: true });
  } else if (TRON[ten]) {
    m = new T.MeshStandardMaterial({ roughness: TRON[ten][0], metalness: TRON[ten][1], vertexColors: true });
  } else {
    const n = anh(`${ten}-nham.jpg`);
    m = new T.MeshStandardMaterial({ map: anh(`${ten}-mau.jpg`, true), normalMap: anh(`${ten}-noi.jpg`), roughnessMap: n, metalnessMap: n, aoMap: n, metalness: ten === 'ton' ? 1 : 0, vertexColors: true });
    if (ten === 'vai') m.side = T.FrontSide;
  }
  m.name = ten;
  kho.set(ten, m);
  return m;
}
// Lá bản chân thực: ảnh lá có gân và sáng tối riêng, mép mịn theo MSAA, đứng xa tán không bị thưa đi, nắng xuyên khi nhìn ngược sáng.
let anhLaThat;
function laThat(d, manhGio) {
  anhLaThat ??= anh('la-that-mau.png', true);
  const m = gioThoi(new T.MeshLambertMaterial({ color: new T.Color(...(d.mau ?? [1.85, 1.6, 1.35])), map: anhLaThat, alphaTest: .4, alphaToCoverage: true, vertexColors: true, side: T.DoubleSide, shadowSide: T.DoubleSide }), manhGio), truoc = m.onBeforeCompile;
  m.onBeforeCompile = (s) => {
    truoc(s);
    Object.assign(s.uniforms, { mauNangLa: xuyenLa, huongNangLa });
    s.fragmentShader = s.fragmentShader.replace('void main() {', 'uniform vec3 mauNangLa, huongNangLa;\nvoid main() {')
      .replace('#include <map_fragment>', `vec4 mauLa = texture2D(map, vMapUv);
      vec2 dl = fwidth(vMapUv) * 2048.;
      mauLa.a *= 1. + .14 * max(0., log2(max(dl.x, dl.y)));
      diffuseColor *= mauLa;`)
      .replace('#include <normal_fragment_begin>', 'vec3 normal = normalize( vNormal );\nvec3 nonPerturbedNormal = normal;')
      .replace('#include <opaque_fragment>', `float nguoc = pow(max(0., dot(normalize(-vViewPosition * mat3(viewMatrix)), huongNangLa)), 3.);
      outgoingLight += diffuseColor.rgb * vec3(1.15, 1.25, .5) * mauNangLa * (.1 + ${d.xuyen ?? '1.1'} * nguoc) * dot(vColor.rgb, vec3(.33));\n#include <opaque_fragment>`);
  };
  return m;
}
export const huongNangLa = { value: new T.Vector3(0, 1, 0) };
export const xuyenLa = { value: new T.Color(1, 1, 1) };
export const moiVatLieu = () => kho.values();

export function coLa(rong) { // bụi cỏ, lúa: vài lá cong
  const p = [], n = [], c = [], i = [];
  const [soLa, cao, day, toa] = rong ? [11, .72, .011, .16] : [9, .2, .007, .13];
  for (let k = 0; k < soLa; k++) {
    const a = k * 2.4, r = Math.sqrt(k / soLa) * toa, x = Math.cos(a) * r, z = Math.sin(a) * r, h = cao * (.65 + .35 * Math.abs(Math.sin(k * 7.1))), o = p.length / 3, nx = -Math.sin(a), nz = Math.cos(a);
    for (const [t, w] of [[0, 1], [.55, .8], [1, 0]]) {
      const u = x + Math.cos(a) * h * .5 * t * t, v = z + Math.sin(a) * h * .5 * t * t;
      for (const e of w ? [-1, 1] : [0]) { p.push(u + nx * e * day * w, h * t * (1 - .15 * t), v + nz * e * day * w); n.push(Math.cos(a) * .25, 1, Math.sin(a) * .25); const s = .45 + .6 * t; c.push(s, s, s); }
    }
    i.push(o, o + 1, o + 3, o, o + 3, o + 2, o + 2, o + 3, o + 4);
  }
  const g = new T.BufferGeometry();
  g.setAttribute('position', new T.Float32BufferAttribute(p, 3)).setAttribute('normal', new T.Float32BufferAttribute(n, 3)).setAttribute('color', new T.Float32BufferAttribute(c, 3)).setIndex(i);
  return g;
}
export const vatLieuCo = () => gioThoi(new T.MeshLambertMaterial({ vertexColors: true, side: T.DoubleSide }), .09);

// Mặt đất: trộn cỏ, đất, bê tông, nhựa, gạch theo hai ảnh mặt nạ vẽ từ mặt bằng.
export function vatLieuDat(matNa, matNa2, rong) {
  const lop = { co: 1.7, dat: 3.1, 'be-tong': 3.3, 'nhua-duong': 4, 'gach-san': 1.5 }, u = { matNa: { value: matNa }, matNa2: { value: matNa2 } };
  const ten = Object.keys(lop);
  ten.forEach((t, i) => { u[`m${i}`] = { value: anh(`${t}-mau.jpg`, true) }; });
  const m = new T.MeshStandardMaterial({ roughness: .94, metalness: 0 });
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('void main() {', 'varying vec3 cho;\nvoid main() {').replace('#include <begin_vertex>', '#include <begin_vertex>\ncho = position;');
    s.fragmentShader = s.fragmentShader.replace('void main() {', `varying vec3 cho;
      uniform sampler2D matNa, matNa2${ten.map((_, i) => `, m${i}`).join('')};
      float sangDat(vec3 c) { return dot(c, vec3(.3, .55, .15)); }
      void main() {`).replace('#include <map_fragment>', `
      vec2 q = cho.xz;
      vec3 c0 = texture2D(m0, q / 1.7).rgb, co2 = texture2D(m1, vec2(q.x * .8 - q.y * .6, q.x * .6 + q.y * .8) / 23.7 + .37).rgb, c1 = texture2D(m1, q / 3.1).rgb;
      vec3 c2 = texture2D(m2, q / 3.3).rgb, c3 = texture2D(m3, q / 4.).rgb, c4 = texture2D(m4, q / 1.5).rgb;
      c0 *= .5 + 2.1 * sangDat(co2) + .25 * sin(q.x * .05) * sin(q.y * .043);
      c1 *= .75 + 1.1 * sangDat(texture2D(m1, q / 17.).rgb);
      float hat = sangDat(texture2D(m1, q / 1.3).rgb) * 2.2 + sangDat(co2) * 1. - .72;
      vec3 k = texture2D(matNa, q / ${rong.toFixed(1)} + .5).rgb, k2 = texture2D(matNa2, q / ${rong.toFixed(1)} + .5).rgb;
      #define TRON(v) smoothstep(.36, .64, v + hat * .42 * (1. - abs(2. * v - 1.)))
      float loang = smoothstep(.55, .95, hat + .35 * sin(q.x * .13 + 1.) * sin(q.y * .11));
      vec3 mauDat = mix(c0, c1, max(TRON(k.r), loang * .55));
      mauDat = mix(mauDat, c2 * .92, TRON(k.g));
      mauDat = mix(mauDat, c4, TRON(k2.r));
      mauDat = mix(mauDat, c3 * 1.15, TRON(k.b));
      mauDat = mix(mauDat, c1 * vec3(.42, .38, .32), k2.b);
      mauDat *= 1. - .62 * k2.g;
      diffuseColor.rgb *= mauDat;`).replace('#include <normal_fragment_maps>', `
      #include <normal_fragment_maps>
      { vec3 px = dFdx(-vViewPosition), py = dFdy(-vViewPosition); float h = sangDat(mauDat) * .05;
        vec3 r1 = cross(py, normal), r2 = cross(normal, px); float d = dot(px, r1);
        vec3 g = sign(d) * (dFdx(h) * r1 + dFdy(h) * r2); normal = normalize(abs(d) * normal - g * smoothstep(40., 8., length(vViewPosition))); }`);
  };
  return m;
}

// ---------- mặt đất và cỏ bản chân thực ----------
const LOP_NEN = ['co', 'dat', 'xi', 'nhua', 'gach', 'ven', 'bun'];
export async function taiNen() { // xếp ảnh các lớp đất vào hai mảng ảnh để chỉ tốn hai chỗ trên card
  const N = 1024, tai1 = async (t) => { const r = await fetch(`${GOC}chat-lieu/${t}.jpg`); if (!r.ok) throw new Error(`thiếu ảnh ${t}`); return createImageBitmap(await r.blob(), { colorSpaceConversion: 'none' }); };
  const c = document.createElement('canvas'); c.width = c.height = N;
  const g = c.getContext('2d', { willReadFrequently: true });
  return Promise.all(['mau', 'noi'].map(async (d) => {
    const hs = await Promise.all(LOP_NEN.map((t) => tai1(`nen-that-${t}-${d}`))), a = new Uint8Array(N * N * 4 * hs.length);
    hs.forEach((h, i) => { g.drawImage(h, 0, 0, N, N); a.set(g.getImageData(0, 0, N, N).data, i * N * N * 4); h.close(); });
    const t = new T.DataArrayTexture(a, N, N, hs.length);
    t.wrapS = t.wrapT = T.RepeatWrapping; t.magFilter = T.LinearFilter; t.minFilter = T.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = lech;
    if (d === 'mau') t.colorSpace = T.SRGBColorSpace;
    t.onUpdate = () => { t.image.data = null; }; // đã lên card thì trả lại bộ nhớ máy
    t.needsUpdate = true;
    return t;
  }));
}
export function vatLieuDatThat([mau, noi], matNa, matNa2, rong) {
  const m = new T.MeshStandardMaterial({ roughness: .95, metalness: 0 });
  m.name = 'nen-that';
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, { matNa: { value: matNa }, matNa2: { value: matNa2 }, nenMau: { value: mau }, nenNoi: { value: noi } });
    s.vertexShader = s.vertexShader.replace('void main() {', 'varying vec3 cho;\nvoid main() {').replace('#include <begin_vertex>', '#include <begin_vertex>\ncho = position;');
    s.fragmentShader = s.fragmentShader.replace('void main() {', `varying vec3 cho;
      uniform sampler2D matNa, matNa2; uniform mediump sampler2DArray nenMau, nenNoi;
      float bam(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
      float may2(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(bam(i), bam(i + vec2(1, 0)), f.x), mix(bam(i + vec2(0, 1)), bam(i + 1.), f.x), f.y); }
      float may4(vec2 p) { return may2(p) * .5 + may2(p * 2.1 + 7.) * .28 + may2(p * 4.3 + 3.) * .15 + may2(p * 9.1) * .07; }
      vec3 tongMau; vec2 tongNoi; float tongW, tongNham;
      // Mỗi lớp lấy hai lần ở hai hướng và cỡ khác nhau, trộn theo mây để không thấy ảnh lặp lại.
      void lop(float i, float w, vec2 q, float co, float nham, float manh, float tron, vec2 dx, vec2 dy) {
        if (w < .004) return;
        vec3 u = vec3(q / co, i); vec4 c = textureGrad(nenMau, u, dx / co, dy / co); vec3 n = textureGrad(nenNoi, u, dx / co, dy / co).rgb;
        if (tron > .01) {
          mat2 x = mat2(.8, .6, -.6, .8); float co2 = co * 1.37; vec3 v = vec3(x * q / co2 + .37, i);
          vec4 d = textureGrad(nenMau, v, x * dx / co2, x * dy / co2); vec3 e = textureGrad(nenNoi, v, x * dx / co2, x * dy / co2).rgb;
          e.xy = (e.xy * 2. - 1.) * x * .5 + .5;
          float k = smoothstep(.42, .58, may4(q * .33 + i * 5.) + (e.b - n.b) * .12) * tron; c = mix(c, d, k); n = mix(n, e, k);
        }
        float ww = w * w * (.15 + n.b); // chỗ lồi của lớp nào thì lớp đó nổi lên
        tongMau += c.rgb * ww; tongNoi += (n.xy * 2. - 1.) * manh * ww; tongNham += (nham - .12 * n.b) * ww; tongW += ww;
      }
      void main() {`).replace('#include <map_fragment>', `
      vec2 q = cho.xz, dx = dFdx(q), dy = dFdy(q);
      float m1 = may4(q * .21), m2_ = may4(q * .9 + 11.), m3 = may4(q * .045 + 3.);
      vec2 rung = (vec2(may4(q * 1.7), may4(q * 1.7 + 9.)) - .5) * .5; // mép đường, mép sân không thẳng băng
      vec3 k = texture2D(matNa, (q + rung) / ${rong.toFixed(1)} + .5).rgb, k2 = texture2D(matNa2, q / ${rong.toFixed(1)} + .5).rgb;
      float nhua = smoothstep(.4, .6, k.b + (m2_ - .5) * .3), xi = smoothstep(.4, .6, k.g + (m2_ - .5) * .25) * (1. - nhua), gach = smoothstep(.45, .55, k2.r);
      float cung = max(max(nhua, xi), gach);
      float dat = smoothstep(.3, .72, k.r + (m2_ - .5) * .7), trui = smoothstep(.6, .74, m1 + (m2_ - .5) * .35); // vạt cỏ chết lộ đất
      float ven = max(smoothstep(.12, .36, k.r + (m2_ - .5) * .4) * (1. - smoothstep(.45, .85, k.r + (m1 - .5) * .6)), trui * .8);
      float bun = smoothstep(.25, .7, k2.b), chan = k2.g;
      dat = max(dat, chan * .8);
      tongMau = vec3(0.); tongNoi = vec2(0.); tongW = 1e-4; tongNham = 0.;
      float mem = (1. - cung) * (1. - bun);
      lop(0., mem * (1. - dat) * (1. - ven * .85), q, 2.2, .98, 1., 1., dx, dy);
      lop(1., mem * dat * (1. - ven * .5), q, 2.6, .97, .9, 1., dx, dy);
      lop(5., mem * ven, q, 2.4, .97, 1., 1., dx, dy);
      lop(2., xi * (1. - gach), q, 3., .9, .8, .85, dx, dy);
      lop(3., nhua * (1. - gach), q, 3.6, .9, .8, .7, dx, dy);
      lop(4., gach, q, 2.08, .72, .8, 0., dx, dy);
      lop(6., bun * (1. - cung), q, 2.8, .7, 1.1, 1., dx, dy);
      vec3 mauDat = tongMau / tongW; vec2 noiDat = tongNoi / tongW; float nhamDat = tongNham / tongW;
      mauDat *= mix(1., .72 + .56 * m3, .8) * mix(1., .8 + .4 * m1, .7);
      mauDat = mix(mauDat, mauDat * vec3(1.12, 1.0, .74), (1. - cung) * (1. - dat) * smoothstep(.45, .7, m3)); // vạt cỏ úa
      mauDat *= 1. - .22 * cung * smoothstep(.5, .75, m1); // vết bẩn loang trên sân
      mauDat = mix(mauDat, mauDat * vec3(.78, .66, .5), cung * smoothstep(.25, .5, k.r) * (1. - max(k.g, k.b)) * .8);
      mauDat *= 1. - .5 * chan;
      diffuseColor.rgb *= mauDat;`).replace('#include <roughnessmap_fragment>', 'float roughnessFactor = clamp(nhamDat, .3, 1.);').replace('#include <normal_fragment_maps>', `
      { float gan = smoothstep(70., 12., length(vViewPosition));
        vec3 phang = normalize(vec3(noiDat.x, 0., -noiDat.y) * .9 * gan + inverseTransformDirection(normal, viewMatrix)); normal = normalize((viewMatrix * vec4(phang, 0.)).xyz); }`);
  };
  return m;
}
export function coThat(lua) { // một khóm: ba tấm ảnh cỏ đan nhau, pháp tuyến hướng lên cho hợp với mặt đất
  const p = [], n = [], c = [], u = [], i = [], w = lua ? .3 : .3, h = lua ? .78 : .36, e = .004;
  for (let k = 0; k < 3; k++) {
    const a = k * Math.PI / 3 + .3, x = Math.cos(a) * w, z = Math.sin(a) * w, nx = -Math.sin(a), nz = Math.cos(a), o = k * 4;
    for (const [s, t] of [[-1, 0], [1, 0], [-1, 1], [1, 1]]) {
      p.push(s * x + nx * (.04 + t * .1), t * h - .015, s * z + nz * (.04 + t * .1)); n.push(nx * .25 * t, 1, nz * .25 * t);
      const v = t ? 1.05 : .72; c.push(v, v, v); u.push(.75 + e + (.25 - 2 * e) * (s + 1) / 2, t ? .75 + e : 1 - e);
    }
    i.push(o, o + 1, o + 3, o, o + 3, o + 2);
  }
  return new T.BufferGeometry().setAttribute('position', new T.Float32BufferAttribute(p, 3)).setAttribute('normal', new T.Float32BufferAttribute(n, 3)).setAttribute('color', new T.Float32BufferAttribute(c, 3)).setAttribute('uv', new T.Float32BufferAttribute(u, 2)).setIndex(i);
}
export const vatLieuCoThat = () => laThat({ xuyen: '.5', mau: [1, 1, 1] }, .09);
