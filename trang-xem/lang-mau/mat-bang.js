// Mặt bằng Làng mẫu. Sửa vị trí nhà, cây, đường ở đây, lưu lại rồi tải lại trang.
// Đơn vị mét: x sang đông, z xuống nam. Góc quay tính bằng độ: 0 là mặt tiền nhìn xuống nam, 180 nhìn lên bắc, 90 nhìn sang đông.

export const BIEN = { x: 122, z: 104 }; // người chơi đi tới đâu

// [mô hình, x, z, góc quay, cỡ, hình bảng hiệu]. Bảng hiệu: đường dẫn ảnh trong thuong-hieu/, hoặc chữ.
const O = 'nha-cua/nha-o/', CH = 'nha-cua/cua-hang/', CC = 'nha-cua/cong-cong/', CQ = 'do-vat/cho-que/', DP = 'do-vat/duong-pho/', RAO = 'do-vat/cong-trinh-do/';
const LON = 'cay-coi/cay-lon/', TD = 'cay-coi/tre-dua-chuoi/', XE = 'xe-co/xe-may-xe-dap/';
export const DO = [
  // phố cửa hàng, phía bắc đường làng
  [CH + 'pho-que-tap-hoa', 12, -11, 0, 1, 'sieu-thi/ba-nam'],
  [CH + 'pho-que-quan-pho', 17.3, -11, 0, 1, 'pho-bun/pho-khoi-som'],
  [CH + 'pho-que-ca-phe', 22.9, -11, 0, 1, 'ca-phe/hien-mua'],
  [CH + 'pho-que-tiem-vai', 28.4, -11, 0, 1, 'thoi-trang/lua-ha'],
  [CH + 'pho-que-tiem-sua', 33.4, -11, 0, 1, 'tra-sua/la-dua'],
  [CH + 'pho-que-thuoc', 38.4, -11, 0, 1, '=NHÀ THUỐC#1d6f5c'],
  [O + 'nha-ong-que', 43.5, -11, 0],
  [CC + 'buu-dien-que', 54.5, -12, 0, 1, '=BƯU ĐIỆN LÀNG#8a5a12'],
  [CC + 'uy-ban-que', 78, -15, 0, 1, '=NHÀ VĂN HOÁ LÀNG#8e2b1d'],
  // chợ
  [CC + 'cho-nha-long', 32, 22, 180, 1, '=CHỢ LÀNG#8e2b1d'],
  ...[[19.5, 9.2, 'rau'], [23, 9.2, 'qua'], [41, 9.2, 'hoa'], [44.5, 9.2, 'qua']].map(([x, z, t]) => [`${CQ}sap-${t}-que`, x, z, 180]),
  ...[[23.7, 25.4, 'ca'], [29, 25.4, 'ca'], [35, 25.4, 'rau'], [40.3, 25.4, 'qua']].map(([x, z]) => [CQ + 'ban-ghe-quan-coc', x, z + 9, 0]),
  [CQ + 'sap-ca-que', 22, 33.5, 0], [CQ + 'sap-rau-que', 26, 33.5, 0], [CQ + 'sap-qua-que', 38, 33.5, 0],
  [CQ + 'sap-rau-que', 49, 15, 90], [CQ + 'sap-hoa-que', 49, 19, 90],
  // trường làng
  [CC + 'truong-lang', -38, -46, 0, 1, '=TRƯỜNG LÀNG#8e2b1d'],
  [DP + 'cot-co-truong', -38, -26, 0], [DP + 'bang-tin-que', -51, -10, 0, 1, '=GÓC HỌC TẬP#24493a'],
  ['vui-choi/cong-vien/san-choi-que', -25, -17, 0],
  // trạm xá
  [CC + 'tram-xa-que', -82, -17, 0, 1, '=TRẠM XÁ#1d6f5c'],
  // đình, giếng, cổng làng
  ['nha-cua/dinh-chua/dinh-lang-que', 32, -58, 0, 1, '=ĐÌNH LÀNG#7a2f1c'],
  ['do-vat/nong-cu/gieng-khoi', 14, -38, 0],
  ['nha-cua/cong-chao/cong-lang-que', -104, 0, 90, 1.3, '=CỔNG LÀNG#8e2b1d'],
  // nhà mình
  [O + 'nha-ba-gian-que', -32, 26, 0], [O + 'bep-mai-tranh', -42.6, 35, 90], ['do-vat/nong-cu/lu-nuoc-que', -40, 29.4, 0],
  [RAO + 'cong-nha-que', -32, 46, 0], [XE + 'xe-so-que-xanh', -27.4, 35.5, 40], [XE + 'xe-dap-que', -39.6, 40, 80],
  // nhà bạn
  [O + 'nha-cap-bon', -62, 28, 0], [RAO + 'cong-nha-que', -62, 46, 0], [XE + 'xe-dap-que', -58, 36.6, 100],
  [O + 'nha-cap-bon-ngoi', -46, 64, 180], [XE + 'xe-so-que', -42.4, 55.6, 200],
  [O + 'nha-ong-que', -84, 30, 0], [O + 'nha-cap-bon-ngoi', -98, 28, 0], [O + 'nha-cap-bon', -20, 65, 180], [O + 'nha-ba-gian-que', -76, 66, 180],
  // cầu qua kênh, ngoài đường
  [DP + 'cau-xi-mang', 0, 79, 0],
  [DP + 'bang-tin-que', 5.6, 6.6, -45, 1, '=TIN LÀNG#24493a'],
  [CQ + 'quan-coc-tra-da', -7.5, 7.4, 180], [CQ + 'ban-ghe-quan-coc', -11, 7.6, 170],
  [DP + 'ghe-da-que', 8.6, -42.4, 40], [DP + 'ghe-da-que', 39, -45.4, 0], [DP + 'ghe-da-que', -46, -12, 0], [DP + 'ghe-da-que', -30, -12, 0], [DP + 'ghe-da-que', 5, 60, -90],
  // xe đậu trước phố
  ...[[14.2, 160], [15.1, 165], [19.6, 175], [25.3, 170], [26.2, 160], [35.8, 178], [51, 165]].map(([x, g], i) => [XE + (i % 3 ? 'xe-so-que' : 'xe-so-que-xanh'), x, -4.35, g + 90]),
  [XE + 'xe-dap-que', 30.8, -4.4, 85], [XE + 'xe-dap-que', 47.2, 10.5, 20], [XE + 'xe-so-que', 52, 11, 70], [XE + 'xe-so-que-xanh', 53.4, 11, 75], [XE + 'xe-dap-que', -26, -10.5, 90], [XE + 'xe-dap-que', -25, -10.5, 95], [XE + 'xe-dap-que', -24, -10.5, 88],
  // cây
  [LON + 'cay-da-que', 14, -50, 0], [LON + 'cay-phuong-que', -52, -24, 0], [LON + 'cay-phuong-que', -24, -26, 130, .92], [LON + 'cay-bang-que', -46, -17, 40], [LON + 'cay-bang-que', -32.5, -16, 200, .9],
  [LON + 'cay-xoai-que', -23.5, 38, 0, .95], [LON + 'cay-xoai-que', -70, 37, 80], [LON + 'cay-xoai-que', -54, 57, 20, .9], [LON + 'cay-bang-que', 60, 8, 0], [LON + 'cay-phuong-que', -6.5, 14, 60], [LON + 'cay-bang-que', 7, 34, 10, 1.1],
  [LON + 'cay-xoai-que', 66, -9, 0], [LON + 'cay-bang-que', 92, -8, 90], [LON + 'cay-xoai-que', -93, -12, 0], [LON + 'cay-xoai-que', -70, -10, 220], [LON + 'cay-xoai-que', -28, 60, 100, .85], [LON + 'cay-xoai-que', -9, 40, 100], [LON + 'cay-phuong-que', 6, 66, 0, .9],
  [LON + 'cay-bang-que', 20, -26, 10, .9], [LON + 'cay-xoai-que', 48, -28, 10], [LON + 'cay-xoai-que', 66, -30, 60, 1.1], [LON + 'cay-xoai-que', 12, 50, 80], [LON + 'cay-xoai-que', -8, -30, 0, 1.05], [LON + 'cay-bang-que', -66, -34, 0],
  ...[[-25.6, 31], [-25.4, 27], [-38.4, 41.6], [-68, 32], [-52, 44], [-90, 40], [22, -62], [42, -62], [25, -47.6], [39.4, -48.6]].map(([x, z], i) => [TD + 'cau-que', x, z, i * 70, .85 + i % 3 * .1]),
  ...[[-92, 73], [-66, 73.4], [-34, 73], [-12, 73.5], [14, 73], [36, 73.4], [58, 73], [80, 73.4], [58, -42], [61, -36], [40, -36.4], [-104, 52], [20, 86], [-40, 86], [70, 86], [100, 12]].map(([x, z], i) => [TD + 'dua-que', x, z, i * 77, .85 + i % 4 * .09]),
  ...[[-46, 27], [-46.4, 22], [-68, 43], [-38, 69], [-88, 44], [-14, 72], [-26, 70], [52, 36], [-70, 71], [8, 72], [30, 70], [44, 71]].map(([x, z], i) => [TD + 'bui-chuoi', x, z, i * 50, .9 + i % 3 * .1]),
  ...[[-110, -16], [-111, -24], [-110, -33], [-108, -42], [-110, 14], [-111, 22], [-110, 31], [-109, 40], [-112, 50], [-62, -56], [-14, -56], [-10, -62], [-66, -62], [50, -62], [55, -58], [104, -14], [106, -22], [104, 18], [106, 27], [-20, 14], [-24, 14.5]].map(([x, z], i) => [TD + 'bui-tre-que', x, z, i * 40, .8 + i % 4 * .12]),
  ...[[-48, 45], [-24, 45], [10, -30], [-73, -27], [-91, -27], [64, 12], [90, -24], [46, -20], [-55, 60], [-10, 60], [26, -36], [68, -22], [-4, 27], [-3.6, 46]].map(([x, z], i) => ['cay-coi/bui-co/bui-ram-que', x, z, i * 40, 1 + i % 3 * .15]),
];

