// Vật liệu dùng chung cho cả làng: mỗi loại tải một lần, mọi mô hình cùng tên vật liệu dùng lại.
import * as T from 'three';

const tai = new T.TextureLoader();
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
