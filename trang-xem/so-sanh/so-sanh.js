// Đặt mô hình cũ và bản làm đẹp cạnh nhau, cùng ánh sáng. Chỉ vẽ lại khi có gì đó thay đổi.
import * as T from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const $ = (id) => document.getElementById(id);
const MAU = {
  xe: { cu: 'thuong-hieu/o-to-pho-thong/canh-dieu', moi: 'thuong-hieu/ban-dep/canh-dieu-dep', cach: 1.55, cao: 1.95, bong: 5,
    goc: { chung: [[-.9, 1.95, 8.2], [0, .62, 0]], can: [[-.55, 1.0, 4.35], [1.3, .62, 1.2]], trong: [[-.45, 1.45, .35], [1.6, .88, .15]], sau: [[5.4, 2.0, -6.2], [0, .6, 0]] } },
  quan: { cu: 'thuong-hieu/ca-phe/suong-som', moi: 'thuong-hieu/ban-dep/suong-som-dep', cach: 3.7, cao: 10, bong: 13,
    goc: { chung: [[-2.5, 3.6, 24], [0, 4.1, 0]], can: [[2.0, 1.7, 11.4], [3.85, 1.75, 3.5]], trong: [[2.15, 1.75, 3.55], [4.7, 1.45, .2]], sau: [[17, 11, -15], [0, 3.4, 0]] } },
};
// nền trời: đỉnh, chân trời, đất; nắng: màu, độ mạnh, hướng; mt: độ mạnh ánh sáng môi trường; den: độ mạnh đèn trong mô hình
const GIO = {
  ngay: { troi: ['#2a68b8', '#bcd9f0', '#8b8a84'], may: 1, nang: ['#fff1dc', 3.3, [-5, 8, 6.5]], mt: 1.05, den: .6, phoi: .92 },
  chieu: { troi: ['#6d7fae', '#ffc48c', '#77685e'], may: .8, nang: ['#ffb070', 3.1, [-8, 3.6, 6]], mt: .9, den: 1.1, phoi: .95 },
  toi: { troi: ['#0d1836', '#37456f', '#1d2130'], may: .25, nang: ['#90a9ec', 1.1, [6, 8, 5]], mt: .7, den: 1.5, phoi: 1.2 },
};
const HANG = [['canh-dieu', 'Cánh Diều', '#2f7fd1', '#ffd23f'], ['la-co', 'Lá Cọ', '#0f5c46', '#f3b23c'], ['ca-com', 'Cá Cơm', '#ff7d5c', '#17405a'], ['nep-nha', 'Nếp Nhà', '#f7f2ea', '#2e4a3f']];

const ve = new T.WebGLRenderer({ canvas: $('c'), antialias: true, powerPreference: 'high-performance' });
ve.shadowMap.enabled = true;
ve.shadowMap.type = T.PCFShadowMap;
ve.shadowMap.autoUpdate = false;
ve.toneMapping = T.ACESFilmicToneMapping;
const canh = new T.Scene(), may = new T.PerspectiveCamera(32, 1, .05, 300), dk = new OrbitControls(may, ve.domElement);
dk.enableDamping = true;
dk.maxPolarAngle = 1.55;
dk.minDistance = .4;
dk.maxDistance = 45;
const nang = new T.DirectionalLight();
nang.castShadow = true;
nang.shadow.mapSize.set(2048, 2048);
nang.shadow.bias = -.0003;
nang.shadow.normalBias = .02;
nang.shadow.radius = 3;
canh.add(nang, nang.target);

