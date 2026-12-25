import * as T from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { Sky } from 'three/addons/objects/Sky.js';
import * as SK from 'three/addons/utils/SkeletonUtils.js';
import { AO, BIEN, DAN, DO, DUONG, HANG_RAO, KENH, NOI, RUONG, SAN, VAI, VIA_HE } from './mat-bang.js';
import { GOC, anh, coLa, datNet, gio, moiVatLieu, vatLieu, vatLieuCo, vatLieuDat, xuyenLa } from './vat-lieu.js';

const $ = (s) => document.querySelector(s), RAD = Math.PI / 180, RONG = 320;
const so = (n) => { const x = Math.sin(n * 127.1) * 43758.5453; return x - Math.floor(x); };
const kep = (v, a, b) => Math.min(b, Math.max(a, v));

const canvas = $('#c'), ve = new T.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
ve.toneMapping = T.ACESFilmicToneMapping;
ve.shadowMap.enabled = true;
ve.shadowMap.type = T.PCFShadowMap;
datNet(Math.min(8, ve.capabilities.getMaxAnisotropy()));
const canh = new T.Scene(), may = new T.PerspectiveCamera(58, 1, .12, 900);
canh.fog = new T.Fog('#c5d2d8', 70, 330);

// ---------- trời và nắng ----------
const troi = new Sky(), nang = new T.DirectionalLight(), vom = new T.HemisphereLight();
troi.scale.setScalar(800);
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
  xuyenLa.value.set(d.nang).multiplyScalar(d.la);
  vatLieu('den').emissiveIntensity = dem ? 5 : .25;
  vatLieu('kinh').emissive.set(dem ? '#6b4a1e' : '#000');
  document.querySelectorAll('[data-gio]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.gio === g));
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
  const N = 2048, tao = () => { const c = document.createElement('canvas'); c.width = c.height = N; const g = c.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, N, N); g.setTransform(N / RONG, 0, 0, N / RONG, N / 2, N / 2); g.lineCap = g.lineJoin = 'round'; g.globalCompositeOperation = 'lighter'; return [c, g]; };
  const [c1, a] = tao(), [c2, b] = tao();
  const MAU = { dat: [a, '#f00', 1.1], xi: [a, '#0f0', .3], nhua: [a, '#00f', .3], gach: [b, '#f00', .15] };
  const mo = (g, m) => { g.filter = `blur(${m * N / RONG}px)`; };
  for (const [l, r, ...p] of DUONG) { const [g, m, k] = MAU[l]; mo(g, k); g.strokeStyle = m; g.lineWidth = r; g.beginPath(); p.forEach((q, i) => g[i ? 'lineTo' : 'moveTo'](...q)); g.stroke(); if (l !== 'dat') { mo(a, 1); a.strokeStyle = '#a00'; a.lineWidth = r + 1.6; a.beginPath(); p.forEach((q, i) => a[i ? 'lineTo' : 'moveTo'](...q)); a.stroke(); } }
  for (const [l, x0, z0, x1, z1] of SAN) { const [g, m, k] = MAU[l]; mo(g, k); g.fillStyle = m; g.fillRect(x0, z0, x1 - x0, z1 - z0); }
  mo(b, .9); b.fillStyle = '#00f';
  for (const r of RUONG) b.fillRect(r[0], r[1], r[2] - r[0], r[3] - r[1]);
  b.fillRect(-160, KENH.z - KENH.rong / 2 - .4, 320, KENH.rong + .8);
  for (const q of AO) { b.beginPath(); b.ellipse(q.x, q.z, q.rx + .5, q.rz + .5, 0, 0, 7); b.fill(); }
  mo(b, .55); b.fillStyle = '#0b0';
  for (const o of bongDe) { b.save(); b.translate(o.x, o.z); b.rotate(-o.g); b.fillRect(-o.w / 2, -o.d / 2, o.w, o.d); b.restore(); }
  return [c1, c2].map((c) => { const t = new T.CanvasTexture(c); t.flipY = false; t.anisotropy = 4; return t; });
}
const bongDe = [];
let docNen; // mặt nạ để biết chỗ nào mọc cỏ
function dungDat() {
  const [m1, m2] = matNa(), n = 190, g = new T.PlaneGeometry(RONG, RONG, n, n).rotateX(-Math.PI / 2), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); p.setY(i, lom(x, z)); }
  g.computeVertexNormals();
  const dat = new T.Mesh(g, vatLieuDat(m1, m2, RONG));
  dat.receiveShadow = true;
  canh.add(dat);
  const xa = new T.Mesh(new T.RingGeometry(150, 700, 48).rotateX(-Math.PI / 2), new T.MeshLambertMaterial({ color: '#6d7a3c' }));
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
  const vl = vatLieuCo(), co = coLa(false), lua = coLa(true), C = 16, m = new T.Matrix4(), q = new T.Quaternion(), e = new T.Euler(), mau = new T.Color();
  for (let cx = -144; cx < 144; cx += C) for (let cz = -144; cz < 144; cz += C) {
    const ds = [[], []];
    for (let i = 0; i < 1500; i++) {
      const x = cx + so(cx * 3.1 + cz * 7.7 + i) * C, z = cz + so(cx * 5.3 + cz * 1.9 + i * 1.7) * C;
      if (Math.abs(x) > 150 || Math.abs(z) > 150) continue;
      if (docNen(x, z) < 50 && lom(x, z) > -.05) ds[0].push([x, z]);
    }
    for (let x = cx; x < cx + C; x += .52) for (let z = cz; z < cz + C; z += .42) if (RUONG.some((r) => quaO(x, z, r, -1))) ds[1].push([x + so(x + z * 9) * .12, z + so(z + x * 7) * .1]);
    ds.forEach((d, loai) => {
      if (!d.length) return;
      const h = new T.InstancedMesh(loai ? lua : co, vl, d.length);
      d.forEach(([x, z], i) => {
        const r = so(x * 13.7 + z * 3.3), s = loai ? .9 + r * .3 : .55 + r * r * 1.5;
        m.compose(new T.Vector3(x, loai ? -.27 : 0, z), q.setFromEuler(e.set(0, r * 40, 0)), new T.Vector3(s, s, s));
        h.setMatrixAt(i, m);
        h.setColorAt(i, loai ? mau.setHSL(.2 + r * .025, .52, .3 + r * .06) : mau.setHSL(.19 + r * .05, .42, .2 + r * .1));
      });
      h.receiveShadow = true; h.visible = false;
      h.computeBoundingSphere();
      canh.add(h);
      oCo.push({ h, x: cx + C / 2, z: cz + C / 2, loai, n: d.length });
    });
  }
}

