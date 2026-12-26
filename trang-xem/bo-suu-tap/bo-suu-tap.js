// Bộ sưu tập 100 thương hiệu: chọn hãng, đổi góc nhìn và giờ trong ngày, đặt cạnh dáng cũ. Chỉ vẽ lại khi có gì đó thay đổi.
import * as T from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const $ = (id) => document.getElementById(id);
const LOAI = { 'o-to-sang': 'Ô tô sang', 'o-to-pho-thong': 'Ô tô', 'xe-may': 'Xe máy', 'van-tai': 'Vận tải', 'ca-phe': 'Cà phê', 'tra-sua': 'Trà và chè', 'an-nhanh': 'Đồ ăn nhanh', 'pho-bun': 'Phở, bún, cơm', 'thoi-trang': 'Thời trang', 'sieu-thi': 'Chợ, siêu thị' };
// nền trời: đỉnh, chân trời, đất; nắng: màu, độ mạnh, hướng; mt: độ mạnh ánh sáng môi trường; den: độ mạnh đèn trong mô hình
const GIO = {
  ngay: { troi: ['#2a68b8', '#bcd9f0', '#8b8a84'], may: 1, nang: ['#fff1dc', 3.3, [-5, 8, 6.5]], mt: 1.05, den: .6, phoi: .92 },
  chieu: { troi: ['#6d7fae', '#ffc48c', '#77685e'], may: .8, nang: ['#ffb070', 3.1, [-8, 3.6, 6]], mt: .9, den: 1.1, phoi: .95 },
  toi: { troi: ['#0d1836', '#37456f', '#1d2130'], may: .25, nang: ['#90a9ec', 1.1, [6, 8, 5]], mt: .7, den: 1.5, phoi: 1.2 },
};

const ve = new T.WebGLRenderer({ canvas: $('c'), antialias: true, powerPreference: 'high-performance' });
ve.shadowMap.enabled = true;
ve.shadowMap.type = T.PCFShadowMap;
ve.shadowMap.autoUpdate = false;
ve.toneMapping = T.ACESFilmicToneMapping;
const canh = new T.Scene(), may = new T.PerspectiveCamera(32, 1, .05, 300), dk = new OrbitControls(may, ve.domElement);
dk.enableDamping = true;
dk.maxPolarAngle = 1.55;
dk.minDistance = .3;
dk.maxDistance = 60;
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
T.Cache.enabled = true; // khuôn chung chỉ tải một lần
const tt = { hang: null, gio: 'ngay', goc: 'chung', cu: false }, nhom = new T.Group();
canh.add(nhom);
let ds = [], luot = 0, hop = new T.Box3(), phong = null;
const anhNap = new T.TextureLoader();
// Ảnh gói trong .glb đọc qua thẻ ảnh, vì có nơi chặn fetch tới blob:
const nap = new GLTFLoader().register((p) => { p.textureLoader = new T.TextureLoader(p.options.manager); return { name: 'doc-anh' }; });
function don() {
  nhom.traverse((v) => {
    if (!v.isMesh) return;
    v.geometry.dispose();
    for (const t of Object.values(v.material)) if (t?.isTexture) t.dispose();
    v.material.dispose();
  });
  nhom.clear();
}
function sua(o) {
  o.traverse((v) => {
    if (!v.isMesh) return;
    const l = v.material;
    v.castShadow = !l.transparent; v.receiveShadow = true;
    for (const t of [l.map, l.normalMap, l.roughnessMap]) if (t) t.anisotropy = 8;
    if (l.emissiveMap || l.emissiveIntensity > 1) l.userData.den = l.emissiveIntensity;
    if (l.name.startsWith('kinh')) { l.envMapIntensity = 1.6; v.renderOrder = 2; }
  });
  return o;
}

