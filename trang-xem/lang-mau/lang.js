import * as T from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { docDXT } from './anh-nen.js';
import { Sky } from 'three/addons/objects/Sky.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import * as SK from 'three/addons/utils/SkeletonUtils.js';
import { AO, BIEN, DAN, DO, DUONG, HANG_RAO, KENH, NOI, RUONG, SAN, VAI, VIA_HE } from './mat-bang.js';
import { HauKy, doNang, doTroi, ganVatLieu, thayTroi } from './anh-sang.js';
import { GOC, anh, xongAnh, coLa, coThat, datNet, gio, huongNangLa, moiVatLieu, taiNen, vatLieu, vatLieuCo, vatLieuCoThat, vatLieuDat, vatLieuDatThat, xuyenLa } from './vat-lieu.js';

const $ = (s) => document.querySelector(s), RAD = Math.PI / 180, RONG = 320;
const so = (n) => { const x = Math.sin(n * 127.1) * 43758.5453; return x - Math.floor(x); };
const kep = (v, a, b) => Math.min(b, Math.max(a, v));

const canvas = $('#c'), ve = new T.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
ve.toneMapping = T.ACESFilmicToneMapping;
ve.shadowMap.enabled = true;
ve.shadowMap.type = T.PCFShadowMap;
datNet(Math.min(8, ve.capabilities.getMaxAnisotropy()));
// Mở lang-mau.html?sang-cu để so với cách chiếu sáng trước đây.
const SANG_MOI = !new URLSearchParams(location.search).has('sang-cu'), hau = SANG_MOI ? new HauKy(ve) : null, tinh = new Set();
const canh = new T.Scene(), may = new T.PerspectiveCamera(58, 1, .12, 900);
canh.fog = new T.Fog('#c5d2d8', 70, 330);

// ---------- trời và nắng ----------
const troi = new Sky(), nang = new T.DirectionalLight(), vom = new T.HemisphereLight();
troi.scale.setScalar(800); troi.renderOrder = 9;
nang.castShadow = true;
nang.shadow.normalBias = .035;
nang.shadow.bias = -.0002;
canh.add(troi, nang, nang.target, vom);
const denDem = Array.from({ length: 5 }, () => { const d = new T.PointLight('#ffc987', 0, 17, 1.6); canh.add(d); return d; });
const pm = new T.PMREMGenerator(ve), canhTroi = new T.Scene();
let huongNang = new T.Vector3(), moiTruong, gioNay = 'sang';
const GIO = {
  sang: { cao: 38, huong: 48, nang: '#ffedcf', manh: 4.4, vom: ['#d8dfe6', '#8a7755', .5], mt: .2, suong: ['#c9d3d4', 80, 340], phoi: .8, ray: 1.1, duc: .004, la: 1.1 },
  chieu: { cao: 14, huong: -62, nang: '#ffb06a', manh: 4.6, vom: ['#c3bccb', '#7d5c3e', .55], mt: .28, suong: ['#d9b994', 55, 300], phoi: .8, ray: 2.2, duc: .008, la: 1.4 },
  dem: { cao: 34, huong: 60, nang: '#8fa9d8', manh: .55, vom: ['#3d4f78', '#1c1a1c', .55], mt: .12, suong: ['#101a2c', 35, 230], phoi: 1.05, ray: 1, duc: .004, la: .25 },
};
if (SANG_MOI) {
  Object.assign(GIO.sang, { cao: 34, huong: 52, nang: '#ffe3b8', manh: 4.3, vom: ['#cfdcec', '#8f7a58', .75], mt: .42, suong: ['#c3d0d6', 60, 420], phoi: .68, hat: '#e6c89a', quang: .16 });
  Object.assign(GIO.chieu, { nang: '#ff9d54', cao: 15, manh: 4.6, vom: ['#c3c8e0', '#8d6c4c', 1.1], mt: .7, suong: ['#d9bf9f', 60, 420], phoi: .84, hat: '#f0b480', quang: .4 });
  Object.assign(GIO.dem, { vom: ['#4a5f90', '#1c1a1c', .6], mt: .2, phoi: 1.1, hat: '#554433', quang: 0 });
}
const datMauCayXa = (d, dem) => { for (const h of cayXa) h.material.color.set(d.nang).multiplyScalar(dem ? .05 : 1.05); };
function datGio(g) {
  const d = GIO[gioNay = g], dem = g === 'dem', u = troi.material.uniforms;
  huongNang.setFromSphericalCoords(1, (90 - d.cao) * RAD, d.huong * RAD);
  nang.color.set(d.nang); nang.intensity = d.manh;
  vom.color.set(d.vom[0]); vom.groundColor.set(d.vom[1]); vom.intensity = d.vom[2];
  Object.assign(canh.fog, { near: d.suong[1], far: d.suong[2] }); canh.fog.color.set(d.suong[0]);
  u.sunPosition.value.copy(huongNang); u.rayleigh.value = d.ray; u.mieCoefficient.value = d.duc; u.cloudCoverage.value = .42; u.cloudDensity.value = .45;
  u.showSunDisc.value = 0;
  troi.visible = !dem;
  canh.background = dem ? canh.fog.color : null;
  ve.toneMappingExposure = d.phoi;
  moiTruong?.dispose();
  canhTroi.background = dem ? new T.Color('#1a2742') : null;
  if (!dem) canhTroi.add(troi);
  moiTruong = pm.fromScene(canhTroi, 0, .1, 1000);
  canh.add(troi);
  canh.environment = moiTruong.texture;
  canh.environmentIntensity = d.mt;
  xuyenLa.value.set(d.nang).multiplyScalar(d.la); huongNangLa.value.copy(huongNang); datMauCayXa(d, dem);
  vatLieu('den').emissiveIntensity = dem ? 5 : .25;
  vatLieu('kinh').emissive.set(dem ? '#6b4a1e' : '#000');
  document.querySelectorAll('[data-gio]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.gio === g));
  if (SANG_MOI && tinh.size) doNang(ve, canh, tinh, huongNang, d);
  luonBong = true;
}

// ---------- mặt đất ----------
const quaO = (x, z, [a, b, c, d], le = 0) => x > a - le && x < c + le && z > b - le && z < d + le;
function lom(x, z) { // chỗ trũng: kênh, ao, ruộng
  let y = 0;
  const k = Math.abs(z - KENH.z) / (KENH.rong / 2);
  if (k < 1.25) y = Math.min(y, -1.5 * T.MathUtils.smoothstep(1.25 - k, 0, .6));
  for (const a of AO) { const r = Math.hypot((x - a.x) / a.rx, (z - a.z) / a.rz); if (r < 1.12) y = Math.min(y, -1.4 * T.MathUtils.smoothstep(1.12 - r, 0, .4)); }
  for (const r of RUONG) if (quaO(x, z, r)) y = Math.min(y, -.28);
  return y;
}
function matNa() {
  // Vẽ bằng CPU và làm mờ mỗi nhóm một lần: canvas chạy trên card từng ngốn 2,9 GB trong lúc mở làng.
  const N = 2048, tao = (nen) => { const c = document.createElement('canvas'); c.width = c.height = N; const g = c.getContext('2d', { willReadFrequently: true }); if (nen) { g.fillStyle = '#000'; g.fillRect(0, 0, N, N); } g.globalCompositeOperation = 'lighter'; return [c, g]; };
  const [c1, a] = tao(true), [c2, b] = tao(true), [c3, n] = tao();
  const lop = (dich, mo, ve_) => { // ve_ vẽ theo mét lên tờ nháp, rồi in mờ sang mặt nạ
    n.setTransform(1, 0, 0, 1, 0, 0); n.clearRect(0, 0, N, N); n.setTransform(N / RONG, 0, 0, N / RONG, N / 2, N / 2); n.lineCap = n.lineJoin = 'round'; ve_(n);
    dich.filter = `blur(${mo * N / RONG}px)`; dich.drawImage(c3, 0, 0); dich.filter = 'none';
  };
  const MAU = { dat: [a, '#f00', 1.1], xi: [a, '#0f0', .3], nhua: [a, '#00f', .3], gach: [b, '#f00', .15] };
  const net_ = (g, m, r, p) => { g.strokeStyle = m; g.lineWidth = r; g.beginPath(); p.forEach((q, i) => g[i ? 'lineTo' : 'moveTo'](...q)); g.stroke(); };
  for (const [dich, mo] of [[a, 1.1], [a, .3], [b, .15]]) lop(dich, mo, (g) => {
    for (const [l, r, ...p] of DUONG) if (MAU[l][0] === dich && MAU[l][2] === mo) net_(g, MAU[l][1], r, p);
    for (const [l, x0, z0, x1, z1] of SAN) if (MAU[l][0] === dich && MAU[l][2] === mo) { g.fillStyle = MAU[l][1]; g.fillRect(x0, z0, x1 - x0, z1 - z0); }
  });
  lop(a, 1, (g) => { for (const [l, r, ...p] of DUONG) if (l !== 'dat') net_(g, '#a00', r + 1.6, p); });
  lop(b, .9, (g) => {
    g.fillStyle = '#00f'; for (const r of RUONG) g.fillRect(r[0], r[1], r[2] - r[0], r[3] - r[1]);
    g.fillRect(-160, KENH.z - KENH.rong / 2 - .4, 320, KENH.rong + .8);
    for (const q of AO) { g.beginPath(); g.ellipse(q.x, q.z, q.rx + .5, q.rz + .5, 0, 0, 7); g.fill(); }
  });
  lop(b, .55, (g) => { g.fillStyle = '#0b0'; for (const o of bongDe) { g.save(); g.translate(o.x, o.z); g.rotate(-o.g); g.fillRect(-o.w / 2, -o.d / 2, o.w, o.d); g.restore(); } });
  return [c1, c2].map((c) => { const t = new T.CanvasTexture(c); t.flipY = false; t.anisotropy = 4; return t; });
}
const bongDe = [];
let docNen; // mặt nạ để biết chỗ nào mọc cỏ
function dungDat(nen) {
  const [m1, m2] = matNa(), n = 190, g = new T.PlaneGeometry(RONG, RONG, n, n).rotateX(-Math.PI / 2), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); p.setY(i, lom(x, z)); }
  g.computeVertexNormals();
  const dat = new T.Mesh(g, nen ? vatLieuDatThat(nen, m1, m2, RONG) : vatLieuDat(m1, m2, RONG));
  dat.receiveShadow = true; dat.renderOrder = 5; // vẽ sau nhà cửa để khỏi tô chỗ bị che
  canh.add(dat);
  const xa = new T.Mesh(new T.RingGeometry(150, 700, 48).rotateX(-Math.PI / 2), new T.MeshLambertMaterial({ color: BAN_MOI ? '#62702f' : '#6d7a3c' }));
  xa.position.y = -.4;
  canh.add(xa);
  const doc = (t) => t.image.getContext('2d').getImageData(0, 0, 2048, 2048).data, d1 = doc(m1), d2 = doc(m2);
  docNen = (x, z) => { const i = 4 * (Math.floor((z / RONG + .5) * 2048) * 2048 + Math.floor((x / RONG + .5) * 2048)); return Math.max(d1[i], d1[i + 1], d1[i + 2], d2[i], d2[i + 1], d2[i + 2]); };
  // nước
  const noi = anh('da-noi.jpg');
  const nuoc = new T.MeshStandardMaterial({ color: '#3c4a35', roughness: .08, metalness: 0, normalMap: noi, normalScale: new T.Vector2(.12, .12), transparent: true, opacity: .86, envMapIntensity: 1.5 });
  const o = (x0, z0, x1, z1, y, m) => { const q = new T.PlaneGeometry(x1 - x0, z1 - z0).rotateX(-Math.PI / 2), uv = q.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (x1 - x0) / 4, uv.getY(i) * (z1 - z0) / 4); const h = new T.Mesh(q, m); h.position.set((x0 + x1) / 2, y, (z0 + z1) / 2); h.receiveShadow = true; canh.add(h); };
  o(-160, KENH.z - 5.4, 160, KENH.z + 5.4, -.55, nuoc);
  for (const a of AO) o(a.x - a.rx * 1.2, a.z - a.rz * 1.2, a.x + a.rx * 1.2, a.z + a.rz * 1.2, -.42, nuoc);
  const nr = nuoc.clone(); nr.color.set('#5d5a42');
  for (const r of RUONG) o(...r, -.16, nr);
  return noi;
}

