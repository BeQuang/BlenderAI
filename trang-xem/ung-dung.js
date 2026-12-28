import * as T from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const $ = (id) => document.getElementById(id);
const canvas = $('c'), san = $('san');

/* ----- Cảnh ----- */
const ve = new T.WebGLRenderer({ canvas, antialias: true });
ve.shadowMap.enabled = true;
ve.toneMapping = T.NeutralToneMapping;
const canh = new T.Scene();
const may = new T.PerspectiveCamera(32, 1, 0.01, 200);
const dk = new OrbitControls(may, canvas);
dk.enableDamping = true;
dk.maxPolarAngle = 1.62;
canh.environment = new T.PMREMGenerator(ve).fromScene(new RoomEnvironment(), 0.04).texture;
const nang = new T.DirectionalLight(), vien = new T.DirectionalLight(), troi = new T.HemisphereLight();
nang.castShadow = true;
nang.shadow.mapSize.set(2048, 2048);
nang.shadow.bias = -0.0004;
nang.shadow.normalBias = 0.012;
nang.shadow.radius = 5;
canh.add(nang, nang.target, vien, troi);

const DEN = {
  xuong: { ten: 'Xưởng', nen: '#6f8fcb', mt: 0.55, nang: ['#fff4e2', 2.6, [2, 4, 3]], vien: ['#cfe0ff', 1.8, [-3, 2.5, -3]], troi: ['#ffffff', '#b9a48f', 0.5], sang: 1.05 },
  ngay: { ten: 'Ban ngày', nen: '#8ec6e6', mt: 0.35, nang: ['#fff0cf', 3.6, [3, 5, 2]], vien: ['#ffffff', 0.6, [-3, 2, -3]], troi: ['#e4f5ff', '#8a8f55', 1.6], sang: 1 },
  chieu: { ten: 'Hoàng hôn', nen: '#d98a62', mt: 0.2, nang: ['#ff9f5a', 3.6, [-4, 2, 2.4]], vien: ['#8f8cff', 2.2, [3, 2.5, -3]], troi: ['#ffd0b5', '#6d4a55', 1.1], sang: 1.05 },
  dem: { ten: 'Đêm hội', nen: '#1d2f66', mt: 0.12, nang: ['#ffb765', 3, [2.5, 2.4, 3]], vien: ['#7ea2ff', 4, [-3, 3, -3]], troi: ['#7d98ea', '#2b2440', 0.9], sang: 1.1 },
};
function datDen(k) {
  const d = DEN[k];
  canh.background = new T.Color(d.nen);
  canh.environmentIntensity = d.mt;
  for (const [l, v] of [[nang, d.nang], [vien, d.vien]]) { l.color.set(v[0]); l.intensity = v[1]; l.userData.huong = new T.Vector3(...v[2]); }
  troi.color.set(d.troi[0]); troi.groundColor.set(d.troi[1]); troi.intensity = d.troi[2];
  ve.toneMappingExposure = d.sang;
  datCo();
}

