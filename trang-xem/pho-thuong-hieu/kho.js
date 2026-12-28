// Kho mô hình thương hiệu: ảnh và hình khối giống nhau chỉ nạp một lần, đứng xa thì vẽ bản nhẹ, lại gần mới nạp bản đầy đủ.
//   const pho = new PhoThuongHieu({ ve, canh, goc: '../' });
//   await pho.them({ loai, ma }, x, z, gocXoay);   rồi mỗi hình gọi   pho.capNhat(may);
import * as T from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const anh = new Map(), khoi = new Map(); // khoá -> { hua, dem }
T.Cache.enabled = true;
function muon(kho, k, tao, so) { let o = kho.get(k); if (!o) kho.set(k, o = { hua: tao(), dem: 0 }); if (!so.has(o)) { so.add(o); o.dem++; } return o.hua; }

// Khoá của một phần dữ liệu là chỗ nó nằm: file nào, từ byte nào.
class DungChung {
  constructor(p) {
    this.name = 'BLENDERAI_dung_chung';
    const j = p.json, duong = (u) => new URL(u, new URL(p.options.path || './', location.href)).href;
    const oDau = (i) => { const v = j.bufferViews[i], b = j.buffers[v.buffer]; return b.uri && !b.uri.startsWith('data:') ? `${duong(b.uri)}#${v.byteOffset ?? 0}+${v.byteLength}` : null; };
    const cham = (i) => { const a = j.accessors[i], o = a.bufferView === undefined || a.sparse ? null : oDau(a.bufferView); return o && `${o}|${a.byteOffset ?? 0}|${a.count}|${a.type}|${a.componentType}`; };
    p.so = new Set();
    const anhCu = p.loadImageSource.bind(p), khoiCu = p.loadGeometries.bind(p);
    p.loadImageSource = (i, l) => { const d = j.images[i], k = d.uri ? (d.uri.startsWith('data:') ? null : duong(d.uri)) : oDau(d.bufferView); return k ? muon(anh, k, () => anhCu(i, l), p.so).then((t) => t.clone()) : anhCu(i, l); };
    p.loadGeometries = (ds) => Promise.all(ds.map((q) => {
      const k = [q.indices ?? -1, ...Object.entries(q.attributes).sort().flat()].map((x) => (typeof x === 'number' ? (x < 0 ? '-' : cham(x)) : x));
      return k.includes(null) || q.targets || q.extensions ? khoiCu([q]).then((g) => g[0]) : muon(khoi, k.join(';'), () => khoiCu([q]).then((g) => g[0]), p.so);
    }));
  }
  afterRoot(g) { g.so = g.parser.so; return null; }
}
export const nap = new GLTFLoader().register((p) => new DungChung(p));

function bo(g) { // trả lại phần đã mượn, không còn ai dùng thì xoá khỏi card
  g.scene.traverse((v) => { if (v.isMesh) { for (const t of Object.values(v.material)) if (t?.isTexture) t.dispose(); v.material.dispose(); } });
  for (const [kho, xoa] of [[anh, (t) => t.dispose()], [khoi, (t) => t.dispose()]]) for (const [k, o] of kho) if (g.so.has(o) && --o.dem === 0) { kho.delete(k); o.hua.then(xoa); }
}

const chuan = (o, bong) => o.traverse((v) => { if (v.isMesh) { v.castShadow = bong && !v.material.transparent; v.receiveShadow = true; } });
export class PhoThuongHieu {
  // gan: trong khoảng này (mét, tính từ mép mô hình) thì vẽ bản đầy đủ. toiDa: nhiều nhất bấy nhiêu bản đầy đủ cùng lúc. giu: số mẫu đầy đủ giữ sẵn trong máy.
  constructor({ ve, canh, goc = '../', gan = 14, toiDa = 8, giu = 14, cung = 2 }) { Object.assign(this, { ve, canh, goc, gan, toiDa, giu, cung }); this.ds = []; this.dayDu = new Map(); this.xa = new Map(); this.dangTai = 0; this.o = new T.Group(); canh.add(this.o); }
  async them(h, x, z, xoay = 0) {
    const ma = `${h.loai}/${h.ma}`;
    if (!this.xa.has(ma)) this.xa.set(ma, nap.loadAsync(`${this.goc}mo-hinh/_thuong-hieu-xa/${ma}.glb`));
    const xa = (await this.xa.get(ma)).scene.clone(), o = new T.Group(); chuan(xa, true); o.add(xa); o.position.set(x, 0, z); o.rotation.y = xoay; this.o.add(o); o.updateMatrixWorld(true);
    const n = { ma, o, xa, gan: null, hop: new T.Box3().setFromObject(o), d: 1e9 }; this.ds.push(n); return n;
  }
  capNhat(may) {
    const p = may.position;
    for (const n of this.ds) n.d = n.hop.distanceToPoint(p);
    const can = this.ds.filter((n) => n.d < this.gan + 8).sort((a, b) => a.d - b.d);
    for (const n of can) if (!this.dayDu.has(n.ma) && this.dangTai < this.cung && this.dayDu.size < this.giu + this.cung) this.taiDay(n.ma);
    let doi = false;
    const top = new Set([...this.ds].sort((a, b) => a.d - (a.gan ? 1 : 0) - b.d + (b.gan ? 1 : 0)).slice(0, this.toiDa));
    for (const n of this.ds) {
      const k = this.dayDu.get(n.ma), hien = !!k?.g && top.has(n) && n.d < this.gan + (n.gan ? 2 : 0);
      if (k && n.d < this.gan + 8) k.luc = performance.now();
      if (hien === !!n.gan) continue;
      if (hien) { n.gan = k.g.scene.clone(); n.o.add(n.gan); } else { n.gan.removeFromParent(); n.gan = null; }
      n.xa.visible = !hien; doi = true;
    }
    if (this.dayDu.size > this.giu) { // dọn mẫu lâu không lại gần
      const cu = [...this.dayDu].filter(([ma, k]) => k.g && !this.ds.some((n) => n.ma === ma && (n.gan || n.d < this.gan + 8))).sort((a, b) => a[1].luc - b[1].luc)[0];
      if (cu) { this.dayDu.delete(cu[0]); bo(cu[1].g); }
    }
    return doi; // true: vừa đổi, cần vẽ lại bóng
  }
  taiDay(ma) {
    const k = { luc: performance.now(), g: null }; this.dayDu.set(ma, k); this.dangTai++;
    k.hua = nap.loadAsync(`${this.goc}mo-hinh/thuong-hieu/${ma}.glb`).then(async (g) => { chuan(g.scene, true);       const so = new Set(); g.scene.traverse((v) => { if (v.isMesh) for (const t of Object.values(v.material)) if (t?.isTexture) so.add(t); });
      for (const t of so) { this.ve.initTexture(t); await new Promise((r) => setTimeout(r, 4)); } // đưa ảnh lên card từng tấm, để không khựng hình
      await this.ve.compileAsync(g.scene, this.may ?? new T.PerspectiveCamera(), this.canh).catch(() => {}); k.g = g; }).catch((e) => { console.warn(ma, e); k.loi = true; }).finally(() => { this.dangTai--; });
  }
}
export const thongKe = () => ({ anh: anh.size, khoi: khoi.size });