// ---------- cỏ và lúa, chia ô để ô xa thì tắt ----------
const oCo = [];
function trongCo() {
  const vl = BAN_MOI ? vatLieuCoThat() : vatLieuCo(), co = (BAN_MOI ? coThat : coLa)(false), lua = (BAN_MOI ? coThat : coLa)(true), C = 16, m = new T.Matrix4(), q = new T.Quaternion(), e = new T.Euler(), mau = new T.Color();
  for (let cx = -144; cx < 144; cx += C) for (let cz = -144; cz < 144; cz += C) {
    const ds = [[], []];
    for (let i = 0; i < (BAN_MOI ? 3400 : 1500); i++) {
      const x = cx + so(cx * 3.1 + cz * 7.7 + i) * C, z = cz + so(cx * 5.3 + cz * 1.9 + i * 1.7) * C;
      if (Math.abs(x) > 150 || Math.abs(z) > 150) continue;
      if (docNen(x, z) < (BAN_MOI && i % 6 === 0 ? 120 : 50) && lom(x, z) > -.05) ds[0].push([x, z]);
    }
    for (let x = cx; x < cx + C; x += .52) for (let z = cz; z < cz + C; z += .42) if (RUONG.some((r) => quaO(x, z, r, -1))) ds[1].push([x + so(x + z * 9) * .12, z + so(z + x * 7) * .1]);
    ds.forEach((d, loai) => {
      if (!d.length) return;
      const h = new T.InstancedMesh(loai ? lua : co, vl, d.length);
      d.forEach(([x, z], i) => {
        const r = so(x * 13.7 + z * 3.3), s = loai ? .9 + r * .3 : BAN_MOI ? (docNen(x, z) > 50 ? .3 + r * .3 : (.42 + r * .3) * (1 + 1.1 * T.MathUtils.smoothstep(Math.sin(x * .31 + 2) * Math.sin(z * .27 + x * .08) + r * .3, .55, 1.1))) : .55 + r * r * 1.5;
        m.compose(new T.Vector3(x, loai ? -.27 : 0, z), q.setFromEuler(e.set(0, r * 40, 0)), new T.Vector3(BAN_MOI && !loai ? .5 + s * .6 : s, s, BAN_MOI && !loai ? .5 + s * .6 : s));
        h.setMatrixAt(i, m);
        h.setColorAt(i, BAN_MOI ? (loai ? mau.setRGB(1.3 + r * .25, 1.65, .75) : mau.setRGB(1.2 + r * .7, 1.2 + r * .32, 1.05)) : loai ? mau.setHSL(.2 + r * .025, .52, .3 + r * .06) : mau.setHSL(.19 + r * .05, .42, .2 + r * .1));
      });
      h.receiveShadow = true; h.visible = false; h.renderOrder = 4;
      h.computeBoundingSphere();
      canh.add(h);
      oCo.push({ h, x: cx + C / 2, z: cz + C / 2, loai, n: d.length });
    });
  }
}

// Hàng cây phía chân trời: chụp từng loại cây thành ảnh một lần lúc mở làng rồi dựng ảnh quanh làng, gần như không tốn gì.
const cayXa = [];
async function trongCayXa() {
  const LOAI = [['cay-lon/cay-xoai-que', 8, 5], ['cay-lon/cay-bang-que', 9, 3], ['tre-dua-chuoi/bui-tre-que', 10, 6], ['tre-dua-chuoi/dua-que', 12, 3], ['cay-lon/cay-phuong-que', 11, 1]], tong = LOAI.reduce((t, l) => t + l[2], 0);
  const c = new T.Scene(), may = new T.OrthographicCamera(), nang2 = new T.DirectionalLight('#fff', 3), m = new T.Matrix4(), q = new T.Quaternion(), truc = new T.Vector3(0, 1, 0), mau = new T.Color();
  nang2.position.set(2, 3, 2); c.add(nang2, new T.HemisphereLight('#fff', '#776', 1.6));
  for (const [i, [f, co, phan]] of LOAI.entries()) {
    const { scene } = await layMoHinh(`cay-coi/${f}-that`), dich = new T.WebGLRenderTarget(256, 256, { type: T.HalfFloatType, generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter, samples: 4 });
    c.add(scene);
    Object.assign(may, { left: -co / 2, right: co / 2, top: co - .3, bottom: -.3, near: .1, far: 60 }); may.updateProjectionMatrix(); may.position.set(0, 0, 30);
    ve.setRenderTarget(dich); ve.setClearColor('#3d5224', 0); ve.clear(); ve.render(c, may); ve.setRenderTarget(null);
    c.remove(scene);
    const vl = new T.MeshBasicMaterial({ map: dich.texture, alphaTest: .3, alphaToCoverage: true }), so_ = Math.round(1000 * phan / tong), h = new T.InstancedMesh(new T.PlaneGeometry(co, co).translate(0, co / 2 - .35, 0), vl, so_);
    for (let k = 0; k < so_; k++) {
      const n = k * 5.3 + i * 91, cum = Math.floor(so(n) * 90), g = (cum + (so(n + 2) - .5) * 2.4) / 90 * Math.PI * 2, r = 172 + so(cum * 3.7) * 75 + so(n + 4) * 22, s = .8 + so(n + 6) * .55, x = Math.cos(g) * r, z = Math.sin(g) * r;
      h.setMatrixAt(k, m.compose(new T.Vector3(x, -.4, Math.abs(z) < 9 ? z + 18 : z), q.setFromAxisAngle(truc, Math.atan2(-x, -z)), new T.Vector3(s, s, s)));
      h.setColorAt(k, mau.setScalar(.75 + so(n + 8) * .35));
    }
    h.computeBoundingSphere(); canh.add(h); cayXa.push(h);
  }
}