// ---------- tải mô hình ----------
const taiGLB = new GLTFLoader(), nho = new Map();
// Ảnh trong .glb không cần tải: vật liệu lấy theo tên từ bộ dùng chung.
taiGLB.register((p) => ({ name: 'BO_ANH', loadMaterial: (i) => (p.json.materials[i].name && !p.options.giuVatLieu && p.json.asset.generator === 'BlenderAI lang-mau' ? Promise.resolve(vatLieu(p.json.materials[i].name)) : null) }));
const layMoHinh = (f) => { if (!nho.has(f)) nho.set(f, taiGLB.loadAsync(`${GOC}mo-hinh/${f}.glb`)); return nho.get(f); };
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

async function dungLang(bao) {
  const nhom = new Map(), them = (f, x, z, g, s = 1, hinh, sx = 1) => { if (!nhom.has(f)) nhom.set(f, []); nhom.get(f).push({ x, z, g: g * RAD, s, hinh, sx }); };
  for (const d of DO) them(...d);
  for (const [k, x0, z0, x1, z1] of HANG_RAO) { const L = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.round(L / 3)); for (let i = 0; i < n; i++) them(`do-vat/cong-trinh-do/${k}`, x0 + (x1 - x0) * (i + .5) / n, z0 + (z1 - z0) * (i + .5) / n, -Math.atan2(z1 - z0, x1 - x0) / RAD, 1, null, L / n / 3); }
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
      // chia theo ô 64 m để phần khuất sau lưng không phải vẽ
      const oNho = new Map();
      for (const o of ds) { const k = ds.length > 3 ? `${Math.floor(o.x / 64)},${Math.floor(o.z / 64)}` : ''; if (!oNho.has(k)) oNho.set(k, []); oNho.get(k).push(o); }
      for (const ds of oNho.values()) {
      const i = new T.InstancedMesh(h.geometry, h.material, ds.length);
      ds.forEach((o, k) => i.setMatrixAt(k, m.compose(v.set(o.x, 0, o.z), q.setFromAxisAngle(truc, o.g), new T.Vector3(o.s * o.sx, o.s, o.s)).multiply(h.matrixWorld)));
      i.castShadow = ten !== 'den'; i.receiveShadow = true;
      i.computeBoundingSphere();
      canh.add(i);
      }
    });
    bao(++xong / nhom.size);
  }));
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
class Nguoi {
  constructor(g, clips, x, z, huong, ten) {
    this.o = new T.Group(); this.o.add(g); this.o.position.set(x, 0, z); this.huong = huong; this.o.rotation.y = huong; this.pha = so(x + z) * 6; this.v = 0;
    g.traverse((h) => { if (h.isMesh) { h.castShadow = h.receiveShadow = true; h.frustumCulled = !h.isSkinnedMesh; } });
    if (clips?.length) {
      this.tron = new T.AnimationMixer(g); this.dt = {};
      for (const [k, t] of [['dung', 'Dung tho'], ['di', 'Di bo'], ['vay', 'Vay tay']]) { const c = clips.find((q) => q.name === t); if (c) this.dt[k] = this.tron.clipAction(c); }
      this.doi('dung');
    } else for (const t of ['tay-trai', 'tay-phai', 'chan-trai', 'chan-phai']) this[t] = g.getObjectByName(t);
    if (ten) { this.nhan = document.createElement('span'); this.nhan.textContent = ten; $('#ten-nguoi').append(this.nhan); }
    canh.add(this.o); nguoi.push(this);
  }
  doi(k) { if (!this.dt[k] || this.dang === k) return; this.dt[this.dang]?.fadeOut(.25); this.dt[this.dang = k].reset().fadeIn(.25).play(); }
  chay(dt, v, vay) {
    this.v += (v - this.v) * Math.min(1, dt * 10);
    if (this.tron) { this.doi(this.v > .25 ? 'di' : vay && this.dt.vay ? 'vay' : 'dung'); if (this.dt.di) this.dt.di.timeScale = kep(this.v / 1.35, .6, 2.6); this.tron.update(dt); return; }
    this.pha += dt * (this.v > .1 ? 2.2 + this.v * 2.4 : 1.4);
    const s = Math.sin(this.pha), b = kep(this.v / 1.6, 0, 1) * .55 + kep((this.v - 2) / 3, 0, 1) * .35, tho = Math.sin(this.pha * .8) * .02;
    if (!this['chan-trai']) return;
    this['chan-trai'].rotation.x = s * b; this['chan-phai'].rotation.x = -s * b;
    this['tay-trai'].rotation.x = -s * b * .8 + tho; this['tay-phai'].rotation.x = s * b * .8 - tho;
    this['tay-phai'].rotation.z = vay ? -2.5 + Math.sin(this.pha * 4) * .25 : -.03; this['tay-trai'].rotation.z = .03;
    this.o.children[0].position.y = Math.abs(Math.cos(this.pha)) * b * .05;
  }
}
const LANG = 'nhan-vat/lang-que/', THAT = 'nhan-vat/nguoi-that/';
async function moiNguoi() {
  // Bốn chỗ dành cho người thật. Mô hình chỉ có trên máy của chủ dự án; không có thì dùng người làng đứng thay.
  let cho = {};
  try { const r = await fetch(`${GOC}mo-hinh/${THAT}cho-dung.json`); if (r.ok) cho = await r.json(); } catch { /* không có thì thôi */ }
  const thay = { 'nguoi-choi': 'anh-tho', 'ban-1': 'hoc-sinh', 'ban-2': 'chu-xe-om', 'ban-3': 'anh-tho' };
  let toi, soThat = 0;
  for (const [vai, [x, z, g, nhan]] of Object.entries(VAI)) {
    const that = Object.entries(cho).find(([, c]) => c.vai === vai);
    let h, clips, ten = nhan;
    if (that) try { const r = await layMoHinh(THAT + that[0]); h = SK.clone(r.scene); clips = r.animations; ten = that[1].ten; soThat++; const q = NOI.find((o) => o[0] === `Nhà ${nhan[0].toLowerCase()}${nhan.slice(1)}`); if (q) q[0] = `Nhà ${ten}`; } catch { /* dùng người thay */ }
    h ??= (await layMoHinh(LANG + thay[vai])).scene.clone();
    const n = new Nguoi(h, clips, x, z, g * RAD, vai === 'nguoi-choi' ? '' : ten);
    n.nang = !!clips;
    if (vai === 'nguoi-choi') toi = n; else n.ban = true;
  }
  await Promise.all(DAN.map(async ([f, x, z, g, ...duong]) => { const n = new Nguoi((await layMoHinh(LANG + f)).scene.clone(), null, x, z, g * RAD); n.duong = duong.length ? duong : null; n.i = 0; n.toc = .9 + so(x) * .4; }));
  return [toi, soThat];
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

let net = 1, noiCu = '';
function datDoHoa(n, nguoiChon) {
  net = n;
  if (nguoiChon) try { localStorage.setItem('lang-mau-net', n); } catch { /* riêng tư */ }
  ve.setPixelRatio(Math.min(devicePixelRatio, [.8, 1.25, 2][n]));
  const co = [1024, 2048, 4096][n], r = [26, 42, 60][n];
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

// ---------- vòng lặp ----------
const muc = new T.Vector3(), tam = new T.Vector3(), denCot = [], bongO = new T.Vector3(1e9, 0, 0);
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
  toi.chay(dt, v);
  for (const n of nguoi) {
    if (n === toi) continue;
    const q = n.o.position, xa = Math.hypot(q.x - p.x, q.z - p.z);
    // mô hình người thật nặng khoảng 200 nghìn tam giác: đứng xa thì bỏ bóng, xa nữa thì ẩn
    n.o.visible = xa < (n.nang ? 60 : 130);
    if (n.nang && n.bong !== xa < 18) { n.bong = xa < 18; n.o.traverse((h) => { if (h.isMesh) h.castShadow = n.bong; }); }
    if (!n.o.visible) continue;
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
  // bóng đổ đi theo người, nhảy từng nấc để khỏi rung
  const nac = nang.shadow.camera.right * 2 / nang.shadow.mapSize.x * 8;
  tam.set(Math.round(p.x / nac) * nac, 0, Math.round(p.z / nac) * nac);
  nang.target.position.copy(tam); nang.position.copy(tam).addScaledVector(huongNang, 120);
  ve.shadowMap.autoUpdate = false; ve.shadowMap.needsUpdate = luonBong || !tam.equals(bongO) || (khung & 1) === 0; bongO.copy(tam); luonBong = false;
  if (gioNay === 'dem') { denCot.sort((a, b) => (a[0] - p.x) ** 2 + (a[2] - p.z) ** 2 - (b[0] - p.x) ** 2 - (b[2] - p.z) ** 2); denDem.forEach((d, i) => { d.position.set(...denCot[i]); d.intensity = 46; }); } else for (const d of denDem) d.intensity = 0;
  troi.position.copy(may.position);
  if (noiNuoc) { noiNuoc.offset.x = gio.value * .012; noiNuoc.offset.y = gio.value * .008; }
  ve.render(canh, may);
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
  if (tich > 1) { const f = dem / tich; $('#fps').textContent = `${f.toFixed(0)} hình/s`; chamLien = f < 28 ? chamLien + 1 : 0; if (chamLien > 4 && net && !tuChon) { datDoHoa(net - 1); chamLien = 0; } dem = tich = 0; }
}

let tuChon = false;
(async () => {
  try { const n = localStorage.getItem('lang-mau-net'); if (n !== null) { net = +n; tuChon = true; } } catch { /* riêng tư */ }
  const bao = (v) => { $('#cho-thanh').value = v; };
  await dungLang((v) => bao(v * .7));
  noiNuoc = dungDat(); bao(.8);
  trongCo(); bao(.88);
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
  datDoHoa(net); datGio('sang');
  denNoi(NOI[0]); nhin.a = 0; toi.huong = toi.o.rotation.y = Math.PI; datMay(0);
  globalThis.LANG = { T, ve, canh, may, toi, nhin, nguoi, denNoi, NOI, datGio, datDoHoa, buoc, datMay, veKhung, nhan, veBanDo, sanTai, day, phim, cham, san, soThat, vatLieu: moiVatLieu };
  $('#cho').classList.add('xong');
  if (!new URLSearchParams(location.search).has('dung')) ve.setAnimationLoop(lap);
})().catch((e) => { console.error(e); $('#cho-chu').textContent = `Không tải được làng: ${e.message}. Hãy mở bằng mo-trang-xem.bat rồi vào mục Làng mẫu.`; });