/* ----- Bàn xoay gốm: vành vẽ sóng nước, vạch chia độ, mũi chỉ phía trước ----- */
const ban = new T.Group(), dat = new T.Group();
canh.add(ban);
ban.add(dat);
function veAnh(w, h, f) {
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  f(c.getContext('2d'), w, h);
  const t = new T.CanvasTexture(c);
  t.colorSpace = T.SRGBColorSpace;
  t.anisotropy = 8;
  return t;
}
const vanh = veAnh(256, 128, (x, w, h) => {
  x.fillStyle = '#f4f8f7'; x.fillRect(0, 0, w, h);
  x.strokeStyle = '#1b3a8c'; x.lineWidth = 5;
  for (const [y, lech] of [[104, 0], [66, 64]]) for (let i = -1; i < 3; i++) for (const r of [52, 36, 20]) {
    x.beginPath(); x.arc(i * 128 + 64 + lech, y + 14, r, Math.PI, 0); x.stroke();
  }
  x.fillStyle = '#1b3a8c'; x.fillRect(0, 0, w, 11); x.fillRect(0, h - 11, w, 11);
});
vanh.wrapS = T.RepeatWrapping;
vanh.repeat.x = 14;
const mat = veAnh(1024, 1024, (x, w) => {
  const g = w / 2;
  x.fillStyle = '#f4f8f7'; x.fillRect(0, 0, w, w);
  x.translate(g, g); x.rotate(-Math.PI / 2); x.strokeStyle = x.fillStyle = '#1b3a8c';
  for (const [r, l] of [[500, 10], [452, 4], [300, 2], [150, 2]]) { x.lineWidth = l; x.globalAlpha = r < 400 ? 0.35 : 1; x.beginPath(); x.arc(0, 0, r, 0, 7); x.stroke(); }
  x.globalAlpha = 1;
  for (let i = 0; i < 72; i++) { x.save(); x.rotate(i * Math.PI / 36); x.lineWidth = i % 9 ? 3 : 8; x.beginPath(); x.moveTo(0, 458); x.lineTo(0, i % 9 ? 474 : 492); x.stroke(); x.restore(); }
  x.fillStyle = '#c8501f'; x.beginPath(); x.moveTo(0, 440); x.lineTo(-26, 396); x.lineTo(26, 396); x.fill();
});
const men = { roughness: 0.28, metalness: 0 };
const dia = new T.Mesh(new T.CylinderGeometry(1, 0.97, 0.1, 96).translate(0, -0.05, 0), [new T.MeshStandardMaterial({ map: vanh, ...men }), new T.MeshStandardMaterial({ map: mat, ...men }), new T.MeshStandardMaterial({ color: '#a8623a' })]);
dia.receiveShadow = true;
const truc = new T.Mesh(new T.CylinderGeometry(0.34, 0.5, 0.5, 48).translate(0, -0.35, 0), new T.MeshStandardMaterial({ color: '#a8623a', roughness: 0.85 }));
ban.add(dia, truc);

/* Bóng người để so kích thước */
const nguoi = new T.Group();
{
  const v = new T.MeshStandardMaterial({ color: '#dfe6f3', roughness: 0.9 });
  const khoi = (g, x, y) => { const m = new T.Mesh(g, v); m.position.set(x, y, 0); m.castShadow = true; nguoi.add(m); };
  khoi(new T.SphereGeometry(0.115, 24, 16), 0, 1.485);
  khoi(new T.CapsuleGeometry(0.15, 0.36, 8, 20), 0, 1.06);
  for (const s of [-1, 1]) { khoi(new T.CapsuleGeometry(0.07, 0.68, 8, 16), s * 0.085, 0.41); khoi(new T.CapsuleGeometry(0.045, 0.5, 8, 16), s * 0.215, 1.02); }
  nguoi.visible = false;
  ban.add(nguoi);
}

/* ----- Trạng thái ----- */
const tt = { ds: [], ten: null, luc: 0, goc: null, mixer: null, clip: null, action: null, chay: true, toc: 1, cheDo: 'mau', xuong: null, co: 1, cao: 1, lan: 0 };
const datSet = new T.MeshStandardMaterial({ color: '#c9b8a6', roughness: 0.85 });
const datLuoi = new T.MeshStandardMaterial({ color: '#f4f8f7', roughness: 1, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 });
const netLuoi = new T.MeshBasicMaterial({ color: '#1b3a8c', wireframe: true });

let henBao;
function bao(chu, loi = false) {
  $('bao').textContent = chu;
  $('bao').className = loi ? 'hien loi' : 'hien';
  clearTimeout(henBao);
  henBao = setTimeout(() => { $('bao').className = ''; }, loi ? 7000 : 2600);
}
const so = (n, le = 0) => n.toLocaleString('vi-VN', { maximumFractionDigits: le, minimumFractionDigits: le });
const cNang = (b) => (b < 1e6 ? `${so(b / 1e3)} KB` : `${so(b / 1e6, 1)} MB`);