// ---------- tải mô hình ----------
const taiGLB = new GLTFLoader(), nho = new Map();
// Ảnh trong .glb không cần tải: vật liệu lấy theo tên từ bộ dùng chung.
taiGLB.register((p) => ({ name: 'BO_ANH', loadMaterial: (i) => (p.json.materials[i].name && !p.options.giuVatLieu && p.json.asset.generator === 'BlenderAI lang-mau' ? Promise.resolve(vatLieu(p.json.materials[i].name)) : null) }));
taiGLB.register(docDXT(ve));
// Mở lang-mau.html?ban-cu để xem lại nhà và người bản cũ.
const BAN_MOI = !new URLSearchParams(location.search).has('ban-cu');
const layMoHinh = (f) => { if (!nho.has(f)) nho.set(f, taiGLB.loadAsync(`${GOC}mo-hinh/${f}.glb`)); return nho.get(f); };
// Người thật: dùng bản ảnh nén trong _nhe/ nếu có (tốn khoảng 1/7 bộ nhớ card), không có thì dùng bản gốc. ?anh-goc để luôn dùng bản gốc.
const ANH_NEN = !new URLSearchParams(location.search).has('anh-goc') && !!ve.extensions.get('WEBGL_compressed_texture_s3tc') && !!ve.extensions.get('WEBGL_compressed_texture_s3tc_srgb');
const layThat = (f) => (ANH_NEN ? layMoHinh(`nhan-vat/nguoi-that/_nhe/${f}`).catch(() => layMoHinh(`nhan-vat/nguoi-that/${f}`)) : layMoHinh(`nhan-vat/nguoi-that/${f}`));
const cham = [], san = [], bienHieu = [], luoiO = new Map();
const O_CHAM = 6, khoa = (x, z) => `${Math.floor(x / O_CHAM)},${Math.floor(z / O_CHAM)}`;
function themVao(loai, v, x0, z0, x1, z1) { for (let x = Math.floor(x0 / O_CHAM); x <= Math.floor(x1 / O_CHAM); x++) for (let z = Math.floor(z0 / O_CHAM); z <= Math.floor(z1 / O_CHAM); z++) { const k = `${x},${z}`; if (!luoiO.has(k)) luoiO.set(k, { cham: [], san: [] }); luoiO.get(k)[loai].push(v); } }
function themCham(d, x, z, g, s) {
  const c = Math.cos(g), n = Math.sin(g), doi = (a, b) => [x + (a * c + b * n) * s, z + (-a * n + b * c) * s];
  for (const [a, b, e, f, day, y0, y1] of d.cham ?? []) { const [p, q] = doi(a, b), [r, t] = doi(e, f), h = day * s / 2, v = { p, q, r, t, h, y0: y0 * s, y1: y1 * s }; cham.push(v); themVao('cham', v, Math.min(p, r) - h - .5, Math.min(q, t) - h - .5, Math.max(p, r) + h + .5, Math.max(q, t) + h + .5); }
  for (const [a, b, e, f, y] of d.san ?? []) { const v = { x, z, c, n, s, a, b, e, f, y: y * s }; san.push(v); const g4 = [[a, b], [e, b], [e, f], [a, f]].map((k) => doi(...k)), xs = g4.map((k) => k[0]), zs = g4.map((k) => k[1]); themVao('san', v, Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)); }
}
function chuBien(chu, ti) { // bảng hiệu chữ cho nơi công cộng
  const [t, mau] = chu.slice(1).split('#'), c = document.createElement('canvas'), g = c.getContext('2d');
  c.width = 1024; c.height = Math.round(1024 / ti);
  g.fillStyle = `#${mau}`; g.fillRect(0, 0, c.width, c.height);
  g.strokeStyle = '#f3e3b8'; g.lineWidth = 8; g.strokeRect(18, 18, c.width - 36, c.height - 36);
  let k = c.height * .5; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#f9eed0';
  do g.font = `800 ${k -= 4}px "Be Vietnam Pro", "Segoe UI", Arial, sans-serif`; while (g.measureText(t).width > c.width * .86);
  g.fillText(t, c.width / 2, c.height * .53);
  const x = new T.CanvasTexture(c); x.colorSpace = T.SRGBColorSpace; x.flipY = false; x.anisotropy = 4;
  return x;
}
function danBien(h, hinh) {
  h.geometry.computeBoundingBox();
  const b = h.geometry.boundingBox, m = new T.MeshStandardMaterial({ roughness: .5, color: '#fff' });
  const ti = (b.max.x - b.min.x) / (b.max.y - b.min.y);
  if (hinh?.startsWith('=')) m.map = chuBien(hinh, ti);
  else if (hinh) new T.TextureLoader().load(`${GOC}thuong-hieu/${hinh}/bien-ngang.png`, (t) => { t.colorSpace = T.SRGBColorSpace; t.flipY = false; t.anisotropy = 4; m.map = t; m.needsUpdate = true; }, undefined, () => { m.map = chuBien('=CỬA HÀNG#8e2b1d', ti); m.needsUpdate = true; });
  h.material = m;
  m.userData.bien = true;
  bienHieu.push(m);
}

// Nhà và đồ vật đứng yên: các hình cùng vật liệu trong một ô đất được ghép thành một khối, để ít lệnh vẽ. Lá cây và thứ lặp lại nhiều thì vẫn vẽ theo bản sao.
const gom = new Map(), lo = [], NANG_HINH = /^(that-|nhua$|la)/; // vật liệu nhiều tam giác chia ô nhỏ, còn lại ô to
const oDat = (x, z, o) => `${Math.floor(x / o)},${Math.floor(z / o)}`;
function themTinh(h, bong, x, y, z, r, mai) { h.castShadow = bong; h.receiveShadow = true; h.matrixAutoUpdate = false; canh.add(h); lo.push({ h, x, y, z, r, mai, bong }); }
function gomVao(hinh, vl, bong, ds, mai) {
  const o = new Map(), dinh = hinh.attributes.position.count; ds.forEach((m, k) => { const t = mai ? k : oDat(m.elements[12], m.elements[14], NANG_HINH.test(vl.name) ? 48 : 110); if (!o.has(t)) o.set(t, []); o.get(t).push(k); });
  for (const [t, ks] of o) {
    if (mai || /^la/.test(vl.name) || (ks.length > 3 && ks.length * dinh > 6000)) {
      const i = new T.InstancedMesh(hinh, vl, ks.length); ks.forEach((k, n) => i.setMatrixAt(n, ds[k])); i.computeBoundingSphere();
      const c = i.boundingSphere; themTinh(i, bong, c.center.x, c.center.y, c.center.z, c.radius, mai?.[ks[0]]); continue;
    }
    const k = [vl.uuid, bong, t, !!hinh.index, ...Object.entries(hinh.attributes).map(([n, a]) => `${n}${a.itemSize}${a.array?.constructor.name}${a.normalized}`).sort()].join();
    if (!gom.has(k)) gom.set(k, { vl, bong, ds: [] });
    for (const q of ks) gom.get(k).ds.push([hinh, ds[q]]);
  }
}
function dungGom() {
  for (const { vl, bong, ds } of gom.values()) {
    const g = mergeGeometries(ds.map(([h, m]) => { const c = h.clone().applyMatrix4(m); c.morphAttributes = {}; c.userData = {}; return c; }), false);
    if (!g) { console.warn('không ghép được', vl.name); continue; }
    g.computeBoundingSphere(); const c = g.boundingSphere; for (const a of [...Object.values(g.attributes), g.index]) a?.onUpload(function () { this.array = null; });
    themTinh(new T.Mesh(g, vl), bong, c.center.x, c.center.y, c.center.z, c.radius);
  }
  gom.clear();
}
let locCu = [1e9, 0, 0, -1];
function locLo() { // mái ngói đổi bản gần, bản xa; thứ ở xa đến mức chỉ còn vài điểm ảnh thì thôi vẽ
  const p = may.position; if (Math.hypot(p.x - locCu[0], p.y - locCu[1], p.z - locCu[2]) < 1.5 && locCu[3] === net) return;
  locCu = [p.x, p.y, p.z, net]; const ti = [70, 110, 200][net], xaMai = [24, 34, 52][net];
  for (const c of lo) c.h.visible = c.mai ? (Math.hypot(c.mai.x - p.x, c.mai.z - p.z) < xaMai) === c.mai.gan : Math.hypot(c.x - p.x, c.y - p.y, c.z - p.z) < c.r * ti + 12;
}