/* ----- Trạng thái ----- */
let canVe = 2, nguoc = false;
const veLai = (n = 2) => { canVe = Math.max(canVe, n); };
function datGio() {
  nguoc = tt.goc === 'sau';
  const g = GIO[tt.gio], u = vom.material.uniforms, h = new T.Vector3(...g.nang[2]);
  if (nguoc) h.z *= -1; // nhìn từ phía sau thì cho nắng rọi vào đuôi
  u.a.value.set(g.troi[0]); u.b.value.set(g.troi[1]); u.d.value.set(g.troi[1]); datPho.material.color.set(g.troi[2]).multiplyScalar(.55); u.may.value = g.may; u.nang.value.copy(h).normalize(); u.mauNang.value.set(g.nang[0]).multiplyScalar(g.nang[1] / 3);
  nang.color.set(g.nang[0]); nang.intensity = g.nang[1];
  const q = hop.getBoundingSphere(new T.Sphere()), r = Math.max(1, q.radius * 1.05);
  nang.target.position.copy(q.center);
  nang.position.copy(h).normalize().multiplyScalar(30).add(q.center);
  Object.assign(nang.shadow.camera, { left: -r, right: r, top: r, bottom: -r, near: 1, far: 70 });
  nang.shadow.camera.updateProjectionMatrix();
  for (const m of nhaPho) m.material.color.set(g.troi[1]).lerp(new T.Color('#c9b295'), .5).multiplyScalar(m.userData.sang * (tt.gio === 'toi' ? .9 : 1.6));
  moiTruong?.dispose();
  ve.toneMappingExposure = 1;
  moiTruong = loc.fromScene(pho, .004, .1, 200);
  canh.environment = moiTruong.texture;
  canh.environmentIntensity = g.mt;
  ve.toneMappingExposure = g.phoi;
  canh.fog = new T.Fog(new T.Color(g.troi[1]), 30, 100);
  canh.traverse((v) => { const l = v.material; if (l?.userData?.den) l.emissiveIntensity = l.userData.den * g.den; });
  ve.shadowMap.needsUpdate = true;
  veLai();
}
function datGoc() {
  const s = hop.getSize(new T.Vector3()), c = hop.getCenter(new T.Vector3()), nha = s.y > 3.3, p = may.position, t = dk.target;
  may.fov = 32;
  const H = innerHeight, tren = document.querySelector('header').offsetHeight + 14, duoi = document.querySelector('footer').offsetHeight + 14; // chỗ chữ và nút che mất
  const thoang = Math.max(.35, 1 - (tren + duoi) / H);
  let lech = (duoi - tren) / 2;
  const xa = (huong, rong = 1) => { // lùi đủ xa để thấy hết mô hình, chừa chỗ cho hai thanh nút
    const h = new T.Vector3(...huong).normalize(), doc = Math.tan(may.fov * Math.PI / 360) * thoang, ngang = doc / thoang * may.aspect;
    const phai = new T.Vector3(h.z, 0, -h.x).normalize(), len = new T.Vector3().crossVectors(h, phai).normalize();
    let d = 0;
    for (let i = 0; i < 8; i++) {
      const q = new T.Vector3(i & 1 ? s.x : -s.x, i & 2 ? s.y : -s.y, i & 4 ? s.z : -s.z).multiplyScalar(.5);
      d = Math.max(d, q.dot(h) + Math.max(Math.abs(q.dot(phai)) / ngang * 1.08, Math.abs(q.dot(len)) / doc * 1.14) * rong);
    }
    t.copy(c); p.copy(c).addScaledVector(h, d);
  };
  if (tt.goc === 'trong' && phong) {
    const q = phong.getCenter(new T.Vector3());
    t.set(q.x + .05, 1.35, phong.min.z + 1.2); p.set(q.x - .35, 1.72, phong.min.z + 4.55); may.fov = 66; lech = 0;
  } else if (tt.goc === 'can') {
    if (nha) { const x = phong ? phong.getCenter(new T.Vector3()).x : c.x; t.set(x, 1.95, hop.max.z - 2); p.set(x - 2.1, 1.7, hop.max.z + 4.6); may.fov = 46; lech *= .4; }
    else { xa([-.45, .22, 1], .56); t.y = p.y = hop.min.y + s.y * .52; p.y += s.y * .22; t.z += s.z * .14; }
  } else if (tt.goc === 'sau') xa([.62, .34, -1]);
  else xa(tt.cu ? [-.16, .2, 1] : nha ? [-.42, .16, 1] : [-.72, .34, 1]);
  p.y = Math.max(p.y, .25);
  may.setViewOffset(innerWidth, H, 0, lech, innerWidth, H);
  may.updateProjectionMatrix();
  dk.update();
  if (nguoc !== (tt.goc === 'sau')) datGio();
  veLai();
}
async function datHang() {
  const n = ++luot, h = ds.find((x) => x.ma === tt.hang);
  $('ten').textContent = h.ten; $('hang-ban').textContent = h.mat_hang;
  danhDau();
  const cho = setTimeout(() => { $('cho').hidden = false; }, 250);
  try {
    const [moi, cu] = await Promise.all([
      nap.loadAsync(`mo-hinh/thuong-hieu/${h.loai}/${h.ma}.glb`),
      // Mẫu gốc của các xe đã bỏ khỏi kho chỉ còn bản nhẹ, không đặt cạnh nữa.
      tt.cu && nap.loadAsync(`mo-hinh/${h.mo_hinh_goc}.glb`).catch(() => null),
    ]);
    if (n !== luot) return;
    don();
    nhom.add(sua(moi.scene));
    if (cu) {
      const a = new T.Box3().setFromObject(moi.scene), b = new T.Box3().setFromObject(sua(cu.scene));
      nhom.add(cu.scene);
      const r = (a.max.x - a.min.x + b.max.x - b.min.x) / 4 + .35 + .05 * (a.max.x - a.min.x);
      moi.scene.position.x = r; cu.scene.position.x = -r;
    }
    nhom.updateMatrixWorld(true);
    hop.setFromObject(nhom);
    phong = null;
    moi.scene.traverse((o) => { if (!phong && o.name.startsWith('ruot-')) phong = new T.Box3().setFromObject(o); });
    if (phong) { phong.min.x = Math.max(phong.min.x, -99); }
    $('goc').querySelector('[data-v=trong]').hidden = !phong;
    if (tt.goc === 'trong' && !phong) tt.goc = 'chung';
    let tam = 0;
    moi.scene.traverse((v) => { if (v.isMesh) tam += v.geometry.index.count / 3; });
    $('so').textContent = `${tam.toLocaleString('vi-VN')} tam giác`;
    $('nhan-cu').hidden = $('nhan-moi').hidden = !tt.cu;
    danhDau(); datGio(); datGoc();
    veLai(30); // ảnh bề mặt còn tải tiếp sau khi mô hình hiện
    $('cho-chu').textContent = 'Đang tải mô hình…';
    $('cho').hidden = true;
  } catch (e) {
    console.error(e);
    if (n === luot) { $('cho').hidden = false; $('cho-chu').textContent = `Không tải được ${h.ten}. Kiểm tra mạng rồi bấm lại.`; }
  } finally { clearTimeout(cho); }
}
function datLoai(loai) {
  for (const b of $('loai').children) b.ariaPressed = b.dataset.v === loai;
  $('hang').replaceChildren(...ds.filter((h) => h.loai === loai).map((h) => {
    const b = document.createElement('button'), i = document.createElement('i');
    b.dataset.v = h.ma; i.style.background = h.mau.nen; i.style.borderColor = h.mau.chinh;
    b.append(i, h.ten);
    return b;
  }));
  danhDau();
}
function danhDau() {
  for (const id of ['goc', 'gio', 'hang']) for (const b of $(id).children) b.ariaPressed = b.dataset.v === tt[id];
  $('cu').ariaPressed = tt.cu;
}
const bam = (id, ham) => { $(id).onclick = (e) => { const b = e.target.closest('button'); if (b) ham(b.dataset.v); }; };
bam('loai', (v) => { datLoai(v); chonHang(ds.find((h) => h.loai === v).ma); });
bam('hang', (v) => chonHang(v));
bam('goc', (v) => { tt.goc = v; danhDau(); datGoc(); });
bam('gio', (v) => { tt.gio = v; danhDau(); datGio(); });
$('cu').onclick = () => { tt.cu = !tt.cu; if (tt.cu) tt.goc = 'chung'; datHang(); };
function chonHang(ma) {
  tt.hang = ma;
  if (tt.goc !== 'trong') tt.goc = 'chung';
  const h = ds.find((x) => x.ma === ma);
  if (![...$('hang').children].some((b) => b.dataset.v === ma)) datLoai(h.loai);
  [...$('hang').children].find((b) => b.dataset.v === ma)?.scrollIntoView({ block: 'nearest', inline: 'center' });
  [...$('loai').children].find((b) => b.dataset.v === h.loai)?.scrollIntoView({ block: 'nearest', inline: 'center' });
  try { history.replaceState(null, '', `#${ma}`); } catch { /* nơi nhúng trang có thể không cho đổi địa chỉ */ }
  return datHang();
}
addEventListener('keydown', (e) => {
  const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
  if (d && e.target === $('c')) { const i = ds.findIndex((h) => h.ma === tt.hang); chonHang(ds[(i + d + ds.length) % ds.length].ma); }
});
dk.addEventListener('change', () => veLai());
if (self.anhGoi) T.DefaultLoadingManager.setURLModifier(self.anhGoi); // bản đưa lên mạng gói ảnh nhỏ vào vài file
T.DefaultLoadingManager.onLoad = () => { ve.shadowMap.needsUpdate = true; veLai(4); };
{
  const anh = (d, mau) => { const t = anhNap.load(`chat-lieu/nhua-duong-${d}.jpg`); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(65, 65); t.anisotropy = 8; if (mau) t.colorSpace = T.SRGBColorSpace; return t; };
  datVL.map = anh('mau', true); datVL.normalMap = anh('noi'); datVL.roughnessMap = anh('nham');
  datVL.color.setScalar(1.9);
}