function datCo() {
  const r = tt.co;
  for (const l of [nang, vien]) if (l.userData.huong) l.position.copy(l.userData.huong).multiplyScalar(r);
  Object.assign(nang.shadow.camera, { left: -r * 1.5, right: r * 1.5, top: r * 1.8, bottom: -r * 1.2, near: r * 0.1, far: r * 14 });
  nang.shadow.camera.updateProjectionMatrix();
}
function datGoc(ngang, cao) {
  const a = T.MathUtils.degToRad(ngang), b = T.MathUtils.degToRad(cao);
  const hep = Math.min(1, may.aspect * 0.9), xa = Math.max(tt.cao * 2.9, tt.co * 3.1) / hep;
  dk.target.set(0, tt.cao * 0.46, 0);
  may.position.set(Math.sin(a) * Math.cos(b), Math.sin(b), Math.cos(a) * Math.cos(b)).multiplyScalar(xa).add(dk.target);
  dk.minDistance = tt.co * 0.4; dk.maxDistance = tt.co * 14;
}

function huy(goc) {
  goc.traverse((o) => {
    o.geometry?.dispose();
    for (const m of [o.userData.goc ?? o.material].flat()) if (m) { for (const v of Object.values(m)) if (v?.isTexture) v.dispose(); m.dispose?.(); }
  });
}

/* ----- Nạp mô hình ----- */
const nap = new GLTFLoader();
async function mo(file, url, nang_, luc) {
  const lan = ++tt.lan, lai = file === tt.ten;
  let g;
  try { g = await nap.loadAsync(url); } catch (e) { if (lan === tt.lan) bao(`Không đọc được ${file}. Hãy xuất lại từ Blender với định dạng .glb.`, true); console.error(e); return; }
  if (lan !== tt.lan) return huy(g.scene);
  // Lưới "Xa" là bản nhẹ dùng khi đứng xa, nằm trùng chỗ bản chính: bỏ đi khi xem gần.
  { const xa = [], gan = []; g.scene.traverse((o) => o.isMesh && (o.material?.name === 'Xa' ? xa : gan).push(o)); if (gan.length) xa.forEach((o) => { o.removeFromParent(); o.geometry.dispose(); o.material.dispose(); }); }
  const truoc = lai && tt.clip ? { ten: tt.clip.name, luc: tt.action.time } : null;
  if (tt.goc) { dat.remove(tt.goc); tt.mixer.stopAllAction(); huy(tt.goc); }
  if (tt.xuong) { canh.remove(tt.xuong); tt.xuong.dispose(); }
  Object.assign(tt, { ten: file, luc, goc: g.scene, mixer: new T.AnimationMixer(g.scene) });
  dat.add(g.scene);

  let tg = 0, dinh = 0;
  const vl = new Set(), anh = new Set(), xuong = new Set();
  g.scene.traverse((o) => {
    if (o.isBone) xuong.add(o);
    if (!o.isMesh) return;
    o.castShadow = o.receiveShadow = true;
    o.frustumCulled = false;
    o.userData.goc = o.material;
    const p = o.geometry.attributes.position;
    dinh += p.count; tg += (o.geometry.index?.count ?? p.count) / 3;
    for (const m of [o.material].flat()) { vl.add(m); for (const v of Object.values(m)) if (v?.isTexture) anh.add(v.source); }
  });
  dat.position.y = 0; // bỏ độ nâng của mô hình trước, nếu không phép đo dưới đây bị lệch
  dat.updateMatrixWorld(true);
  const hop = new T.Box3().setFromObject(g.scene, true), kt = hop.getSize(new T.Vector3());
  if (hop.isEmpty()) kt.set(1, 1, 1);
  if (!lai) {
    const [l, k] = nhanh(file);
    if (file.includes('/')) { moRa.add(l); moRa.add(`${l}/${k}`); }
    tt.cao = kt.y || 1;
    tt.co = Math.max(kt.x, kt.y, kt.z, 0.01);
    const r = Math.max(kt.x, kt.z, kt.y * 0.75) * 0.95;
    dia.scale.setScalar(r); truc.scale.setScalar(r);
    nguoi.position.set(-(kt.x / 2 + 0.4), 0, 0);
    ban.rotation.y = 0;
    datCo(); datGoc(28, 12);
  }
  // Đặt chân mô hình lên mặt bàn nếu gốc toạ độ bị lệch.
  dat.position.y = Math.abs(hop.min.y) > tt.co * 0.02 ? -hop.min.y : 0;
  tt.xuong = new T.SkeletonHelper(g.scene);
  tt.xuong.material.linewidth = 2;
  tt.xuong.setColors?.(new T.Color('#c8501f'), new T.Color('#ffd23f'));
  tt.xuong.visible = $('xuong').checked;
  canh.add(tt.xuong);
  datCheDo();

  const clips = g.animations;
  $('phim').hidden = !clips.length;
  $('dong-tac').replaceChildren(...clips.map((c) => { const b = document.createElement('button'); b.textContent = c.name; b.onclick = () => dien(c); return b; }));
  tt.clip = tt.action = null;
  if (clips.length) dien(clips.find((c) => c.name === truoc?.ten) ?? clips.find((c) => /idle|tho|thở/i.test(c.name)) ?? clips[0], truoc?.luc);

  const coAnh = Math.max(0, ...[...anh].map((s) => Math.max(s.data?.width ?? 0, s.data?.height ?? 0)));
  // Mức gợi ý cho một linh thú trong game chạy trên trình duyệt.
  const hang = [
    ['Tam giác', so(tg), tg > 30000, 'Giảm lưới: nên dưới 30.000 tam giác.'],
    ['Đỉnh', so(dinh)],
    ['Vật liệu', so(vl.size), vl.size > 4, 'Gộp vật liệu: nên từ 4 trở xuống.'],
    ['Ảnh bề mặt', anh.size ? `${anh.size} ảnh, ${coAnh} px` : 'Không có', coAnh > 2048, 'Thu nhỏ ảnh: 2048 px là đủ.'],
    ['Xương', so(xuong.size), xuong.size > 60, 'Bớt xương: nên dưới 60.'],
    ['Động tác', so(clips.length)],
    ['Dung lượng', cNang(nang_), nang_ > 5e6, 'File hơi nặng: nên dưới 5 MB.'],
    ['C × R × D (m)', `${so(kt.y, 2)}×${so(kt.x, 2)}×${so(kt.z, 2)}`, kt.y > 20 || kt.y < 0.05, 'Kích thước lạ: kiểm tra tỉ lệ, đơn vị là mét.'],
  ];
  $('ten').textContent = tenGon(file);
  $('chi-so').replaceChildren(...hang.map(([t, v, qua]) => { const d = document.createElement('div'), a = document.createElement('dt'), b = document.createElement('dd'); a.textContent = t; b.textContent = v; d.append(a, b); if (qua) d.className = 'qua'; return d; }));
  $('goi-y').textContent = hang.filter((h) => h[2]).map((h) => h[3]).join(' ') || 'Đủ nhẹ để đưa vào game.';
  $('trong').hidden = true;
  veDs();
  if (lai) bao('Đã cập nhật từ Blender');
}