async function dungLang(bao) {
  const nhom = new Map(), them = (f, x, z, g, s = 1, hinh, sx = 1) => { if (!nhom.has(f)) nhom.set(f, []); nhom.get(f).push({ x, z, g: g * RAD, s, hinh, sx }); };
  for (const [f, ...d] of DO) them(BAN_MOI && /^(nha-cua|cay-coi)\//.test(f) ? `${f}-that` : f, ...d);
  for (const [k, x0, z0, x1, z1] of HANG_RAO) { const L = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.round(L / 3)); for (let i = 0; i < n; i++) them(`do-vat/cong-trinh-do/${k}${BAN_MOI && k === 'rao-dam-but' ? '-that' : ''}`, x0 + (x1 - x0) * (i + .5) / n, z0 + (z1 - z0) * (i + .5) / n, -Math.atan2(z1 - z0, x1 - x0) / RAD, 1, null, L / n / 3); }
  for (let i = 0; i < 9; i++) them('do-vat/duong-pho/cot-dien-que', -96 + i * 25, 4.2, 180);
  for (const [x, z, g] of [[-3, -22, 90], [-3, 26, 90], [-3, 56, 90], [-28, 50.9, 180], [-55, 50.9, 180], [-82, 50.9, 180]]) them('do-vat/duong-pho/cot-dien-que', x, z, g);
  let xong = 0;
  const m = new T.Matrix4(), v = new T.Vector3(), q = new T.Quaternion(), truc = new T.Vector3(0, 1, 0), hop = new T.Box3();
  await Promise.all([...nhom].map(async ([f, ds]) => {
    const { scene } = await layMoHinh(f), goc = scene.children[0];
    const d = goc.userData.cham ? goc.userData : scene.userData;
    hop.setFromObject(scene);
    const nha = /nha-cua|cho-que|cay-lon|tre|rao-gach/.test(f), w = hop.max.x - hop.min.x, r = hop.max.z - hop.min.z;
    for (const o of ds) { themCham(d, o.x, o.z, o.g, o.s); if (nha) { const cay = /cay-coi/.test(f); const cx = (hop.max.x + hop.min.x) / 2, cz = (hop.max.z + hop.min.z) / 2; bongDe.push({ x: o.x + cx * Math.cos(o.g) + cz * Math.sin(o.g), z: o.z - cx * Math.sin(o.g) + cz * Math.cos(o.g), g: -(-o.g), w: cay ? 1.6 : w * o.s * .96, d: cay ? 1.6 : r * o.s * .92 }); } }
    scene.updateMatrixWorld(true);
    scene.traverse((h) => {
      if (!h.isMesh) return;
      const ten = h.material.name;
      if (ten === 'bien') {
        const mot = h.geometry;
        for (const o of ds) { const b = new T.Mesh(mot, h.material); b.position.set(o.x, 0, o.z); b.rotation.y = o.g; b.scale.setScalar(o.s); danBien(b, o.hinh); b.receiveShadow = true; canh.add(b); }
        return;
      }
      const mai = [h.name, h.parent?.name].find((t) => /^(gan|xa)/.test(t)); // mái ngói có bản gần và bản xa
      gomVao(h.geometry, h.material, ten !== 'den', ds.map((o) => m.compose(v.set(o.x, 0, o.z), q.setFromAxisAngle(truc, o.g), new T.Vector3(o.s * o.sx, o.s, o.s)).multiply(h.matrixWorld).clone()), mai && ds.map((o) => ({ gan: mai.startsWith('gan'), x: o.x, z: o.z })));
    });
    bao(++xong / nhom.size);
  }));
  dungGom();
  // vỉa hè, dây điện
  const [a, b, c, d] = VIA_HE, hv = new T.BoxGeometry(c - a, .14, d - b), uv = hv.attributes.uv, ps = hv.attributes.position;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, ps.getX(i) / 2, ps.getZ(i) / 2 + ps.getY(i));
  hv.setAttribute('color', new T.Float32BufferAttribute(new Float32Array(uv.count * 3).fill(.95), 3));
  const via = new T.Mesh(hv, vatLieu('gach-via')); via.position.set((a + c) / 2, .06, (b + d) / 2); via.receiveShadow = true; canh.add(via);
  themCham({ san: [[a, b, c, d, .13]] }, 0, 0, 0, 1);
  const day = [], cot = nhom.get('do-vat/duong-pho/cot-dien-que'), dau = (o, u) => [o.x + Math.cos(o.g) * u, o.z - Math.sin(o.g) * u];
  const noiDay = (p, k) => { for (const u of [-.7, -.25, .25, .7]) for (const y of [8.05, 7.45]) for (let i = 0; i < 12; i++) for (const t of [i / 12, (i + 1) / 12]) { const [x0, z0] = dau(p, u), [x1, z1] = dau(k, u); day.push(x0 + (x1 - x0) * t, y - 2.2 * t * (1 - t), z0 + (z1 - z0) * t); } };
  for (let i = 0; i < 8; i++) noiDay(cot[i], cot[i + 1]);
  noiDay(cot[10], cot[11]); noiDay(cot[12], cot[13]); noiDay(cot[13], cot[14]);
  canh.add(new T.LineSegments(new T.BufferGeometry().setAttribute('position', new T.Float32BufferAttribute(day, 3)), new T.LineBasicMaterial({ color: '#1a1a1c' })));
}

// ---------- người ----------
const nguoi = [];
const _q = new T.Quaternion(), _a = new T.Vector3(), _b = new T.Vector3(), _c = new T.Vector3();
// Lọn tóc là thẻ trong suốt: bóng phải theo từng sợi, nếu không ngọn tóc in thành ô vuông xám lên trán và gáy
const TOC_MOI = !location.search.includes('toc-cu');
const bongToc = new T.MeshDepthMaterial(); bongToc.onBeforeCompile = (s) => { s.fragmentShader = s.fragmentShader.replace('#include <alphatest_fragment>', 'if (diffuseColor.a < .55) discard;'); };
function chinhToc(h) {
  const m = h.material, t = m.name?.split('.')[0]; if (!TOC_MOI) return;
  if (t === 'Soi') { h.customDepthMaterial = bongToc; m.roughness = .6; m.normalScale?.setScalar(.35); m.specularIntensity = .4; m.envMapIntensity = .7; }
  if (t === 'Toc' && m.map) { m.emissive.set('#fff'); m.emissiveMap = m.map; m.emissiveIntensity = .45; } // khối nền nằm trong bóng lọn tóc, đỡ thành mảng đen
}
class CuDong { // chớp mắt, liếc theo người chơi, cười và nói khi gần, ngón tay co nhẹ; chỉ chạy cho người đứng gần
  constructor(g, clips) {
    this.nham = []; this.liec = []; this.ngon = []; this.mieng = []; this.m = this.k = this.gan = 0; this.tre = .4 + Math.random() * 3.5; this.nhip = 7 + Math.random() * 7; this.t = Math.random() * 20; this.cho = 1 + Math.random() * 3; this.l = 0; this.co = .04;
    g.traverse((h) => { const d = h.morphTargetDictionary; if (d?.nham !== undefined) this.nham.push(h); if (d?.liec !== undefined) this.liec.push(h); if (d?.noi !== undefined) this.mieng.push(h); });
    g.updateMatrixWorld(true); const x = {}, c = clips?.find((q) => q.name === 'Dung tho'); g.traverse((h) => { if (h.isBone) x[h.name] = h; }); this.dau = x.head;
    if (c && x.head) for (const s of ['l', 'r']) {
      if (!x[`pinky_03_${s}`] || !x[`thumb_03_${s}`]) continue;
      const truc = x[`pinky_01_${s}`].getWorldPosition(_a).sub(x[`index_01_${s}`].getWorldPosition(_b)).normalize().clone(), goc = x[`index_01_${s}`].getWorldPosition(new T.Vector3()), r = x[`index_03_${s}`].getWorldPosition(new T.Vector3()).sub(goc), cai = x[`thumb_03_${s}`].getWorldPosition(new T.Vector3()).sub(goc);
      if (_c.copy(r).applyAxisAngle(truc, .3).distanceTo(cai) > r.distanceTo(cai)) truc.negate(); // co về phía ngón cái
      for (const [i, n] of ['index', 'middle', 'ring', 'pinky'].entries()) for (const k of [1, 2, 3]) { const b = x[`${n}_0${k}_${s}`], v = c.tracks.find((q) => q.name === `${b?.name}.quaternion`)?.values; if (b && v) this.ngon.push({ b, q0: new T.Quaternion().fromArray(v), truc: truc.clone().applyQuaternion(b.getWorldQuaternion(new T.Quaternion()).invert()), he: (.75 + i * .16) * (k === 3 ? .6 : 1), lech: i * .5 + (s === 'l' ? 2 : 0) }); }
    }
  }
  chay(dt, dang, nhinVao) {
    this.t += dt; this.cho -= dt; if (this.cho < -.17) this.cho = Math.random() < .15 ? .12 : 1.8 + Math.random() * 3.6;
    const p = -this.cho / .17, n = p > 0 ? Math.sin(Math.min(1, p) * Math.PI) ** .7 : 0; for (const h of this.nham) h.morphTargetInfluences[h.morphTargetDictionary.nham] = n;
    let l = Math.sin(this.t * .37) * Math.sin(this.t * .91) > .45 ? .55 : 0;
    if (nhinVao && this.dau) { this.dau.getWorldPosition(_a); _b.copy(nhinVao).sub(_a); const g = Math.atan2(_b.x, _b.z) - Math.atan2(this.dau.matrixWorld.elements[8], this.dau.matrixWorld.elements[10]), d = Math.atan2(Math.sin(g), Math.cos(g)); if (Math.abs(d) < 1.2) l = kep(d / .16, -1, 1); }
    this.l += (l - this.l) * Math.min(1, dt * 14); for (const h of this.liec) h.morphTargetInfluences[h.morphTargetDictionary.liec] = this.l;
    // lại gần: cười trước, nói một câu chừng hai giây, rồi thỉnh thoảng nói thêm
    this.gan = nhinVao || dang === 'vay' ? this.gan + dt : 0; const cau = this.gan > this.tre && (this.gan - this.tre) % this.nhip < 2.2, t = this.t; // mỗi người một nhịp, khỏi nói cùng lúc
    const m = cau ? kep(.24 + .2 * Math.sin(t * 17.3) + .15 * Math.sin(t * 10.7 + 1) + .12 * Math.sin(t * 5.1), 0, .6) : 0, k = this.gan ? (cau ? .45 : .85) : .08;
    this.m += (m - this.m) * Math.min(1, dt * 22); this.k += (k - this.k) * Math.min(1, dt * 4);
    for (const h of this.mieng) { const d = h.morphTargetDictionary, a = h.morphTargetInfluences; a[d.noi] = this.m; a[d.cuoi] = this.k; }
    this.co += ((dang === 'di' ? .14 : dang === 'vay' ? -.08 : .04) - this.co) * Math.min(1, dt * 5);
    for (const o of this.ngon) o.b.quaternion.copy(o.q0).multiply(_q.setFromAxisAngle(o.truc, o.he * (this.co + Math.sin(this.t * .8 + o.lech) * .05)));
  }
}
class Nguoi {
  constructor(g, clips, x, z, huong, ten) {
    this.o = new T.Group(); this.o.add(g); this.o.position.set(x, 0, z); this.huong = huong; this.o.rotation.y = huong; this.pha = so(x + z) * 6; this.v = 0;
    g.traverse((h) => { if (h.isMesh) { h.castShadow = h.receiveShadow = true; h.frustumCulled = !h.isSkinnedMesh; chinhToc(h); if (h.material.alphaTest) h.material.alphaToCoverage = true; } });
    let khung; // các phần của một người dùng chung một bộ xương, khỏi tính lại nhiều lần
    g.traverse((h) => { if (h.isSkinnedMesh) { if (khung && khung.bones.length === h.skeleton.bones.length && khung.bones.every((b, i) => b === h.skeleton.bones[i])) h.skeleton = khung; else khung ??= h.skeleton; } if (h.material?.name === 'Xa') { this.coXa = true; h.visible = false; } });
    if (clips?.length) {
      this.tron = new T.AnimationMixer(g); this.dt = {};
      for (const [k, t] of [['dung', 'Dung tho'], ['di', 'Di bo'], ['vay', 'Vay tay']]) { const c = clips.find((q) => q.name === t); if (c) this.dt[k] = this.tron.clipAction(c); }
      this.doi('dung'); if (NGUOI_SONG) this.cd = new CuDong(g, clips);
    } else for (const t of ['tay-trai', 'tay-phai', 'chan-trai', 'chan-phai']) this[t] = g.getObjectByName(t);
    if (ten) { this.nhan = document.createElement('span'); this.nhan.textContent = ten; $('#ten-nguoi').append(this.nhan); }
    canh.add(this.o); nguoi.push(this);
  }
  doi(k) { if (!this.dt[k] || this.dang === k) return; this.dt[this.dang]?.fadeOut(.25); this.dt[this.dang = k].reset().fadeIn(.25).play(); }
  chay(dt, v, vay) {
    this.v += (v - this.v) * Math.min(1, dt * 10);
    if (this.tron) { this.doi(this.v > .25 ? 'di' : vay && this.dt.vay ? 'vay' : 'dung'); if (this.dt.di) this.dt.di.timeScale = kep(this.v / 1.35, .6, 2.6); this.doi_ = (this.doi_ ?? 0) + dt; if (this.doi_ < (this.khuat ? .12 : this.muc === 0 ? .06 : this.muc === 1 ? .03 : 0)) return; this.tron.update(this.doi_); if (this.cd && (this.muc ?? 2) === 2) this.cd.chay(this.doi_, this.dang, this.nhinVao); this.doi_ = 0; return; }
    this.pha += dt * (this.v > .1 ? 2.2 + this.v * 2.4 : 1.4);
    const s = Math.sin(this.pha), b = kep(this.v / 1.6, 0, 1) * .55 + kep((this.v - 2) / 3, 0, 1) * .35, tho = Math.sin(this.pha * .8) * .02;
    if (!this['chan-trai']) return;
    this['chan-trai'].rotation.x = s * b; this['chan-phai'].rotation.x = -s * b;
    this['tay-trai'].rotation.x = -s * b * .8 + tho; this['tay-phai'].rotation.x = s * b * .8 - tho;
    this['tay-phai'].rotation.z = vay ? -2.5 + Math.sin(this.pha * 4) * .25 : -.03; this['tay-trai'].rotation.z = .03;
    this.o.children[0].position.y = Math.abs(Math.cos(this.pha)) * b * .05;
  }
}
const NGUOI_SONG = !new URLSearchParams(location.search).has('khong-song');
const LANG = 'nhan-vat/lang-que/', THAT = 'nhan-vat/nguoi-that/';
const haSang = (h) => h.traverse((q) => { if (q.isMesh && !q.material.daHa) { q.material.daHa = true; q.material.color.multiplyScalar(.66); if (BAN_MOI && /^da/i.test(q.material.name)) q.material.color.multiply(new T.Color(1.07, .94, .85)); } });
async function moiNguoi() {
  // Bốn chỗ dành cho người thật. Mô hình chỉ có trên máy của chủ dự án; không có thì dùng người làng đứng thay.
  let cho = {};
  try { const r = await fetch(`${GOC}mo-hinh/${THAT}cho-dung.json`); if (r.ok) cho = await r.json(); } catch { /* không có thì thôi */ }
  const thay = { 'nguoi-choi': 'anh-tho', 'ban-1': 'hoc-sinh', 'ban-2': 'chu-xe-om', 'ban-3': 'anh-tho' };
  let toi, soThat = 0;
  for (const [vai, [x, z, g, nhan]] of Object.entries(VAI)) {
    const that = Object.entries(cho).find(([, c]) => c.vai === vai);
    let h, clips, lang = false, ten = nhan;
    if (that) try { const r = BAN_MOI ? await layThat(`${that[0]}-moi`).catch(() => layThat(that[0])) : await layMoHinh(THAT + that[0]); h = SK.clone(r.scene); clips = r.animations; ten = that[1].ten; soThat++; const q = NOI.find((o) => o[0] === `Nhà ${nhan[0].toLowerCase()}${nhan.slice(1)}`); if (q) q[0] = `Nhà ${ten}`; } catch { /* dùng người thay */ }
    if (!h) { const m = await layMoHinh(LANG + thay[vai] + (BAN_MOI ? '-that' : '')); h = BAN_MOI ? SK.clone(m.scene) : m.scene.clone(); if (BAN_MOI) { clips = m.animations; lang = true; } }
    const n = new Nguoi(h, clips, x, z, g * RAD, vai === 'nguoi-choi' ? '' : ten);
    n.nang = !!clips;
    if (SANG_MOI && clips && !lang) haSang(h); // ảnh da, áo chụp sáng sẵn, hạ xuống cho khớp nắng trong làng
    if (vai === 'nguoi-choi') toi = n; else n.ban = true;
  }
  await Promise.all(DAN.map(async ([f, x, z, g, ...duong]) => { const m = await layMoHinh(LANG + f + (BAN_MOI ? '-that' : '')), n = new Nguoi(BAN_MOI ? SK.clone(m.scene) : m.scene.clone(), BAN_MOI ? m.animations : null, x, z, g * RAD); if (BAN_MOI) { n.nang = true; n.o.scale.setScalar(.97 + so(x * 3 + z) * .06); } n.duong = duong.length ? duong : null; n.i = 0; n.toc = .9 + so(x) * .4; }));
  return [toi, soThat];
}