/* ----- Bầu trời, và khu phố giả chỉ dùng để phản chiếu lên sơn xe và kính ----- */
const vom = new T.Mesh(new T.SphereGeometry(140, 48, 32), new T.ShaderMaterial({
  side: T.BackSide, depthWrite: false, uniforms: { a: { value: new T.Color() }, b: { value: new T.Color() }, d: { value: new T.Color() }, may: { value: 1 }, nang: { value: new T.Vector3() }, mauNang: { value: new T.Color() } },
  vertexShader: 'varying vec3 h; void main() { h = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
  fragmentShader: `varying vec3 h; uniform vec3 a, b, d, nang, mauNang; uniform float may;
    float r(vec2 p) { return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5); }
    float n(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(r(i), r(i + vec2(1, 0)), f.x), mix(r(i + vec2(0, 1)), r(i + 1.), f.x), f.y); }
    void main() { vec3 q = normalize(h); float y = q.y; vec3 c = mix(b, a, pow(clamp(y, 0., 1.), .55));
      vec2 p = q.xz / (max(y, 0.) + .18) * 1.6; float m = n(p) * .55 + n(p * 2.3 + 7.) * .3 + n(p * 5.1) * .15;
      c = mix(c, mix(b, vec3(1.), .55), smoothstep(.5, .78, m) * may * smoothstep(.02, .25, y) * .8);
      c += mauNang * pow(max(dot(q, nang), 0.), 220.) * 1.5;
      c = mix(c, d, smoothstep(0., -.03, y));
      gl_FragColor = vec4(c, 1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`,
}));
canh.add(vom);
const pho = new T.Scene(), vomPho = new T.Mesh(vom.geometry, vom.material), nhaPho = [];
pho.add(vomPho);
for (let i = 0; i < 22; i++) {
  const g = i / 22 * Math.PI * 2, r = 17 + (i * 7 % 5) * 1.6, c = 3 + (i * 13 % 7) * 1.1;
  if (Math.abs(Math.sin(g * .5 + .4)) < .25) continue; // chừa một khoảng trống cho trời rọi vào
  const m = new T.Mesh(new T.BoxGeometry(4.6, c, 4), new T.MeshBasicMaterial());
  m.position.set(Math.cos(g) * r, c / 2 - 1, Math.sin(g) * r);
  m.lookAt(0, m.position.y, 0);
  m.userData.sang = .16 + (i * 11 % 6) * .055;
  nhaPho.push(m);
  pho.add(m);
}
const datPho = new T.Mesh(new T.CircleGeometry(120, 32).rotateX(-Math.PI / 2), new T.MeshBasicMaterial());
datPho.position.y = -.9;
pho.add(datPho);
const loc = new T.PMREMGenerator(ve);
let moiTruong;

const datVL = new T.MeshStandardMaterial({ roughness: 1, color: '#ffffff' });
const dat = new T.Mesh(new T.CircleGeometry(130, 64).rotateX(-Math.PI / 2), datVL);
dat.receiveShadow = true;
canh.add(dat);

/* ----- Mô hình ----- */
const nhom = { xe: new T.Group(), quan: new T.Group() }, daTai = {}, tt = { mau: 'xe', gio: 'ngay', goc: 'chung', hang: 'canh-dieu' };
canh.add(nhom.xe, nhom.quan);
// Ảnh gói trong .glb đọc qua thẻ ảnh, vì có nơi chặn fetch tới blob:
const nap = new GLTFLoader().register((p) => { p.textureLoader = new T.TextureLoader(p.options.manager); return { name: 'doc-anh' }; }), anhNap = new T.TextureLoader();
const doc = async (p, bao) => {
  const r = await fetch(`mo-hinh/${p}.glb`);
  if (!r.ok) throw new Error(`${p}: ${r.status}`);
  const phan = [];
  let co = 0;
  for (const d = r.body.getReader(); ;) { const { done, value } = await d.read(); if (done) break; phan.push(value); co += value.length; bao(value.length); }
  const g = await nap.parseAsync(await new Blob(phan).arrayBuffer(), `mo-hinh/${p.slice(0, p.lastIndexOf('/') + 1)}`);
  return { goc: g.scene, nang: co };
};
function tai(k) {
  return daTai[k] ??= (async () => {
    const m = MAU[k], du = k === 'xe' ? 2.6e6 : 6.6e6;
    let da = 0;
    const bao = (n) => { da += n; $('thanh').value = Math.min(1, da / du); };
    const [cu, moi] = await Promise.all([doc(m.cu, bao), doc(m.moi, bao)]);
    for (const [o, x] of [[cu.goc, -m.cach], [moi.goc, m.cach]]) {
      o.position.x = x;
      o.traverse((v) => {
        if (!v.isMesh) return;
        const l = v.material, trong = l.transparent;
        v.castShadow = !trong; v.receiveShadow = true;
        for (const t of [l.map, l.normalMap, l.roughnessMap]) if (t) t.anisotropy = 8;
        if (l.emissiveMap || l.emissiveIntensity > 1) l.userData.den = l.emissiveIntensity;
        if (l.name.startsWith('kinh')) { l.envMapIntensity = 1.6; v.renderOrder = 2; }
      });
      nhom[k].add(o);
    }
    const dem = (g) => { let n = 0; g.traverse((v) => { if (v.isMesh) n += (v.geometry.index?.count ?? v.geometry.attributes.position.count) / 3; }); return n; };
    const so = (n) => n.toLocaleString('vi-VN', { maximumFractionDigits: 1 });
    m.so = `Cũ ${so(dem(cu.goc))} tam giác, ${so(cu.nang / 1e6)} MB. Mới ${so(dem(moi.goc))} tam giác, ${so(moi.nang / 1e6)} MB${k === 'quan' ? ' và ảnh bề mặt dùng chung' : ''}.`;
  })();
}