/* ----- Vẽ ----- */
const v3 = new T.Vector3();
function ve1() {
  vom.position.copy(may.position);
  ve.render(canh, may);
  if (tt.cu) nhom.children.forEach((o, i) => {
    v3.set(o.position.x, hop.max.y + .15, 0).project(may);
    $(i ? 'nhan-cu' : 'nhan-moi').style.transform = `translate(${(v3.x * .5 + .5) * innerWidth}px, ${(.5 - v3.y * .5) * innerHeight}px) translate(-50%, -100%)`;
  });
}
function vong() {
  dk.update();
  if (canVe > 0) { canVe--; ve1(); }
}
new ResizeObserver(() => {
  ve.setPixelRatio(Math.min(devicePixelRatio, 2));
  ve.setSize(innerWidth, innerHeight, false);
  may.aspect = innerWidth / innerHeight;
  if (may.view) may.setViewOffset(innerWidth, innerHeight, 0, may.view.offsetY, innerWidth, innerHeight);
  may.updateProjectionMatrix();
  veLai();
}).observe(document.body);
ve.setAnimationLoop(vong);
ds = await (await fetch('thuong-hieu/danh-sach.json')).json();
$('loai').replaceChildren(...Object.entries(LOAI).map(([v, ten]) => { const b = document.createElement('button'); b.dataset.v = v; b.textContent = ten; return b; }));
self.xemThu = { tt, ds, ve, canh, may, dk, dung: () => ve.setAnimationLoop(null), ve1: () => { ve.shadowMap.needsUpdate = true; ve1(); }, chon: async (o) => { Object.assign(tt, o); await datHang(); } };
const dau = location.hash.slice(1);
await chonHang(ds.some((h) => h.ma === dau) ? dau : 'canh-dieu');