// hàng rào: [kiểu, x0, z0, x1, z1]
export const HANG_RAO = [
  ['rao-gach-que', -60, -7, -41, -7], ['rao-gach-que', -35, -7, -17, -7], ['rao-gach-que', -17, -7, -17, -52], ['rao-gach-que', -60, -52, -60, -7],
  ['rao-gach-que', -46.2, 46, -34, 46], ['rao-gach-que', -30, 46, -20.6, 46],
  ['rao-dam-but', -20.6, 46, -20.6, 19], ['rao-dam-but', -49, 19, -49, 46],
  ['rao-tre-que', -76, 46, -64, 46], ['rao-tre-que', -60, 46, -49, 46], ['rao-tre-que', -76, 21, -76, 46],
  ['rao-dam-but', -57, 52.6, -49, 52.6], ['rao-dam-but', -42, 52.6, -33, 52.6], ['rao-tre-que', -33, 52.6, -33, 71],
  ['rao-dam-but', -92, -8, -86, -8], ['rao-dam-but', -78, -8, -70, -8],
];

// đường và sân: [loại, rộng, ...điểm]. nhua: đường nhựa; xi: bê tông; dat: đất; gach: sân gạch
export const DUONG = [
  ['xi', 7.4, [-128, 0], [128, 0]], ['nhua', 5.6, [-128, 0], [128, 0]],
  ['xi', 5.6, [0, -70], [0, 104]], ['nhua', 4.2, [0, 0], [0, 74]],
  ['xi', 3, [0, -36], [6, -36.5], [14, -41], [24, -43.5], [32, -46]],
  ['xi', 3, [0, 49], [-104, 49]], ['dat', 3, [-104, 49], [-116, 60]],
  ['dat', 2.4, [0, 90], [-60, 92], [-120, 91]], ['dat', 2.4, [0, 90], [70, 92], [120, 90]], ['dat', 2.6, [54, 30], [54, 72]], ['dat', 2.6, [54, 30], [54, 3]],
];
export const SAN = [ // [loại, x0, z0, x1, z1]
  ['xi', 8, -5.6, 60, -2.6], ['xi', 17, 3, 50, 36], ['xi', -58, -36, -18, -8], ['xi', -39.5, -8, -36.5, -2], ['gach', -40, 31, -24.5, 44], ['xi', -33.3, 43, -30.7, 49], ['dat', -68, 32, -55, 45], ['xi', -63, 40, -61, 49],
  ['dat', -52, 52, -40, 59], ['xi', -90, -11, -74, -3], ['gach', 20, -52, 44, -43], ['xi', 66, -9, 90, -3], ['dat', -31, -22, -18, -12], ['dat', -26, 53, -14, 60], ['dat', -84, 50, -68, 61], ['xi', 47, -7.5, 62, -3], ['dat', -104, 33, -80, 47],
  ['dat', -11, -52, -3, -34], ['dat', 6, 30, 16, 44], ['dat', -14, 5, -4, 10],
];
export const AO = [{ x: 46, z: -52, rx: 0, rz: 0 }, { x: 57, z: -50, rx: 8, rz: 10 }, { x: -92, z: 58.5, rx: 8, rz: 5 }].filter((a) => a.rx);
export const KENH = { z: 79, rong: 8 };
export const RUONG = [[62, -92, 130, -34], [-54, -92, -4, -62], [-130, -92, -68, -48], [64, 34, 130, 70], [-130, 96, 130, 130]];
export const VIA_HE = [8.6, -5.5, 47, -3.5]; // vỉa hè lát gạch trước dãy phố