// Thử cảnh đông: ?dong=40 thả thêm bấy nhiêu người làng đi lại quanh người chơi.
async function themDong(sl, that = 0) {
  if (that) { // ?that=29 thả mọi người thật có trên máy quanh người chơi
    let co = []; try { co = (await (await fetch('/api/mo-hinh')).json()).map((m) => m.file.match(/^nhan-vat\/nguoi-that\/([^/]+)\.glb$/)?.[1]).filter(Boolean); } catch { /* máy chủ khác */ }
    co = co.filter((f) => !co.includes(`${f}-moi`)).sort(); const ds = [];
    for (let i = 0; i < that && co.length; i++) {
      const m = await layThat(co[i % co.length]), a = i * 2.39996, r = 1.8 + Math.sqrt(i) * 1.15, h = SK.clone(m.scene); if (SANG_MOI) haSang(h);
      const n = new Nguoi(h, m.animations, 0, 0, a); n.nang = true; n.lech = [Math.cos(a) * r, Math.sin(a) * r]; n.toc = .9 + so(i) * .4; n.i = 0; if (i % 2) n.duong = []; ds.push(n);
    }
    return xepDong(ds);
  }
  const ten = ['anh-tho', 'ba-ban-qua', 'chu-xe-om', 'co-ban-rau', 'hoc-sinh'], ds = [];
  for (let i = 0; i < sl; i++) {
    const m = await layMoHinh(`${LANG}${ten[i % 5]}-that`), a = so(i * 7.3) * 6.283, r = 2.5 + Math.sqrt(so(i * 3.1)) * 13, n = new Nguoi(SK.clone(m.scene), m.animations, 0, 0, a);
    n.nang = true; n.lech = [Math.cos(a) * r, Math.sin(a) * r]; n.toc = .9 + so(i) * .4; n.i = 0; if (i % 3) n.duong = []; ds.push(n);
  }
  return xepDong(ds);
}
function xepDong(ds) {
  const xep = () => { const p = toi.o.position; for (const [i, n] of ds.entries()) { const x = p.x + n.lech[0], z = p.z + n.lech[1]; n.o.position.set(x, sanTai(x, z, 1), z); if (n.duong) n.duong = [[x, z], [x + Math.cos(i) * 6, z + Math.sin(i) * 6]]; } };
  if (SANG_MOI) ganVatLieu(canh); xep(); return xep;
}

// ---------- va chạm ----------
function sanTai(x, z, y) {
  let h = lom(x, z);
  for (const v of luoiO.get(khoa(x, z))?.san ?? []) { const dx = (x - v.x) / v.s, dz = (z - v.z) / v.s, a = dx * v.c - dz * v.n, b = dx * v.n + dz * v.c; if (a > v.a - .05 && a < v.e + .05 && b > v.b - .05 && b < v.f + .05 && v.y > h && v.y < y + .48) h = v.y; }
  return h;
}
function day(p, r) { // đẩy người ra khỏi tường
  for (let lan = 0; lan < 2; lan++) for (const v of luoiO.get(khoa(p.x, p.z))?.cham ?? []) {
    if (p.y > v.y1 - .1 || p.y + 1.6 < v.y0) continue;
    const ex = v.r - v.p, ez = v.t - v.q, L2 = ex * ex + ez * ez || 1e-6, L = Math.sqrt(L2), t = ((p.x - v.p) * ex + (p.z - v.q) * ez) / L2, d = ((p.x - v.p) * -ez + (p.z - v.q) * ex) / L;
    if (t > 0 && t < 1) { if (Math.abs(d) < v.h + r) { const k = (d < 0 ? -1 : 1) * (v.h + r) - d; p.x += -ez / L * k; p.z += ex / L * k; } } else {
      const qx = t < .5 ? v.p : v.r, qz = t < .5 ? v.q : v.t, a = ((p.x - qx) * ex + (p.z - qz) * ez) / L, b = kep(d, -v.h, v.h), ux = p.x - qx + ez / L * b, uz = p.z - qz - ex / L * b, m = Math.hypot(ux, uz);
      if (m < r && m > 1e-5 && Math.abs(a) < r) { p.x += ux / m * (r - m); p.z += uz / m * (r - m); }
    }
  }
}
function biChan(x, y, z) { for (const v of luoiO.get(khoa(x, z))?.cham ?? []) { if (y > v.y1 || y < v.y0) continue; const ex = v.r - v.p, ez = v.t - v.q, L = Math.hypot(ex, ez) || 1e-3, t = ((x - v.p) * ex + (z - v.q) * ez) / L, d = ((x - v.p) * -ez + (z - v.q) * ex) / L; if (t > -.1 && t < L + .1 && Math.abs(d) < v.h + .12 && L > .6) return true; } return false; }