function dien(c, luc = 0) {
  tt.mixer.stopAllAction();
  tt.clip = c;
  tt.action = tt.mixer.clipAction(c).play();
  tt.action.time = Math.min(luc, c.duration);
  for (const b of $('dong-tac').children) b.setAttribute('aria-pressed', b.textContent === c.name);
}
function datChay(v) { tt.chay = v; $('chay').textContent = v ? 'Dừng' : 'Phát'; }

function datCheDo() {
  if (!tt.goc) return;
  const luoi = [];
  tt.goc.traverse((o) => { if (o.userData.net) luoi.push(o); });
  for (const o of luoi) o.removeFromParent();
  const mesh = [];
  tt.goc.traverse((o) => { if (o.isMesh) mesh.push(o); });
  for (const o of mesh) {
    o.material = { mau: o.userData.goc, set: datSet, luoi: datLuoi }[tt.cheDo];
    if (tt.cheDo !== 'luoi') continue;
    const n = o.isSkinnedMesh ? new T.SkinnedMesh(o.geometry, netLuoi) : new T.Mesh(o.geometry, netLuoi);
    if (o.isSkinnedMesh) n.bind(o.skeleton, o.bindMatrix);
    n.position.copy(o.position); n.quaternion.copy(o.quaternion); n.scale.copy(o.scale);
    n.userData.net = true; n.userData.goc = []; n.frustumCulled = false;
    o.parent.add(n);
  }
}