export const NOI = [ // nơi bấm để tới
  ['Nhà mình', -32, 41, 0, 'nha'], ['Nhà bạn thứ nhất', -62, 42, 0, 'nha'], ['Nhà bạn thứ hai', -46, 53.5, 180, 'nha'],
  ['Chợ làng', 32, 6.8, 180, 'cho'], ['Phố cửa hàng', 20, 1.5, 0, 'cho'], ['Trường làng', -38, -12, 0, 'chung'], ['Trạm xá', -82, -6, 0, 'chung'],
  ['Bưu điện', 54.5, -4, 0, 'chung'], ['Nhà văn hoá', 78, -4, 0, 'chung'], ['Đình làng, cây đa', 32, -44, 0, 'chung'], ['Sân chơi', -23, -9, 0, 'chung'], ['Cầu qua kênh', 0, 69, 180, 'chung'], ['Cổng làng', -114, 0, -90, 'chung'],
];

// người trong làng: [mô hình, x, z, hướng nhìn, các điểm đi qua đi lại]
export const DAN = [
  ['co-ban-rau', 19.5, 10.6, 180], ['ba-ban-qua', 23, 10.6, 180], ['co-ban-rau', 41, 10.6, 180], ['ba-ban-qua', 44.5, 10.6, 180], ['co-ban-rau', 23.8, 21, 180], ['ba-ban-qua', 29, 21, 180], ['anh-tho', 35, 21, 180], ['co-ban-rau', 26, 32.2, 0], ['ba-ban-qua', 38, 32.2, 0], ['co-ban-rau', 47.6, 19, 90],
  ['chu-xe-om', 51.2, 9.7, 200], ['anh-tho', -8.6, 9, 200], ['ba-ban-qua', -7.6, 6.3, 180],
  ['chu-xe-om', 10, 1.2, 0, [10, 1.2], [58, 1.6], [58, -1.6], [10, -1.4]], ['co-ban-rau', -20, 2, 0, [-90, 2], [-6, 2], [-6, -2], [-90, -2]], ['hoc-sinh', -38, -14, 0, [-38, -14], [-38, 1], [-6, 1.4], [-38, 1]],
  ['hoc-sinh', -34, -22, 0, [-34, -22], [-46, -22], [-46, -31], [-32, -31]], ['hoc-sinh', -25, -14.4, 210], ['anh-tho', 0, 20, 0, [1, 8], [1, 70], [-1, 70], [-1, 8]], ['ba-ban-qua', -70, 49, 0, [-90, 49.4], [-6, 49.4], [-6, 48.6], [-90, 48.6]], ['anh-tho', 28, 5, 0, [18, 5.6], [46, 5.6], [46, 6.6], [18, 6.6]],
];
// chỗ đứng của người chơi và bạn bè
export const VAI = { 'nguoi-choi': [-32, 41, 0, 'Mình'], 'ban-1': [-60, 38.5, 20, 'Bạn thứ nhất'], 'ban-2': [-47.4, 54.6, 0, 'Bạn thứ hai'], 'ban-3': [-6.2, 8.8, 200, 'Bạn thứ ba'] };