// ---------- điều khiển ----------
const phim = new Set(), can = { x: 0, y: 0 }, nhin = { a: 0, b: .16, xa: 4.2, xaNay: 4.2 };
let toi, vy = 0, duoiDat = true, luonBong = true;
addEventListener('keydown', (e) => { if (e.target.closest?.('button') && e.code === 'Space') return; phim.add(e.code); if (/Arrow|Space/.test(e.code)) e.preventDefault(); });
addEventListener('keyup', (e) => phim.delete(e.code));
addEventListener('blur', () => phim.clear());
const ngon = new Map();
let bopTruoc = 0;
canvas.addEventListener('pointerdown', (e) => { canvas.setPointerCapture(e.pointerId); ngon.set(e.pointerId, e); canvas.focus({ preventScroll: true }); bopTruoc = 0; });
canvas.addEventListener('pointermove', (e) => {
  const c = ngon.get(e.pointerId); if (!c) return;
  if (ngon.size === 1) { nhin.a -= (e.clientX - c.clientX) * .0052; nhin.b = kep(nhin.b + (e.clientY - c.clientY) * .004, -.5, 1.35); }
  ngon.set(e.pointerId, e);
  if (ngon.size === 2) { const [p, q] = [...ngon.values()], d = Math.hypot(p.clientX - q.clientX, p.clientY - q.clientY); if (bopTruoc) nhin.xa = kep(nhin.xa * bopTruoc / d, 1.2, 60); bopTruoc = d; }
});
for (const t of ['pointerup', 'pointercancel']) canvas.addEventListener(t, (e) => { ngon.delete(e.pointerId); bopTruoc = 0; });
canvas.addEventListener('wheel', (e) => { nhin.xa = kep(nhin.xa * Math.exp(e.deltaY * .0011), 1.2, 60); e.preventDefault(); }, { passive: false });
const nc = $('#can');
nc.addEventListener('pointerdown', (e) => nc.setPointerCapture(e.pointerId));
nc.addEventListener('pointermove', (e) => { if (!nc.hasPointerCapture(e.pointerId)) return; const r = nc.getBoundingClientRect(); let x = (e.clientX - r.left) / 60 - 1, y = (e.clientY - r.top) / 60 - 1; const l = Math.max(1, Math.hypot(x, y)); can.x = x / l; can.y = y / l; nc.firstChild.style.transform = `translate(${can.x * 36}px,${can.y * 36}px)`; });
for (const t of ['pointerup', 'pointercancel']) nc.addEventListener(t, () => { can.x = can.y = 0; nc.firstChild.style.transform = ''; });

function denNoi([ten, x, z, g]) { toi.o.position.set(x, sanTai(x, z, 1), z); vy = 0; const a = g * RAD; nhin.a = a; toi.huong = a + Math.PI; toi.o.rotation.y = toi.huong; nhin.b = .14; luonBong = true; baoNoi(ten); canvas.focus({ preventScroll: true }); }
let henTat;
function baoNoi(t) { const d = $('#day'); d.textContent = t; d.classList.add('hien'); clearTimeout(henTat); henTat = setTimeout(() => d.classList.remove('hien'), 2600); }

let net = 1, noiCu = '', tiNet = 1, thuNet = null, moLuc = 1e12;
const datNetAnh = () => ve.setPixelRatio(Math.min(devicePixelRatio, [.8, 1.25, 2][net]) * tiNet);
// Máy đuối thì giảm số điểm ảnh từng nấc trước khi phải bỏ bớt chi tiết; hết đuối thì tăng lại.
function giuMuot(f) { // f: số hình mỗi giây vừa rồi
  if (performance.now() - moLuc < 6000) return; // vài giây đầu còn đang nạp ảnh
  giuMuot.xau = f < 50 ? (giuMuot.xau ?? 0) + 1 : 0;
  const doi = (t) => { thuNet = { f, cu: tiNet, giay: 0 }; tiNet = t; datNetAnh(); };
  if (thuNet && ++thuNet.giay < 3) return;
  if (thuNet && tiNet < thuNet.cu && f < thuNet.f * 1.06) { tiNet = thuNet.cu; datNetAnh(); thuNet = { f, cu: 0, giay: -25 }; return; } // giảm nét không giúp gì: trả lại, 25 giây sau mới thử tiếp
  if (giuMuot.xau > 1 && tiNet > .7) doi(tiNet - .15);
  else if (f > 57 && tiNet < 1) { if ((giuMuot.tot = (giuMuot.tot ?? 0) + 1) > 12) { giuMuot.tot = 0; doi(Math.min(1, tiNet + .15)); } } else giuMuot.tot = 0;
}
// Card đồ hoạ bị ngắt (hết bộ nhớ, máy ngủ dậy): nhớ chỗ đang đứng rồi mở lại làng ở mức nhẹ hơn.
canvas.addEventListener('webglcontextlost', (e) => {
  e.preventDefault(); ve.setAnimationLoop(null);
  let lan = 0; try { const c = JSON.parse(sessionStorage.getItem('lang-mau-ngat') ?? '{}'); lan = Date.now() - (c.luc ?? 0) < 180000 ? c.lan + 1 : 1; const p = toi?.o.position; sessionStorage.setItem('lang-mau-ngat', JSON.stringify({ luc: Date.now(), lan, p: p && [p.x, p.y, p.z], a: nhin.a, gio: gioNay, net: Math.max(0, net - (lan > 1 ? 1 : 0)) })); } catch { lan = 9; }
  $('#cho').classList.remove('xong'); $('#cho-chu').textContent = lan > 2 ? 'Card đồ hoạ liên tục bị ngắt. Hãy đóng bớt ứng dụng nặng rồi tải lại trang.' : 'Card đồ hoạ vừa bị ngắt, đang mở lại làng…';
  if (lan <= 2) setTimeout(() => location.reload(), 1500);
});
function datDoHoa(n, nguoiChon) {
  net = n;
  if (nguoiChon) try { localStorage.setItem('lang-mau-net', n); } catch { /* riêng tư */ }
  tiNet = 1; thuNet = null; datNetAnh();
  const co = [1024, 2048, 4096][n], r = SANG_MOI ? [22, 28, 40][n] : [26, 42, 60][n];
  Object.assign(nang.shadow.camera, { left: -r, right: r, top: r, bottom: -r, near: 1, far: 260 }); nang.shadow.camera.updateProjectionMatrix();
  nang.shadow.mapSize.set(co, co); nang.shadow.map?.dispose(); nang.shadow.map = null; nang.shadow.radius = [1, 2, 2.5][n];
  document.querySelectorAll('[data-net]').forEach((b) => b.setAttribute('aria-pressed', +b.dataset.net === n));
  doiCo(); luonBong = true;
}
function doiCo() { ve.setSize(innerWidth, innerHeight, false); may.aspect = innerWidth / innerHeight; may.updateProjectionMatrix(); }
addEventListener('resize', doiCo);

// ---------- bản đồ nhỏ ----------
const bd = $('#ban-do'), bg = bd.getContext('2d'), nen = document.createElement('canvas'), TI = 220 / 250;
nen.width = 220; nen.height = 190;
const lenBD = (x, z) => [110 + x * TI, 95 + (z - 3) * TI];
function veNen() {
  const g = nen.getContext('2d'), o = (m, x0, z0, x1, z1) => { const [a, b] = lenBD(x0, z0), [c, d] = lenBD(x1, z1); g.fillStyle = m; g.fillRect(a, b, c - a, d - b); };
  g.fillStyle = '#b9c08a'; g.fillRect(0, 0, 220, 190);
  for (const r of RUONG) o('#d3d38c', ...r);
  o('#7fa0a4', -130, KENH.z - 4, 130, KENH.z + 4);
  for (const a of AO) { g.fillStyle = '#7fa0a4'; g.beginPath(); g.ellipse(...lenBD(a.x, a.z), a.rx * TI, a.rz * TI, 0, 0, 7); g.fill(); }
  for (const s of SAN) o('#e2d9c2', ...s.slice(1));
  for (const [l, r, ...p] of DUONG) { g.strokeStyle = l === 'dat' ? '#cdb48c' : '#f3ecdb'; g.lineWidth = Math.max(1.5, r * TI); g.beginPath(); p.forEach((q, i) => g[i ? 'lineTo' : 'moveTo'](...lenBD(...q))); g.stroke(); }
  for (const k of bongDe) { if (k.w < 2.5) continue; g.save(); g.translate(...lenBD(k.x, k.z)); g.rotate(-k.g); g.fillStyle = k.w > 3.2 ? '#a5432c' : '#8a7a5a'; g.fillRect(-k.w * TI / 2, -k.d * TI / 2, k.w * TI, k.d * TI); g.restore(); }
}
function veBanDo() {
  bg.drawImage(nen, 0, 0);
  for (const n of nguoi) if (n.ban) { bg.fillStyle = '#2f6fa8'; bg.beginPath(); bg.arc(...lenBD(n.o.position.x, n.o.position.z), 3.4, 0, 7); bg.fill(); }
  const [x, y] = lenBD(toi.o.position.x, toi.o.position.z);
  bg.save(); bg.translate(x, y); bg.rotate(-nhin.a); bg.fillStyle = '#1c1a17'; bg.strokeStyle = '#fff'; bg.lineWidth = 1.5; bg.beginPath(); bg.moveTo(0, -8); bg.lineTo(5, 6); bg.lineTo(-5, 6); bg.closePath(); bg.fill(); bg.stroke(); bg.restore();
}
bd.addEventListener('click', (e) => { const r = bd.getBoundingClientRect(), x = ((e.clientX - r.left) / r.width * 220 - 110) / TI, z = ((e.clientY - r.top) / r.height * 190 - 95) / TI + 3; denNoi([...NOI].sort((a, b) => Math.hypot(a[1] - x, a[2] - z) - Math.hypot(b[1] - x, b[2] - z))[0]); });