/* ----- Danh sách, tự cập nhật ----- */
let danhMuc = {}; // loại và kiểu, tên tiếng Việt, đọc từ danh-muc.json
const moRa = new Set(); // các nhánh đang mở
const tenGon = (f) => f.split('/').pop().replace(/\.glb$/i, '');
const boDau = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase().replace(/-/g, ' ');
/** Nhánh của một file: [mã loại, mã kiểu]. File nằm ngoài loại nào thì vào "Chưa phân loại". */
function nhanh(f) {
  const p = f.split('/').slice(0, -1);
  return [p[0] ?? 'chua-phan-loai', p.slice(1).join('/')];
}
const tenLoai = (l) => danhMuc[l]?.ten ?? (l === 'chua-phan-loai' ? 'Chưa phân loại' : l);
const tenKieu = (l, k) => danhMuc[l]?.kieu[k] ?? k;
function veDs() {
  const tim = boDau($('tim').value.trim()), cay = new Map();
  for (const m of tt.ds) {
    const [l, k] = nhanh(m.file);
    if (tim && !boDau(`${tenGon(m.file)} ${tenLoai(l)} ${tenKieu(l, k)}`).includes(tim)) continue;
    if (!cay.has(l)) cay.set(l, new Map());
    if (!cay.get(l).has(k)) cay.get(l).set(k, []);
    cay.get(l).get(k).push(m);
  }
  const thuTu = (co, ds) => [...co.keys()].sort((a, b) => (ds.indexOf(a) + 1 || 1e3) - (ds.indexOf(b) + 1 || 1e3) || a.localeCompare(b));
  const hop = (khoa, chu, dem, con) => {
    const d = document.createElement('details'), t = document.createElement('summary'), s = document.createElement('small');
    d.open = !!tim || moRa.has(khoa);
    s.textContent = dem; t.append(chu, s); d.append(t, ...con);
    t.onclick = () => { if (!$('tim').value.trim()) d.open ? moRa.delete(khoa) : moRa.add(khoa); };
    return d;
  };
  const nut = (m) => {
    const b = document.createElement('button');
    b.textContent = tenGon(m.file); b.title = `mo-hinh/${m.file}`;
    b.setAttribute('aria-current', m.file === tt.ten);
    b.onclick = () => moTuDs(m);
    return b;
  };
  $('ds').replaceChildren(...thuTu(cay, Object.keys(danhMuc)).map((l) => {
    const kieu = cay.get(l);
    const con = thuTu(kieu, Object.keys(danhMuc[l]?.kieu ?? {})).flatMap((k) => {
      const muc = kieu.get(k).sort((a, b) => a.file.localeCompare(b.file, 'vi', { numeric: true })).map(nut);
      return k ? [hop(`${l}/${k}`, tenKieu(l, k), muc.length, muc)] : muc;
    });
    return hop(l, tenLoai(l), [...kieu.values()].reduce((t, x) => t + x.length, 0), con);
  }));
  if (tim && !cay.size) $('ds').textContent = 'Không có mô hình nào khớp.';
}
$('tim').oninput = veDs;
const moTuDs = (m) => mo(m.file, `/mo-hinh/${m.file.split('/').map(encodeURIComponent).join('/')}?v=${m.luc}`, m.nang, m.luc);
let lanDau = true;
const nguon = new EventSource('/api/theo-doi');
nguon.onopen = () => { $('noi').textContent = 'Tự cập nhật khi Blender xuất'; $('noi').className = ''; };
nguon.onerror = () => { $('noi').textContent = 'Mất kết nối. Mở lại mo-trang-xem.bat.'; $('noi').className = 'mat'; };
nguon.onmessage = async (e) => {
  danhMuc = await fetch('/api/danh-muc').then((r) => r.json()).catch(() => danhMuc);
  const cu = new Map(tt.ds.map((m) => [m.file, m.luc]));
  tt.ds = JSON.parse(e.data);
  veDs();
  if (!tt.goc) $('trong').hidden = tt.ds.length > 0;
  // File vừa xuất (mới hoặc đổi) thì mở ngay.
  const moi = lanDau ? tt.ds[0] : tt.ds.find((m) => cu.get(m.file) !== m.luc);
  lanDau = false;
  if (moi && !(moi.file === tt.ten && moi.luc === tt.luc)) moTuDs(moi);
};
$('phim').hidden = true;