/* ----- Trạng thái ----- */
let canVe = 2;
const veLai = (n = 2) => { canVe = Math.max(canVe, n); };
let nguoc = false;
function datGio() {
  nguoc = tt.goc === 'sau';
  const g = GIO[tt.gio], u = vom.material.uniforms, h = new T.Vector3(...g.nang[2]);
  if (tt.goc === 'sau') h.z *= -1; // nhìn từ phía sau thì cho nắng rọi vào đuôi
  u.a.value.set(g.troi[0]); u.b.value.set(g.troi[1]); u.d.value.set(g.troi[1]); datPho.material.color.set(g.troi[2]).multiplyScalar(.55); u.may.value = g.may; u.nang.value.copy(h).normalize(); u.mauNang.value.set(g.nang[0]).multiplyScalar(g.nang[1] / 3);
  nang.color.set(g.nang[0]); nang.intensity = g.nang[1];
  nang.position.copy(h).normalize().multiplyScalar(30);
  const r = MAU[tt.mau].bong;
  Object.assign(nang.shadow.camera, { left: -r, right: r, top: r, bottom: -r, near: 1, far: 70 });
  nang.shadow.camera.updateProjectionMatrix();
  for (const m of nhaPho) m.material.color.set(g.troi[1]).lerp(new T.Color('#c9b295'), .5).multiplyScalar(m.userData.sang * (tt.gio === 'toi' ? .9 : 1.6));
  moiTruong?.dispose();
  ve.toneMappingExposure = 1;
  moiTruong = loc.fromScene(pho, .004, .1, 200);
  canh.environment = moiTruong.texture;
  canh.environmentIntensity = g.mt;
  ve.toneMappingExposure = g.phoi;
  canh.fog = new T.Fog(new T.Color(g.troi[1]), 26, 90);
  datVL.color.setScalar(1.9);
  canh.traverse((v) => { const l = v.material; if (l?.userData?.den) l.emissiveIntensity = l.userData.den * g.den; });
  ve.shadowMap.needsUpdate = true;
  veLai();
}
function datGoc() {
  const [p, t] = MAU[tt.mau].goc[tt.goc], hep = tt.goc === 'chung' || tt.goc === 'sau' ? Math.max(1, 1.5 / may.aspect) : 1;
  dk.target.set(...t);
  may.position.set(...p).sub(dk.target).multiplyScalar(hep).add(dk.target);
  may.fov = tt.goc === 'trong' ? (tt.mau === 'quan' ? 62 : 52) : 32;
  may.updateProjectionMatrix();
  dk.update();
  if (nguoc !== (tt.goc === 'sau')) datGio();
  veLai();
}
function datHang() {
  const h = HANG.find((x) => x[0] === tt.hang), dan = (l, f) => {
    if (l.userData.anh === h[0]) return;
    l.userData.anh = h[0];
    anhNap.load(`thuong-hieu/o-to-pho-thong/${h[0]}/${f}.png`, (t) => { t.flipY = false; t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; l.map = t; l.needsUpdate = true; veLai(); });
  };
  nhom.xe.children[1]?.traverse((v) => {
    const l = v.material;
    if (l?.name === 'mau') l.color.set(h[2]);
    if (l?.name === 'nhan') l.color.set(h[3]);
    if (l?.name === 'huy-hieu') dan(l, 'huy-hieu');
    if (l?.name === 'ten-hang') dan(l, 'dan-ngang');
  });
  veLai();
}
async function datMau() {
  $('cho').hidden = false; $('thanh').value = 0;
  const k = tt.mau;
  try { await tai(k); } catch (e) { console.error(e); delete daTai[k]; $('cho-chu').textContent = 'Không tải được mô hình. Kiểm tra mạng rồi tải lại trang.'; return; }
  if (k !== tt.mau) return;
  nhom.xe.visible = k === 'xe'; nhom.quan.visible = k === 'quan';
  $('so').textContent = MAU[k].so;
  $('hang').replaceChildren(...(k === 'xe' ? HANG.map(([v, ten, mau]) => { const b = document.createElement('button'), i = document.createElement('i'); b.dataset.v = v; b.title = ten; b.ariaLabel = `Màu hãng ${ten}`; i.style.background = mau; b.append(i); return b; }) : []));
  danhDau(); datGio(); datGoc();
  if (k === 'xe') datHang();
  $('cho').hidden = true;
  veLai(30); // ảnh bề mặt còn tải tiếp sau khi mô hình hiện
}
const NHOM = { mau: datMau, goc: datGoc, gio: datGio, hang: datHang };
function danhDau() { for (const id in NHOM) for (const b of $(id).children) b.ariaPressed = b.dataset.v === tt[id]; }
for (const id in NHOM) $(id).onclick = (e) => {
  const b = e.target.closest('button');
  if (!b) return;
  tt[id] = b.dataset.v;
  if (id === 'mau') tt.goc = 'chung';
  danhDau();
  NHOM[id]();
};
dk.addEventListener('change', () => veLai());
T.DefaultLoadingManager.onLoad = () => { ve.shadowMap.needsUpdate = true; veLai(4); };
{
  const anh = (d, mau) => { const t = anhNap.load(`chat-lieu/nhua-duong-${d}.jpg`); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(65, 65); t.anisotropy = 8; if (mau) t.colorSpace = T.SRGBColorSpace; return t; };
  datVL.map = anh('mau', true); datVL.normalMap = anh('noi'); datVL.roughnessMap = anh('nham');
}

