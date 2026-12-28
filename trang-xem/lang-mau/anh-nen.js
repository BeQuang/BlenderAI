// Đọc ảnh DXT nằm trong .glb do script-blender/nguoi-nhe/nen.py tạo ra. Card dùng thẳng, không phải giải nén.
import * as T from 'three';
const nhoAnh = new WeakMap();
export const docDXT = (ve) => (p) => {
  const j = p.json;
  if (!j.extensionsRequired?.includes('BLENDERAI_dds')) return { name: 'BLENDERAI_dds' };
  p.extensions.BLENDERAI_dds = { name: 'BLENDERAI_dds' };
  const doc = async (i) => {
    const d = await p.getDependency('bufferView', j.images[i].bufferView), v = new DataView(d), h = v.getUint32(12, true), w = v.getUint32(16, true), n = v.getUint32(28, true), nam = v.getUint8(87) === 53, k = nam ? 16 : 8, m = [];
    for (let l = 0, o = 128, a = w, b = h; l < n; l++) { const s = Math.ceil(a / 4) * Math.ceil(b / 4) * k; m.push({ data: new Uint8Array(d, o, s), width: a, height: b }); o += s; a = Math.max(1, a >> 1); b = Math.max(1, b >> 1); }
    const t = new T.CompressedTexture(m, w, h, nam ? T.RGBA_S3TC_DXT5_Format : T.RGB_S3TC_DXT1_Format);
    t.minFilter = T.LinearMipmapLinearFilter; t.magFilter = T.LinearFilter; t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = Math.min(8, ve.capabilities.getMaxAnisotropy()); t.needsUpdate = true; return t;
  };
  let kho = nhoAnh.get(p); if (!kho) nhoAnh.set(p, kho = new Map());
  return { name: 'BLENDERAI_dds', loadTexture: (i) => { const s = j.textures[i].source; if (!kho.has(s)) kho.set(s, doc(s)); return kho.get(s).then((t) => { p.associations.set(t, { textures: i }); return t; }); } };
};