// ---------- bóng nắng gần ----------
// Bóng của nhà, cây chỉ vẽ lại khi đi sang chỗ khác, cất vào một ảnh riêng. Mỗi hình chép ảnh đó ra rồi vẽ thêm bóng người.
let bongCu = true, khoBong;
const veBong = ve.shadowMap.render, xoaGoc = ve.clear;
function chepBong(tu, den) {
  const g = ve.getContext(), fb = (t) => ve.properties.get(t).__webglFramebuffer, n = nang.shadow.map.width;
  ve.state.bindFramebuffer(g.READ_FRAMEBUFFER, fb(tu)); ve.state.bindFramebuffer(g.DRAW_FRAMEBUFFER, fb(den));
  g.blitFramebuffer(0, 0, n, n, 0, 0, n, n, g.DEPTH_BUFFER_BIT, g.NEAREST);
  ve.state.bindFramebuffer(g.READ_FRAMEBUFFER, null);
}
ve.shadowMap.render = function (den, c, m) {
  if (c !== canh || !lo.length || !den.includes(nang) || !ve.shadowMap.needsUpdate) return veBong.call(this, den, c, m);
  const n = nang.shadow.mapSize.x, tinh_ = (v) => { for (const q of lo) q.h.castShadow = v && q.bong; }, nguoi_ = [];
  if (bongCu || !nang.shadow.map || khoBong?.width !== n) {
    for (const q of nguoi) if (q.o.visible) { q.o.visible = false; nguoi_.push(q.o); }
    tinh_(true); veBong.call(this, den, c, m); this.needsUpdate = true; for (const o of nguoi_.splice(0)) o.visible = true;
    if (khoBong?.width !== n) { khoBong?.depthTexture.dispose(); khoBong?.dispose(); khoBong = new T.WebGLRenderTarget(n, n, { depthTexture: new T.DepthTexture(n, n, T.UnsignedIntType) }); }
    const cu_ = ve.getRenderTarget(); ve.setRenderTarget(khoBong); ve.setRenderTarget(cu_);
    chepBong(nang.shadow.map, khoBong); bongCu = false;
  }
  // bóng người dùng bản nhẹ; người đứng sau lưng vẫn đổ bóng vào khung hình
  for (const q of nguoi) if (q !== toi && q.nang && q.hien !== false) { const v = q.o.visible; q.o.visible = q.muc > 0; if (q.coXa && q.muc === 2) { q.luoi ??= (() => { const l = []; q.o.traverse((h) => { if (h.isMesh) l.push(h); }); return l; })(); for (const h of q.luoi) h.visible = h.material.name === 'Xa'; } nguoi_.push([q, v]); }
  tinh_(false); ve.clear = () => { chepBong(khoBong, nang.shadow.map); ve.state.bindFramebuffer(ve.getContext().FRAMEBUFFER, ve.properties.get(nang.shadow.map).__webglFramebuffer); };
  try { veBong.call(this, den, c, m); } finally { ve.clear = xoaGoc; tinh_(true); for (const [q, v] of nguoi_) { q.o.visible = v; if (q.coXa && q.muc === 2) for (const h of q.luoi) h.visible = h.material.name !== 'Xa'; } }
};

// Vẽ thử một lần mọi thứ trong lúc còn màn chờ, để ảnh và chương trình tô lên card hết, đi trong làng không bị khựng.
async function lamNong() {
  const g = ve.getContext(), px = new Uint8Array(4), anh_ = new Set(), nghi = () => new Promise((r) => setTimeout(r, 0));
  canh.traverse((h) => { for (const m of [h.material].flat()) if (m) for (const t of Object.values(m)) if (t?.isTexture && t.image && (t.image.complete ?? true)) anh_.add(t); });
  let k = 0; for (const t of anh_) { ve.initTexture(t); if (++k % 6 === 0) { g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, px); await nghi(); } }
  const cu_ = []; canh.traverse((h) => { cu_.push([h, h.visible, h.frustumCulled]); h.visible = true; h.frustumCulled = false; });
  canh.updateMatrixWorld(true);
  // dịch các chương trình tô song song; phải đặt đúng khung vẽ thì mới ra đúng bản cần dùng
  if (hau && net) { hau.datCo(); ve.setRenderTarget(hau.anh); } performance.mark('lenCard'); const dich = ve.compileAsync(canh, may); ve.setRenderTarget(null); await dich.catch(() => {}); performance.mark('dich');
  ve.shadowMap.needsUpdate = true; bongCu = true;
  if (hau && net) hau.ve1(canh, may, false); else ve.render(canh, may);
  g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, px);
  for (const [h, v, c] of cu_) { h.visible = v; h.frustumCulled = c; } bongCu = true; await nghi();
}

