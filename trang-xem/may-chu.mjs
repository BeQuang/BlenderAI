// Máy chủ nhỏ cho trang xem, chỉ chạy trên máy này. Không cần cài thêm gói nào.
import { createServer } from 'node:http';
import { createReadStream } from 'node:fs';
import { mkdir, readFile, readdir, stat, writeFile } from 'node:fs/promises';
import { extname, join, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawn } from 'node:child_process';

const WEB = fileURLToPath(new URL('.', import.meta.url));
const GOC = resolve(WEB, '..');
const MO_HINH = join(GOC, 'mo-hinh');
const ANH = join(GOC, 'anh-chup');
const CONG = Number(process.env.CONG) || 5180;
const DIA_CHI = `http://localhost:${CONG}`;
const KIEU = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json' };

// Mô hình xếp theo mo-hinh/<loại>/<kiểu>/<tên>.glb, trang xem hiện đúng các cấp đó.
async function danhSach() {
  const ds = [];
  for (const f of await readdir(MO_HINH, { recursive: true })) {
    if (!/\.glb$/i.test(f) || f.split(sep).some((p) => p.startsWith('_'))) continue;
    const s = await stat(join(MO_HINH, f)).catch(() => null);
    if (s?.size) ds.push({ file: f.split(sep).join('/'), nang: s.size, luc: Math.round(s.mtimeMs) });
  }
  return ds.sort((a, b) => b.luc - a.luc);
}

// Kiểm tra folder mỗi 0,7 giây; chỉ báo khi nội dung đã đứng yên hai lần liền.
const nguoiXem = new Set();
let daBao = '', lanTruoc = '';
setInterval(async () => {
  const s = JSON.stringify(await danhSach().catch(() => []));
  if (s === lanTruoc && s !== daBao) {
    daBao = s;
    for (const r of nguoiXem) r.write(`data: ${s}\n\n`);
  }
  lanTruoc = s;
}, 700);

function guiFile(res, goc, duong) {
  const f = resolve(goc, '.' + sep + duong);
  if (!f.startsWith(resolve(goc) + sep)) return res.writeHead(403).end();
  stat(f).then((s) => {
    if (!s.isFile()) throw 0;
    res.writeHead(200, { 'content-type': KIEU[extname(f).toLowerCase()] ?? 'application/octet-stream', 'content-length': s.size, 'cache-control': 'no-store' });
    createReadStream(f).pipe(res);
  }).catch(() => res.writeHead(404).end('Không tìm thấy'));
}

const may = createServer(async (req, res) => {
  try {
    // Chỉ nhận yêu cầu từ chính trang này.
    if (![`localhost:${CONG}`, `127.0.0.1:${CONG}`].includes(req.headers.host)) return res.writeHead(403).end();
    const url = new URL(req.url, DIA_CHI), duong = decodeURIComponent(url.pathname);
    if (duong === '/api/mo-hinh') {
      res.writeHead(200, { 'content-type': 'application/json', 'cache-control': 'no-store' });
      return res.end(JSON.stringify(await danhSach()));
    }
    if (duong === '/api/danh-muc') {
      const { loai } = JSON.parse(await readFile(join(GOC, 'danh-muc.json'), 'utf8').catch(() => '{"loai":{}}'));
      res.writeHead(200, { 'content-type': 'application/json', 'cache-control': 'no-store' });
      return res.end(JSON.stringify(loai));
    }
    if (duong === '/api/theo-doi') {
      res.writeHead(200, { 'content-type': 'text/event-stream', 'cache-control': 'no-store' });
      res.write(`data: ${JSON.stringify(await danhSach())}\n\n`);
      nguoiXem.add(res);
      return req.on('close', () => nguoiXem.delete(res));
    }
    if (duong === '/api/anh' && req.method === 'POST') {
      if (req.headers['content-type'] !== 'image/png' || req.headers.origin !== `http://${req.headers.host}`) return res.writeHead(403).end();
      const phan = [];
      let tong = 0;
      for await (const p of req) { tong += p.length; if (tong > 40e6) return res.writeHead(413).end(); phan.push(p); }
      const ten = (url.searchParams.get('ten') ?? 'mo-hinh').replace(/[^\p{L}\p{N}_-]+/gu, '-').slice(0, 60);
      const d = new Date(), so = (n) => String(n).padStart(2, '0');
      const file = `${ten}-${d.getFullYear()}${so(d.getMonth() + 1)}${so(d.getDate())}-${so(d.getHours())}${so(d.getMinutes())}${so(d.getSeconds())}.png`;
      await mkdir(ANH, { recursive: true });
      await writeFile(join(ANH, file), Buffer.concat(phan));
      return res.end(file);
    }
    if (req.method !== 'GET') return res.writeHead(405).end();
    for (const d of ['mo-hinh', 'chat-lieu', 'thuong-hieu']) if (duong.startsWith(`/${d}/`)) return guiFile(res, join(GOC, d), duong.slice(d.length + 2));
    return guiFile(res, WEB, duong === '/' ? 'index.html' : duong.slice(1));
  } catch (e) {
    console.error(e);
    if (!res.headersSent) res.writeHead(500);
    res.end();
  }
});

const moTrinhDuyet = () => { if (process.platform === 'win32' && !process.env.KHONG_MO) spawn('cmd', ['/c', 'start', '', DIA_CHI], { stdio: 'ignore', detached: true }).unref(); };
may.on('error', (e) => {
  if (e.code !== 'EADDRINUSE') throw e;
  console.log(`Cổng ${CONG} đang được dùng, có thể trang xem đã mở sẵn: ${DIA_CHI}`);
  moTrinhDuyet();
  process.exitCode = 1;
  setTimeout(() => process.exit(), 500);
});
await mkdir(MO_HINH, { recursive: true });
may.listen(CONG, '127.0.0.1', () => { console.log(`Trang xem: ${DIA_CHI}\nGiữ cửa sổ này mở. Đóng lại là tắt trang xem.`); moTrinhDuyet(); });