/* ----- Vẽ ----- */
const v3 = new T.Vector3();
function datNhan() {
  const m = MAU[tt.mau];
  for (const [id, x] of [['nhan-cu', -m.cach], ['nhan-moi', m.cach]]) {
    v3.set(x, m.cao, 0).project(may);
    const n = $(id), thay = v3.z < 1 && Math.abs(v3.x) < 1 && Math.abs(v3.y) < 1 && (tt.goc === 'chung' || tt.goc === 'sau');
    n.hidden = !thay || !$('cho').hidden;
    n.style.transform = `translate(${(v3.x * .5 + .5) * innerWidth}px, ${(.5 - v3.y * .5) * innerHeight}px) translate(-50%, -100%)`;
  }
}
function vong() {
  dk.update();
  if (canVe > 0) { canVe--; vom.position.copy(may.position); ve.render(canh, may); datNhan(); }
}
new ResizeObserver(() => {
  ve.setPixelRatio(Math.min(devicePixelRatio, 2));
  ve.setSize(innerWidth, innerHeight, false);
  may.aspect = innerWidth / innerHeight;
  may.updateProjectionMatrix();
  veLai();
}).observe(document.body);
ve.setAnimationLoop(vong);
self.xemThu = { tt, ve, canh, may, dk, dung: () => ve.setAnimationLoop(null), ve1: () => { vom.position.copy(may.position); ve.shadowMap.needsUpdate = true; ve.render(canh, may); datNhan(); }, chon: async (o) => { Object.assign(tt, o); await datMau(); } };
datMau();