// ---------- vòng lặp ----------
const muc = new T.Vector3(), tam = new T.Vector3(), denCot = [], bongO = new T.Vector3(1e9, 0, 0);
const khungNhin = new T.Frustum(), maNhin = new T.Matrix4(), cau = new T.Sphere(new T.Vector3(), 1.25);
const dong = [troi, nang, nang.target, vom, ...denDem];
let noiNuoc, cu = 0, khung = 0, dem = 0, tich = 0, coBuoc = 0;
function buoc(dt) {
  const p = toi.o.position;
  let x = (phim.has('KeyD') || phim.has('ArrowRight')) - (phim.has('KeyA') || phim.has('ArrowLeft')) + can.x, z = (phim.has('KeyS') || phim.has('ArrowDown')) - (phim.has('KeyW') || phim.has('ArrowUp')) + can.y;
  const l = Math.hypot(x, z), di = l > .1, v = di ? (phim.has('ShiftLeft') || phim.has('ShiftRight') || Math.hypot(can.x, can.y) > .95 ? 5.2 : 2.1) : 0;
  if (di) {
    const s = Math.sin(nhin.a), c = Math.cos(nhin.a), dx = (x * c + z * s) / l, dz = (-x * s + z * c) / l, cuX = p.x, cuZ = p.z;
    p.x = kep(p.x + dx * v * dt, -BIEN.x, BIEN.x); p.z = kep(p.z + dz * v * dt, -88, BIEN.z);
    day(p, .28);
    if (sanTai(p.x, p.z, p.y) < -.35) { p.x = cuX; p.z = cuZ; }
    toi.huong = Math.atan2(dx, dz);
  }
  const d = ((toi.huong - toi.o.rotation.y + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI;
  toi.o.rotation.y += d * Math.min(1, dt * 10);
  const h = sanTai(p.x, p.z, p.y);
  if (duoiDat && phim.has('Space')) { vy = 4.4; duoiDat = false; }
  vy -= 12 * dt; p.y += vy * dt;
  if (p.y <= h || (duoiDat && p.y - h < .3)) { p.y = p.y < h ? Math.min(h, p.y + Math.max(dt * 3.5, -vy * dt)) : Math.max(h, p.y - dt * 3.5); if (p.y >= h - .001) vy = 0; duoiDat = true; vy = Math.max(vy, -.5); } else duoiDat = false;
  toi.chay(dt, v); (toi.dauTai ??= new T.Vector3()).set(p.x, p.y + 1.55, p.z);
  // nhiều nhất bấy nhiêu người ở bản đầy đủ cùng lúc, chọn những người gần nhất
  for (const n of nguoi) n.xa = Math.hypot(n.o.position.x - p.x, n.o.position.z - p.z) - (n.muc === 2 ? .8 : 0);
  const dau = nguoi.filter((n) => n !== toi && n.coXa && n.xa < 9).sort((a, b) => a.xa - b.xa), chan = dau[[4, 6, 10][net]]?.xa ?? 9;
  for (const n of nguoi) {
    if (n === toi) continue;
    const q = n.o.position, xa = Math.hypot(q.x - p.x, q.z - p.z);
    // mô hình người thật nặng khoảng 200 nghìn tam giác: đứng xa thì bỏ bóng, xa nữa thì ẩn
    n.o.visible = n.hien = xa < (n.nang ? 60 : 130);
    if (n.nang) { // người chi tiết: ở xa thì dùng bản nhẹ; bóng chỉ đổ khi ở gần
      const muc = n.xa < (n.coXa ? chan : 9) ? 2 : xa < 18 ? 1 : 0;
      if (n.muc !== muc) { n.muc = muc; n.o.traverse((h) => { if (!h.isMesh) return; const nho = /^(Mat|Mi|May)$/.test(h.material.name), nhe = h.material.name === 'Xa'; h.castShadow = muc > 0 && !nho; h.visible = n.coXa ? nhe === (muc < 2) : muc > 0 || !nho; }); }
    }
    if (!n.o.visible) continue;
    n.nhinVao = xa < 4.5 ? toi.dauTai : null;
    if (n.duong) {
      const [tx, tz] = n.duong[n.i], ex = tx - q.x, ez = tz - q.z, L = Math.hypot(ex, ez), dung = xa < 1.2;
      if (L < .4) n.i = (n.i + 1) % n.duong.length; else if (!dung) { q.x += ex / L * n.toc * dt; q.z += ez / L * n.toc * dt; }
      n.huong = Math.atan2(ex, ez); q.y = sanTai(q.x, q.z, q.y + .3); n.chay(dt, dung ? 0 : n.toc);
    } else { n.goc0 ??= n.huong; if (q.y === 0) q.y = sanTai(q.x, q.z, .6); const gan = xa < 5; n.huong = gan && n.ban ? Math.atan2(p.x - q.x, p.z - q.z) : n.goc0; n.chay(dt, 0, n.ban && xa < 7 && xa > 2.2); }
    const e = ((n.huong - n.o.rotation.y + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI;
    n.o.rotation.y += e * Math.min(1, dt * 5);
  }
}
function datMay(dt) {
  const p = toi.o.position; muc.set(p.x, p.y + 1.42 + kep((nhin.xa - 8) * .02, 0, 1), p.z);
  const cb = Math.cos(nhin.b), h = tam.set(Math.sin(nhin.a) * cb, Math.sin(nhin.b), Math.cos(nhin.a) * cb);
  let xa = nhin.xa;
  if (nhin.xa < 9) for (let i = 1; i <= 24; i++) { const t = nhin.xa * i / 24; if (biChan(muc.x + h.x * t, muc.y + h.y * t, muc.z + h.z * t)) { xa = Math.max(.7, t - .35); break; } }
  nhin.xaNay += (xa - nhin.xaNay) * (dt ? Math.min(1, dt * (xa < nhin.xaNay ? 20 : 5)) : 1);
  may.position.copy(muc).addScaledVector(h, nhin.xaNay);
  may.position.y = Math.max(may.position.y, lom(may.position.x, may.position.z) + .25);
  may.lookAt(muc);
  toi.o.visible = nhin.xaNay > .9;
}
function veKhung() {
  const p = toi.o.position;
  if (Math.hypot(p.x - coBuoc.x, p.z - coBuoc.z) > 3 || !oCo.daXet || oCo.daXet !== net + 1) { const tam_ = [26, 44, 70][net], ti = [.35, .7, 1][net]; for (const c of oCo) { const d = Math.max(Math.abs(c.x - p.x), Math.abs(c.z - p.z)) - 8; c.h.visible = d < tam_ * (c.loai ? 1.7 : 1); c.h.count = Math.ceil(c.n * (c.loai ? 1 : ti)); } coBuoc = { x: p.x, z: p.z }; oCo.daXet = net + 1; }
  locLo();
  // bóng đổ đi theo người, nhảy từng nấc để khỏi rung
  const nac = nang.shadow.camera.right * 2 / nang.shadow.mapSize.x * 32;
  tam.set(Math.round(p.x / nac) * nac, 0, Math.round(p.z / nac) * nac);
  nang.target.position.copy(tam); nang.position.copy(tam).addScaledVector(huongNang, 120);
  if (luonBong || !tam.equals(bongO)) bongCu = true; bongO.copy(tam); luonBong = false; ve.shadowMap.autoUpdate = false; ve.shadowMap.needsUpdate = true;
  if (gioNay === 'dem') { denCot.sort((a, b) => (a[0] - p.x) ** 2 + (a[2] - p.z) ** 2 - (b[0] - p.x) ** 2 - (b[2] - p.z) ** 2); denDem.forEach((d, i) => { d.position.set(...denCot[i]); d.intensity = 46; }); } else for (const d of denDem) d.intensity = 0;
  troi.position.copy(may.position);
  if (noiNuoc) { noiNuoc.offset.x = gio.value * .012; noiNuoc.offset.y = gio.value * .008; }
  if (SANG_MOI) { // mắt quen dần với chỗ tối: đứng dưới mái thì ảnh sáng lên một chút
    const m = GIO[gioNay].phoi * (1 + .5 * (1 - Math.min(1, (thayTroi(p.x, p.z) + thayTroi(may.position.x, may.position.z)) * .62)));
    ve.toneMappingExposure += (m - ve.toneMappingExposure) * .06;
  }
  // ai ở ngoài khung nhìn thì không vẽ, bóng của họ vẫn đổ (xem veBong)
  may.updateMatrixWorld(); khungNhin.setFromProjectionMatrix(maNhin.multiplyMatrices(may.projectionMatrix, may.matrixWorldInverse));
  for (const n of nguoi) if (n !== toi) { cau.center.copy(n.o.position); cau.center.y += .95; n.khuat = !khungNhin.intersectsSphere(cau); n.o.visible = n.hien !== false && !n.khuat; }
  // chỉ tính lại vị trí của thứ có chuyển động
  for (const h of dong) h.updateMatrixWorld(); for (const n of nguoi) if (n.o.visible || n.muc > 0) n.o.updateMatrixWorld();
  if (hau && net) hau.ve1(canh, may, gioNay === 'dem'); else ve.render(canh, may);
}
function nhan() {
  for (const n of nguoi) if (n.nhan) { tam.copy(n.o.position); tam.y += 1.95; const xa = tam.distanceTo(may.position); tam.project(may); const h = tam.z < 1 && xa < 26 && n.o.visible; n.nhan.style.display = h ? '' : 'none'; if (h) n.nhan.style.transform = `translate(${(tam.x + 1) / 2 * innerWidth}px,${(1 - tam.y) / 2 * innerHeight}px) translate(-50%,-100%)`; }
  const gan = NOI.map((n) => [Math.hypot(n[1] - toi.o.position.x, n[2] - toi.o.position.z), n[0]]).sort((a, b) => a[0] - b[0])[0];
  if (gan[0] < 11 && gan[1] !== noiCu) baoNoi(noiCu = gan[1]);
}
let chamLien = 0;
function lap(t) {
  const thuc = Math.min(.25, (t - cu) / 1000 || .016), dt = Math.min(.05, thuc); cu = t; khung++;
  gio.value += dt; buoc(dt); datMay(dt); veKhung();
  if (khung % 3 === 0) { veBanDo(); nhan(); }
  dem++; tich += thuc;
  if (tich > 1) { const f = dem / tich; $('#fps').textContent = `${f.toFixed(0)} hình/s`; giuMuot(f); chamLien = f < 28 ? chamLien + 1 : 0; if (chamLien > 4 && net && !tuChon) { datDoHoa(net - 1); chamLien = 0; } dem = tich = 0; }
}

let tuChon = false;
(async () => {
  try { const n = localStorage.getItem('lang-mau-net'); if (n !== null) { net = +n; tuChon = true; } } catch { /* riêng tư */ }
  const bao = (v) => { $('#cho-thanh').value = v; };
  await dungLang((v) => bao(v * .7));
  noiNuoc = dungDat(BAN_MOI && await taiNen()); bao(.8);
  trongCo(); if (BAN_MOI) await trongCayXa(); bao(.88);
  veNen();
  const [n, soThat] = await moiNguoi(); toi = n; bao(.97);
  nho.get('do-vat/duong-pho/cot-dien-que');
  for (let i = 0; i < 9; i++) denCot.push([-96 + i * 25, 6.5, 2.4]);
  denCot.push([-1.2, 6.5, -22], [-1.2, 6.5, 26], [-1.2, 6.5, 56], [-28, 6.5, 49], [-55, 6.5, 49], [-82, 6.5, 49], [25, 4.8, 22], [39, 4.8, 22], [12, 2.9, -8], [23, 2.9, -8], [33.4, 2.9, -8], [-32, 2.6, 30.6]);
  for (const q of NOI) { const b = document.createElement('button'); b.textContent = q[0]; b.onclick = () => denNoi(q); $('#ds-noi').append(b); }
  $('#mo-noi').onclick = (e) => e.currentTarget.setAttribute('aria-expanded', e.currentTarget.getAttribute('aria-expanded') !== 'true');
  if (innerWidth < 720) $('#mo-noi').click();
  document.querySelectorAll('[data-gio]').forEach((b) => { b.onclick = () => datGio(b.dataset.gio); });
  document.querySelectorAll('[data-net]').forEach((b) => { b.onclick = () => { tuChon = true; datDoHoa(+b.dataset.net, true); }; });
  if (SANG_MOI) { // đo ánh trời một lần rồi mới gắn vào vật liệu
    for (const h of canh.children) if (lo.some((c) => c.h === h)) tinh.add(h);
    doTroi(ve, canh, tinh); ganVatLieu(canh);
  }
  canh.updateMatrixWorld(true); canh.matrixWorldAutoUpdate = false;
  datDoHoa(net); datGio('sang');
  denNoi(NOI[0]); nhin.a = 0; toi.huong = toi.o.rotation.y = Math.PI; datMay(0);
  try { const c = JSON.parse(sessionStorage.getItem('lang-mau-ngat')); if (c?.p && Date.now() - c.luc < 60000 && !c.xong) { if (c.net !== net) datDoHoa(c.net); toi.o.position.set(...c.p); nhin.a = c.a; if (c.gio !== 'sang') datGio(c.gio); datMay(0); sessionStorage.setItem('lang-mau-ngat', JSON.stringify({ ...c, xong: true })); } } catch { /* riêng tư */ }
  globalThis.LANG = { T, ve, canh, may, toi, nhin, nguoi, denNoi, NOI, datGio, datDoHoa, buoc, datMay, veKhung, nhan, veBanDo, sanTai, day, themDong, phim, cham, san, soThat, hau, tinh, lo, vatLieu: moiVatLieu };
  const dongNguoi = +new URLSearchParams(location.search).get('dong'), dongThat = +new URLSearchParams(location.search).get('that'); if (dongNguoi || dongThat) { const xep = await themDong(Math.min(150, dongNguoi), Math.min(100, dongThat)); globalThis.LANG.xepDong = xep; }
  await xongAnh; await lamNong();
  $('#cho').classList.add('xong'); moLuc = performance.now(); performance.mark('xongMo');
  if (!new URLSearchParams(location.search).has('dung')) ve.setAnimationLoop(lap);
})().catch((e) => { console.error(e); $('#cho-chu').textContent = `Không tải được làng: ${e.message}. Hãy mở bằng mo-trang-xem.bat rồi vào mục Làng mẫu.`; });