/* ----- Nút ----- */
function nhom(id, ten, cac, chon, f) {
  $(id).append(...cac.map(([k, chu]) => {
    const l = document.createElement('label'), i = document.createElement('input'), s = document.createElement('span');
    Object.assign(i, { type: 'radio', name: ten, checked: k === chon, onchange: () => f(k) });
    s.textContent = chu; l.append(i, s); return l;
  }));
}
nhom('che-do', 'che-do', [['mau', 'Màu'], ['set', 'Đất sét'], ['luoi', 'Lưới']], 'mau', (k) => { tt.cheDo = k; datCheDo(); });
nhom('den', 'den', Object.entries(DEN).map(([k, d]) => [k, d.ten]), 'xuong', datDen);
$('xuong').onchange = (e) => { if (tt.xuong) tt.xuong.visible = e.target.checked; };
$('nguoi').onchange = (e) => { nguoi.visible = e.target.checked; };
$('chay').onclick = () => datChay(!tt.chay);
$('toc-do').onchange = (e) => { tt.toc = +e.target.value; };
$('thanh').oninput = (e) => { if (!tt.action) return; datChay(false); tt.action.time = e.target.value * tt.clip.duration; };
$('ve').onclick = () => { ban.rotation.y = 0; datGoc(28, 12); };
for (const b of $('huong').children) b.onclick = () => { ban.rotation.y = 0; datGoc(...b.dataset.h.split(',').map(Number)); };
$('chup').onclick = () => {
  ve.render(canh, may);
  canvas.toBlob(async (anh) => {
    try {
      const r = await fetch(`/api/anh?ten=${encodeURIComponent($('ten').textContent || 'mo-hinh')}`, { method: 'POST', headers: { 'content-type': 'image/png' }, body: anh });
      if (!r.ok) throw new Error(r.status);
      bao(`Đã lưu anh-chup/${await r.text()}`);
    } catch { bao('Không lưu được ảnh. Kiểm tra cửa sổ mo-trang-xem.bat còn mở không.', true); }
  }, 'image/png');
};
addEventListener('keydown', (e) => { if (e.code === 'Space' && !/BUTTON|INPUT|SELECT/.test(e.target.tagName)) { e.preventDefault(); datChay(!tt.chay); } });
for (const t of ['dragenter', 'dragover']) addEventListener(t, (e) => { e.preventDefault(); san.classList.add('tha'); });
addEventListener('dragleave', (e) => { if (!e.relatedTarget) san.classList.remove('tha'); });
addEventListener('drop', async (e) => {
  e.preventDefault(); san.classList.remove('tha');
  const f = e.dataTransfer.files[0];
  if (!f) return;
  if (!/\.glb$/i.test(f.name)) return bao('Trang này chỉ xem được file .glb. Trong Blender: File > Export > glTF 2.0.', true);
  const u = URL.createObjectURL(f);
  await mo(f.name, u, f.size, 0);
  URL.revokeObjectURL(u);
});

/* ----- Vòng lặp ----- */
new ResizeObserver(() => {
  const w = san.clientWidth, h = san.clientHeight;
  ve.setPixelRatio(Math.min(devicePixelRatio, 2));
  ve.setSize(w, h, false);
  may.aspect = w / h;
  may.updateProjectionMatrix();
}).observe(san);
datDen('xuong');
const dongHo = new T.Timer();
ve.setAnimationLoop((luc) => {
  dongHo.update(luc);
  const dt = Math.min(0.1, dongHo.getDelta());
  if (tt.mixer && tt.action) {
    tt.mixer.update(tt.chay ? dt * tt.toc : 0);
    if (tt.chay) $('thanh').value = tt.action.time / tt.clip.duration;
    $('gio').textContent = `${so(tt.action.time, 2)} / ${so(tt.clip.duration, 2)} giây`;
  }
  if ($('xoay').checked) ban.rotation.y += dt * 0.6;
  dk.update();
  ve.render(canh, may);
});
