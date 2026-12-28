# Nhật ký phát triển BlenderAI

Lịch scheduled-task:b9532731-097b-4266-a746-e06570d42047 đã tắt theo yêu cầu người dùng ngày 28/12/2026. Không có lượt chạy kế tiếp. Map vẫn tạm dừng.

## 27/12/2026 · Đèn và lối vào

- Đã xuất hai mẫu đèn trong viet-nam-26/den bằng run.py -- lighting. Tệp nguồn ở script-blender/vn26/lighting.py. Chưa thêm vào danh mục tĩnh 235 mẫu. Kho chính tự quét GLB mới.
- Chỉnh tour.js và tour.html trong script-blender/vn26, chạy node .tour-tools/build.cjs để cập nhật bản trực tiếp. Phím N đổi sáng tối, L bật tắt đèn. Một nguồn sáng động cho tầng và căn đang xem để tiết kiệm chi phí. Đèn được ghép khi chạy trình xem, chưa nhúng vào Blender từng nhà. Trạng thái đèn giữ trong phiên. Gói ZIP cũ chưa cập nhật.
- Kiểm thử bằng node .tour-tools/lights.cjs (cần server cổng 5180), keys.cjs và stairs.cjs. Kiểm tra danh sách lỗi của từng nhà trong log, vì stairs.cjs không báo mã thoát lỗi cho mọi trường hợp.
- Tiếp theo ưu tiên công tắc gắn tường tương tác ở cửa, kiểm tra vị trí đèn với trần dốc và tránh chiếu qua vách, sau đó thêm tương tác ngồi ghế và đồ gia dụng. So sánh chi phí vẽ trước và sau. Giữ các bản gốc.

## 27/12/2026 · Công tắc
- Đã đổi lịch từ 30 phút xuống một phút khi phiên rảnh theo yêu cầu. Tiếp tục ngay khi có lượt, không chủ động chờ.
- Công tắc ở tầng trệt bên trong cửa căn đang chọn, 32 vị trí trên tường và 14 trên khung. Nhìn vào công tắc gần cửa rồi nhấn E hoặc bấm lời nhắc. Mô hình dùng chung trong trình xem, chưa xuất riêng. Đã chạy .tour-tools/switch.cjs trên nhà ống và tiệm điện thoại và kiểm tra lại stairs.cjs đủ 38 công trình. Chưa xem trực quan mọi vị trí.
- Tiếp theo làm tương tác ngồi và đứng dậy ở sofa nhà ống, kiểm tra va chạm và góc nhìn, mở rộng dần.

## 27/12/2026 · Sofa nhà ống
- Đã cập nhật tour.js nguồn và bản chạy. Đến gần đầu sofa, nhìn về ghế, nhấn E hoặc bấm lời nhắc để ngồi và đứng. Hai chỗ mỗi tầng nhà ống 2, 3, 4 tầng. Hạ camera, khóa đi bộ khi ngồi và khôi phục chỗ đứng ban đầu.
- Edge qua .tour-tools/sofa.cjs kiểm tra 18/18 vị trí, có đặt sẵn điểm tiếp cận cạnh ghế. Kiểm tra độ cao, khóa đi bộ và điểm trở về. Ảnh .tour-tools/sofa.png. Đã sửa sai lệch khi đứng dậy. Chưa thử đi từ ngoài cửa tới từng đệm. Chưa có hoạt ảnh cơ thể.
- Tiếp theo ưu tiên mẫu điều khiển TV cầm tay Blender và GLB gần/xa, kết hợp bật màn hình từ sofa tầng trệt. Kiểm tra mẫu trùng trước khi dựng.

## 27/12/2026 · Điều khiển TV
- Đã kiểm tra tên trùng, tạo tv_remote.py bằng bộ kit VN26. Mẫu viet-nam-26/vat-pham/dieu-khien-tv có Blender, GLB gần 1.348 tam giác (89.696 byte), xa 60 tam giác (4.392 byte). Kho chính tự quét mẫu. Chưa thêm vào danh mục tĩnh.
- Bản tham quan ghép điều khiển lên bàn và màn hình TV vào nhà ống 2–4 tầng. Ngồi sofa tầng trệt rồi nhấn T hoặc bấm nút TV. Mỗi nhà giữ trạng thái riêng trong phiên. Tranh Vịnh Hạ Long tĩnh dùng chung, chưa có video, âm thanh hay động tác cầm.
- Đã chạy node .tour-tools/build.cjs và node .tour-tools/tv.cjs trên Edge. Sáu trường hợp tầng trệt và tầng hai của ba nhà đều đạt, kiểm tra ảnh .tour-tools/tv.png. Bài thử đặt sẵn vị trí gần sofa. ZIP cũ chưa cập nhật.
- Tiếp theo ưu tiên tương tác nằm và rời giường tầng trên, tránh vướng bàn và kiểm tra khoảng cách tới gối. Giữ map tạm dừng.

## 27/12/2026 · Nằm nghỉ
- Ba nhà ống có 6 giường đôi trên các tầng trên. Đứng gần chân giường, hướng về phía giường, nhấn E hoặc bấm lời nhắc. Chọn gối theo phía đứng. Camera hạ còn 0,86 m, có thể nhìn quanh. Rời giường trở lại chỗ cũ. Đã cập nhật tour.js và build.cjs đã chạy.
- Edge qua .tour-tools/bed.cjs kiểm tra cả 12 chỗ nằm, vị trí gối, độ cao, khóa đi bộ và điểm trở về. Ảnh .tour-tools/bed.png. Kiểm thử lại .tour-tools/tv.cjs đạt 6 trường hợp. Kiểm thử đặt điểm gần chân giường, chưa đi trọn tuyến từ ngoài cửa và chưa có hoạt ảnh cơ thể. ZIP cũ chưa cập nhật.
- Tiếp theo kiểm tra mẫu trùng rồi dựng đèn ngủ để bàn Việt Nam, bố trí gần giường nếu đủ chỗ. Giữ map tạm dừng.

## 27/12/2026 · Đèn ngủ gốm ngọc
- Đã kiểm tra trùng tên, dựng tủ đầu giường kèm đèn, nguồn script-blender/vn26/bedside.py. Mẫu viet-nam-26/den/den-ngu-gom-ngoc có Blender, GLB gần 1.592 tam giác 74.088 byte và xa 244 tam giác 13.012 byte.
- Bản tham quan ghép tủ vào 6 phòng ngủ nhà ống, có va chạm và phím B hoặc nút đèn ngủ. Trạng thái riêng từng tầng trong phiên, tái sử dụng một đèn cho tầng hiện tại. Đã giảm độ sáng và tách vật liệu chụp đèn để giữ màu men, xem .tour-tools/bedside.png.
- Edge qua .tour-tools/bedside.cjs đạt 6/6 lần, kiểm tra điểm va chạm, khoảng trống phía trước, bật tắt và nằm dậy bên phải. Chưa đi trọn tuyến từ cửa. Chưa cập nhật ZIP và danh mục tĩnh.
- Tiếp theo thêm tương tác kéo ngăn tủ có kiểm tra khoảng trống và va chạm, giữ bản gốc và tạm dừng map.

## 27/12/2026 · Tủ hai ngăn kéo
- Giữ nguyên tệp đèn gốc, thêm biến thể viet-nam-26/den/tu-keo-gom-ngoc qua bedside.py, Blender và GLB gần/xa. Bản xa đóng cố định. Bản tham quan dùng biến thể mới, phím F/G hoặc nút khi nhìn vào tủ từ phía trước. Hai ngăn kéo độc lập 22,2 cm, nhớ trạng thái theo phòng trong phiên, có chặn va chạm và nhắc lùi lại.
- Đã build lại. Edge chạy .tour-tools/drawers.cjs đạt cả 6 phòng, kiểm tra mở từng ngăn, cả hai, khóa khi đứng sát, vùng va chạm và đóng lại. .tour-tools/bedside.cjs đạt 6/6. Đã dời nút sang trái sau khi xem .tour-tools/drawer.png. Thử từ vị trí đặt sẵn, ngăn còn trống, chưa cập nhật ZIP.
- Tiếp theo kiểm tra mẫu để thêm đồ dùng nhỏ có thể lấy/cất trong ngăn, giữ map tạm dừng.

## 27/12/2026 · Đèn pin bỏ túi
- Đã kiểm tra trùng tên, dựng mẫu viet-nam-26/vat-pham/den-pin-bo-tui bằng pocket_light.py, có Blender và hai GLB. Cập nhật trình xem qua .tour-tools/build.cjs. Mở ngăn trên bằng F, V lấy hoặc cất tại đúng tủ, H bật tắt chùm sáng theo hướng nhìn. Mang được qua các tầng, tự trả về khi đổi công trình.
- .tour-tools/torch.cjs trên Edge đã thử từ điểm đặt trước trong cả 6 phòng, kiểm tra không cất khi đóng, đổi tầng bằng menu và cất lại. Ảnh torch.png và torch-beam.png trong .tour-tools. Chưa có tay cầm hoặc bóng đổ, ZIP và danh mục tĩnh chưa cập nhật.
- Tiếp theo kiểm tra chi phí nguồn sáng và hạn chế ánh sáng xuyên vách, giữ map tạm dừng.

## 27/12/2026 · Bóng đèn pin
- Đã build trình xem với bản đồ bóng PCF 512 × 512 riêng cho đèn pin. Cập nhật khi đổi góc nhìn, vị trí, cửa, ngăn kéo hoặc phòng. Tái sử dụng bóng khi đứng yên. Chưa áp dụng cho đèn trần và đèn ngủ.
- Edge qua .tour-tools/beam-shadow.cjs, đo một điểm trên tấm thử sau cửa từng nhà ống khi tắt các nguồn sáng khác. Kênh đỏ 183 khi bỏ bóng, 0 khi cửa đóng có bóng, 183 khi mở. Số lệnh drawElements ở ba góc thử khi bỏ bóng lần lượt 21/25/27, cập nhật bóng 32/38/40, giữ yên 21/25/27. Đây là số lệnh, chưa đo FPS hay mọi vách.
- Đã chạy lại .tour-tools/torch.cjs đạt 6/6 phòng và xem ảnh .tour-tools/torch-beam.png. Chưa cập nhật ZIP. Tiếp theo ưu tiên mẫu quạt có thể bật tắt, soát mẫu trùng và cập nhật bóng khi cánh quay. Map tiếp tục tạm dừng.

## 27/12/2026 · Quạt đứng
- Tái sử dụng GLB noi-that/quat-dung của VN26 với trục Canh quat, giữ tệp gốc. Build lại trình xem. Nhà ống có quạt cạnh sofa trên 9 tầng, Q hoặc nút Quạt chuyển tắt → 1 → 2 → 3 → tắt, tăng giảm tốc từ từ, nhớ mức từng tầng trong phiên. Dùng lại một mẫu trên tầng hiện tại. Cánh đang quay chỉ yêu cầu tính lại bóng đèn pin khi ở trong chùm sáng.
- Edge qua .tour-tools/fan.cjs đạt 9/9 tầng từ điểm đứng đặt sẵn, kiểm tra tốc độ, va chạm, cờ cập nhật bóng khi chiếu vào và quay đi, ẩn nút khi đổi mẫu. Xem .tour-tools/fan.png. stairs.cjs đủ 38 công trình không lỗi tuyến trong fan-stairs.log và sofa.cjs đạt 18/18. Chưa có đảo hướng đầu quạt, chưa cập nhật ZIP.
- Tiếp theo cân nhắc nâng cấp cụm đầu quạt đảo hướng với lồng và trục quay đồng bộ hoặc bổ sung đồ gia dụng ở bếp sau khi kiểm kê. Giữ map tạm dừng.

## 27/12/2026 · Quạt đảo gió
- Đã tái sử dụng phần đầu quạt từ buildings.py, tạo biến thể fan_swing.py và thêm hỗ trợ quan hệ cha con trong kit.py. Giữ tệp quạt cũ. Mẫu noi-that/quat-dao-gio có Blender, GLB gần 85.880 byte, xa 9.836 byte. Bản xa tĩnh. Đã build lại trình xem.
- Q bật quạt và chuyển tốc độ, O giữ hướng hiện tại hoặc tiếp tục đảo ±35°. Lưu riêng từng tầng trong phiên, cánh vẫn quay khi giữ hướng. Edge chạy .tour-tools/swing.cjs qua 9 tầng, kiểm tra trục cánh, góc, đế, giữ hướng, tốc độ, cờ bóng và đổi nhà. Kiểm tra ảnh .tour-tools/swing.png. Chuyển động do trình xem điều khiển, chưa đóng gói lại ZIP.
- Tiếp theo kiểm tra tủ lạnh ở bếp nhà ống và kho nội thất để bổ sung tương tác nếu phù hợp, tránh dựng trùng. Giữ map tạm dừng.

## 27/12/2026 · Tủ lạnh nhà ống
- Kiểm tra mẫu tu-lanh cũ có thân đặc. Dựng khoang rỗng đúng kích thước bếp và bỏ chậu cây chắn cửa trong 3 bản nhà riêng. Blender chạy tour.py -- --kitchen xuất vào tham-quan-bep, trang-xem/tham-quan/bep.js và data/bep-*.js. Chạy node .tour-tools/build.cjs sau khi sửa trình xem. Giữ nguyên bản tham-quan cũ. Khi thay kích thước cần xuất lại cả bản bếp.
- Tầng trệt, hướng về tủ từ khoảng 1,4 m. Z ngăn đá, C ngăn mát. Cửa trái mở 90 độ, chặn vùng quét, tính lại bóng khi chuyển động. .tour-tools/fridge.cjs thử đường đi từ ngoài qua cửa tới bếp bằng move, kiểm tra ở gần và xa, 6 cánh và va chạm đều đạt. Ảnh .tour-tools/fridge.png. stairs.cjs qua 38 công trình, log kitchen-stairs.log. Đồ uống và hộp còn tĩnh, ZIP chưa cập nhật.
- Tiếp theo cho lấy nước và cất lại khi ngăn mát mở, kiểm tra mẫu đồ uống hiện có. Giữ map tạm dừng.

## 27/12/2026 · Chai nước Giọt Đèo
- Dùng lại mẫu do-uong/chai-nuoc trong trình xem ba nhà ống, giữ nguyên Blender gốc. C mở ngăn mát, X lấy/cất, U uống. Có chuyển động nắp và nghiêng chai. Chọn bốn lần uống mỗi chai, lưu riêng từng nhà trong phiên. Đổi nhà tự trả chai về tủ. Chưa có bàn tay, mực nước trong chai chỉ thể hiện bằng bộ đếm và chưa có cách châm thêm.
- Đã build và chạy .tour-tools/water.cjs trên Edge qua ba bếp. Kiểm tra không cất khi cửa đóng, chống uống lặp, giữ số phần còn lại khi cất và lấy lại, thử uống hết ở nhà hai tầng. Đã xem .tour-tools/holding.png và sip.png. ZIP cũ chưa cập nhật.
- Tiếp theo kiểm tra mẫu bình lọc nước hoặc cây nước trong kho và tạo điểm châm nước cho chai, không bật lại map.

## 27/12/2026 · Máy lọc nước để bàn
- Không thấy mẫu trùng tên. Dựng purifier.py, xuất viet-nam-26/noi-that/may-loc-nuoc-de-ban có Blender, GLB gần 80.184 byte, xa 9.864 byte. Ghép máy bên trái chậu rửa trong trình xem 3 nhà ống, giữ bản nhà gốc. Sau khi lấy chai và uống, nhìn máy từ khoảng 1 m rồi nhấn P để châm lại 4 phần. Đi lùi hoặc quay đi hủy, không tăng phần.
- Đã build và thử .tour-tools/refill.cjs trên Edge cả 3 nhà, châm chai rỗng và chai đã uống một phần, thử quay đi rồi thử đi lùi, ngăn châm chai đầy, uống lại sau khi châm. Xem .tour-tools/filter.png. Chưa có tay cầm, mô phỏng dòng chảy đơn giản, chưa đóng lại ZIP.
- Tiếp theo nên cập nhật gói tham quan ngoại tuyến riêng gồm các nâng cấp gần đây và kiểm thử khi giải nén không có server. Giữ map tạm dừng.

## 27/12/2026 · Gói tham quan ngoại tuyến
- Đã tạo Tham-quan-38-tuong-tac.zip riêng, 67.059.358 byte và 192 tệp gồm 38 công trình (3 bản bếp mới), 8 vật dụng bổ sung, Blender, GLB, hướng dẫn và trình xem. Không sửa ZIP cũ. Giải nén hết rồi mở MO-THAM-QUAN.html.
- Chạy python .tour-tools/package-tour.py --test sau khi build để đóng gói lại. Đối chiếu dữ liệu GLB nhúng, kiểm tra CRC, giải nén tạm và chạy .tour-tools/offline.cjs trên Edge chế độ offline file://. Đủ 38 mẫu vào được bên trong, 76 liên kết trỏ đến tệp cục bộ, thử quạt, đảo hướng, đèn ngủ, ngày đêm trong 3 nhà ống, không yêu cầu HTTP. Chưa kiểm thử mọi tương tác trong ZIP, chưa thử máy khác.
- Tiếp theo ưu tiên cải thiện cách hiển thị điều khiển khi có nhiều tương tác ở cửa sổ nhỏ, giữ map tạm dừng. Gói này là ảnh chụp tại thời điểm đóng gói, cần build và chạy lại lệnh trên khi cập nhật.

## 27/12/2026 · Giao diện cửa sổ nhỏ
- Ở chiều rộng tối đa 900 px, giữ chọn nhà và vào nhanh, đưa thiết bị, tầng, căn, tải tệp, tầm mắt và sơ đồ vào Tùy chọn. Chạm ngoài hoặc Esc đóng. Màn rộng đã tách chân trang khỏi bản đồ.
- Edge ngoại tuyến .tour-tools/hud.cjs thử cảm ứng mô phỏng 320×568, 360×740, 812×375 và chuột 950×600, 1366×768. Khi bật quạt ở 812×375 tổng chiều cao header/footer giảm từ 157 xuống 103 px, chưa tính nhãn vị trí nổi. Xem hud-360.png, hud-812.png. Chưa kiểm tra máy cảm ứng thật.
- Đã cập nhật hướng dẫn và chạy package-tour.py --test, ZIP 67.060.429 byte, 38 mẫu và 76 liên kết đạt. Lượt tiếp theo ưu tiên kiểm tra kho đồ bếp và bổ sung nồi cơm điện tương tác nếu có vị trí phù hợp. Giữ map tạm dừng.

## 27/12/2026 · Nồi cơm điện
- Tái sử dụng noi-that/noi-com có trục nắp, đặt bên phải bếp ba nhà ống. Trình xem thêm mặt kim loại có lỗ thoát hơi, lòng nồi, 100 hạt cơm dùng chung hình học và đèn trạng thái. K mở/đóng, J nấu 8 giây rồi tự giữ ấm, J lần nữa khi nắp đóng tắt giữ ấm. Lưu theo nhà trong phiên, không sửa Blender gốc. Chưa có thao tác xới cơm.
- Edge qua .tour-tools/rice.cjs đi từ cửa đến nồi cả ba nhà, thử khóa khi mở nắp, nấu, giữ ấm, tắt, xem .tour-tools/rice.png. Đã cập nhật hướng dẫn và đóng ZIP 67.176.151 byte, package-tour.py --test đạt 38 mẫu và 76 liên kết ngoại tuyến.
- Tiếp theo kiểm kê chén, muỗng và vá cơm, bổ sung thao tác xới cơm nếu phù hợp. Giữ map tạm dừng.

## 27/12/2026 · Xới cơm
- Đã kiểm kê, tạo rice_bowl.py và mẫu viet-nam-26/vat-pham/chen-men-lam-va-com, Blender, GLB gần 78.336 byte và xa 13.472 byte. Trình xem ba nhà ống có chén men lam, vá gỗ và thao tác I sau khi J nấu xong rồi K mở nắp. Khóa nắp và chống xới lặp trong lúc vá di chuyển. Một chén mỗi lượt nấu, bắt đầu lượt mới đặt lại chén, chưa có bàn tay hoặc thao tác bưng chén.
- Đã thử .tour-tools/serve.cjs trên Edge từ cửa vào bếp cả ba nhà, xem scoop.png và served.png. Cập nhật hướng dẫn, build và package-tour.py --test thành công 38 mẫu, 76 liên kết, ZIP 67.364.472 byte.
- Tiếp theo cân nhắc bưng chén tới bàn ăn và đặt xuống, kiểm tra tránh xung đột khi mang chai nước. Map tạm dừng.

## 27/12/2026 · Bưng cơm ra bàn
- Ba bếp nhà ống dùng phím M hoặc nút khi hướng về chén, đĩa gần bếp hoặc chỗ cũ trên bếp. Vá giữ tại bếp, chén di chuyển trong 0,4 giây. Chặn cầm đồng thời chai và chén. Phải đặt chén lại bếp trước khi nấu mẻ mới. Đổi nhà khi đang cầm đưa chén về điểm đặt trước đó.
- Đã chạy .tour-tools/carry.cjs trong Edge qua ba nhà từ cửa đến bếp, nấu, xới, bưng, đặt đúng đĩa và trả lại bếp. Ảnh .tour-tools/table-rice.png. carry-water.cjs thử hai chiều xung đột với chai ở ba nhà từ trạng thái đặt sẵn. Cập nhật hướng dẫn và ZIP, kiểm thử ngoại tuyến đủ 38 nhà và 76 liên kết.
- Chưa có tay nhân vật hay thao tác ăn. Tiếp theo xem xét ngồi ghế bàn ăn và dùng cơm, giữ map tạm dừng.

## 27/12/2026 · Ngồi dùng cơm
- Ghế phía bếp của 3 bàn ăn nhà ống hỗ trợ E ngồi và đứng, Y ăn 3 muỗng khi chén ở trên đĩa. Có hoạt ảnh muỗng, cơm vơi dần và giữ số muỗng nếu đứng dậy giữa bữa. Chén trống mang về bằng M. Chưa có tay nhân vật và chưa hỗ trợ ghế đối diện.
- .tour-tools/dinner.cjs qua 3 nhà trong Edge từ ngoài cửa tới nấu, xới, đặt chén, ngồi, chống nhấn lặp, đứng giữa bữa, ăn hết, mang chén về bếp. Xem .tour-tools/dinner.png. Đã cập nhật hướng dẫn và package-tour.py --test đạt 38 mẫu, 76 liên kết ngoại tuyến, ZIP 67.365.820 byte.
- Tiếp theo kiểm kê vật dụng rửa chén và thử rửa chén trống tại bồn bếp trước khi cất. Giữ map tạm dừng.

## 27/12/2026 · Rửa chén
- Tận dụng bồn và vòi trong 3 nhà ống. Bưng chén đã ăn hết, nhìn vòi bên phải máy lọc, nhấn M. Dòng nước, giọt bắn và nghiêng chén trong 2,3 giây. Quay đi hủy thao tác, rửa xong M đặt lại bếp. Rửa tùy chọn, chưa có bàn tay, bồn vẫn dạng mặt phẳng.
- .tour-tools/wash.cjs thử đủ ba nhà từ cửa qua nấu, ăn, hủy rửa rồi rửa lại và cất chén. Xem wash.png. Sau khi tăng khoảng hở lúc đổ nước, wash-quick.cjs kiểm tra lại cả ba từ trạng thái chén trống. Đã cập nhật hướng dẫn và ZIP 67.366.378 byte qua package-tour.py --test, đạt 38 mẫu và 76 liên kết.
- Tiếp theo ưu tiên cải thiện bồn rửa thành lòng chậu lõm có lỗ thoát và viền inox, soát kho chau-rua trước khi dựng. Giữ map tạm dừng.

## 27/12/2026 · Chậu rửa âm bàn
- Mẫu chau-rua cũ là chậu đôi có chân. Giữ nguyên mẫu đó, thêm sink.py tạo chau-am-inox riêng dạng chậu đơn (GLB gần 50.004 byte, xa 20.576 byte, Blender). tour.py -- --kitchen khoét mặt bàn và thân tủ, ghép đáy dốc, lưới, vòi cong liền vào 3 nhà bếp. Màu mô phỏng inox, chưa có phản chiếu kim loại thực.
- Edge .tour-tools/sink.cjs đo 4 điểm trên từng nhà bằng raycast, mặt bàn 0,885 m, viền 0,894 m, lưới 0,705 m. Đã kiểm tra hủy rửa, rửa lại, đặt chén từ trạng thái chén trống và xem sink.png. package-tour.py --test đạt 38 mẫu và 76 liên kết, ZIP 67.708.071 byte gồm cả chậu rời.
- Lượt sau ưu tiên kiểm tra kho và làm giá úp chén thoát nước cạnh bếp nếu đủ chỗ. Map tạm dừng.

## 27/12/2026 · Giá úp chén
- Dựng dish_rack.py sau khi kiểm kê. Mẫu noi-that/gia-up-chen rộng 27 cm, có khay dốc, máng và thanh đỡ. Blender, GLB gần 83.132 byte, xa 18.732 byte. Trình xem đặt giá bên phải bồn ở 3 nhà ống. M úp chén sạch, lấy lại và đặt cạnh nồi. Vị trí lưu theo nhà trong phiên. Chưa mô phỏng nước nhỏ giọt hoặc chén khô dần.
- Edge qua .tour-tools/rack.cjs từ trạng thái chén trống, kiểm tra chén bẩn, hủy rửa, rửa xong, úp rồi lấy lại ở cả ba bếp. Đã thử đổi nhà và quay lại ở nhà 2 tầng. Xem rack.png. Đã cập nhật hướng dẫn và ZIP 67.851.558 byte, thử ngoại tuyến 38 công trình và 76 liên kết.
- Tiếp theo ưu tiên cải thiện trải nghiệm lấy đồ và đặt đồ khi nhìn các điểm gần nhau trên cùng mặt bếp, thêm phản hồi trực quan về điểm đang chọn. Giữ map tạm dừng.

## 27/12/2026 · Dấu chọn chén và điểm đặt
- Trình xem dùng chung một vòng có kiểm tra độ sâu trên mặt bếp, bàn, giá và bồn của 3 nhà ống. Xanh ngọc là lấy, vàng là đặt hoặc rửa. Tính hướng nhìn 3D, loại điểm ngoài màn hình, cộng ưu tiên nhỏ cho lựa chọn hiện tại để giảm nhảy giữa hai điểm. Chỉ áp dụng cho M, chưa dò vật cản bằng tia.
- Edge .tour-tools/spot.cjs từ trạng thái chén trống qua cả ba bếp, kiểm tra chọn bồn, giá, bàn và mặt bếp, không thao tác khi nhìn lên và thử mép màn hình 360×740 ở nhà hai tầng. Xem rack-guide.png và rack-pick.png. Build, hướng dẫn và ZIP 67.852.016 byte đã cập nhật, package-tour.py --test đạt 38 mẫu và 76 liên kết.
- Tiếp theo ưu tiên kiểm tra tầm với qua vật cản khi chọn vật phẩm trong bếp, tránh làm tăng chi phí mỗi khung hình. Map tạm dừng.

## 27/12/2026 · Kiểm tra đường nhìn khi bưng chén
- Tái hiện lỗi M xuyên chậu cây tại bàn ăn ở tầm mắt 1,2 m. Đã thêm tia kiểm tra tới tâm mục tiêu qua mô hình nhà, nồi, máy lọc và giá úp. Chỉ xét điểm đã chọn và lưu kết quả theo vị trí camera, mục tiêu, thay đổi cửa tủ lạnh hoặc nồi. Chỉ áp dụng thao tác chén, chưa mô phỏng toàn bộ quỹ đạo cánh tay.
- Edge .tour-tools/reach.cjs đạt 3 nhà × 6 góc đứng, 9 bị che và 9 thông. Mỗi vị trí thử thêm 100 lượt chọn khi đứng yên không phát sinh tia mới. spot.cjs và carry.cjs đều đạt 3 nhà. Hướng dẫn và ZIP đã cập nhật 67.852.252 byte, package-tour.py --test đạt 38 mẫu, 76 liên kết.
- Tiếp theo ưu tiên kiểm kê mẫu bếp gas, thêm tương tác thiết bị nấu còn thiếu. Giữ map tạm dừng.

## 27/12/2026 · Bếp gas đôi trong ba nhà ống
- Kho đã có mẫu rời noi-that/bep-gas và mặt bàn có sẵn hai đầu bếp. Giữ nguyên Blender và GLB, bổ sung vành đồng, kiềng và vòng lửa dùng InstancedMesh trong tour.js. Phím 1/2 hoặc nút trên màn hình đổi riêng từng bên từ tắt sang nhỏ, lớn rồi tắt. Tự tắt khi ra xa hơn 1,52 m hoặc đổi nhà.
- Build lại, chạy Edge .tour-tools/gas.cjs đạt ba nhà, thử phím và nút, quay lưng, rời bếp. Đã xem gas.png và chạy carry.cjs đạt cả ba nhà. Hướng dẫn và ZIP 67.853.265 byte đã cập nhật. package-tour.py --test đạt 38 mẫu, 76 liên kết và ba biến thể bếp.
- Lửa hiện chỉ là hiệu ứng trong trình xem. Tiếp theo kiểm kê ấm nước hoặc nồi có sẵn để thêm thao tác đặt lên kiềng và đun. Map tiếp tục tạm dừng.

## 27/12/2026 · Ấm men hoa mai
- Kiểm kê kho, dựng mới kettle.py → vat-pham/am-men-hoa-mai, GLB gần 97.184 byte, xa 16.236 byte. Blender 5.3 mở lại đạt verify_blend.py. Ba nhà ống có ấm mặc định bên trái, phím 3 đổi kiềng khi tắt cả hai bếp. Lửa nhỏ/lớn đun từ nguội trong 16/8 giây mô phỏng, hơi thoát từ vòi, sôi thì tắt đúng bên và khóa 4 giây.
- Edge gas.cjs, boil.cjs và reach.cjs đạt cả ba nhà. Kiểm tra bật nhầm bếp, khóa dời ấm, tự tắt và đặt lại khi đổi nhà. Đã xem gas.png, boil.png. Bổ sung ấm vào danh sách đóng gói, package-tour.py --test đạt 38 mẫu, 76 liên kết, ZIP 212 mục 68.053.297 byte.
- Ấm có sẵn nước, đổi bên tức thì, chưa rót được. Tiếp theo thêm thao tác rót ra tách và tách riêng phần hơi nước khỏi kiểm tra vật cản khi với chén. Map tiếp tục tạm dừng.

## 27/12/2026 · Rót trà hoa mai
- Kiểm kê kho, tạo teacup.py và vat-pham/tach-tra-hoa-mai có đĩa lót. Blender 5.3 mở lại đạt verify_blend.py, GLB gần 65.964 byte, xa 16.568 byte. Khi nước đã sôi và hai bếp tắt, nhấn 4 để nhấc ấm, rót đầy tách rồi trả lại kiềng. Thu gọn nút khi rót. Hơi nước bay lên và không chặn tia kiểm tra tầm với.
- Edge .tour-tools/tea.cjs đạt ba nhà, cả hai kiềng, phím và nút bấm, khóa rót nguội, rót lặp và bật bếp trong khi rót. Đo độ lệch ngang giữa vòi và tâm tách dưới 0,1 mm lúc thử. Đã xem tea.png, reach.cjs đạt ba nhà. Build, hướng dẫn và ZIP 68.209.932 byte đã cập nhật, package-tour.py --test đạt 38 mẫu và 76 liên kết.
- Mỗi lần tải nhà có một tách, chưa uống được, chưa mô phỏng tay cầm. Tiếp theo thêm nhấc tách, uống và đặt lại, kiểm tra giao diện hẹp. Giữ map tạm dừng.

## 27/12/2026 · Nhấc tách và uống trà
- Lưu bản cũ ở .tour-tools/backup-teacup-static, tách Cup khỏi đĩa trong teacup.py. Blender 5.3 mở lại đạt verify_blend.py. GLB gần 66.776 byte, xa 16.568 byte. Khi hai bếp tắt và cách tách đầy tối đa 1,05 m, phím 5 nâng tách, nghiêng uống và trả về đĩa trong 2,8 giây. Phím 4 rót tiếp được. Điều chỉnh khoảng cách theo màn hình, dời bảng bếp và ẩn nút nồi khi uống.
- Edge .tour-tools/sip.cjs đạt 3 nhà, cả nút và phím, đun → rót → uống → rót lại, thử khóa bếp và chống lặp. Đã xem sip-ready.png và sip-tea.png ở 360 × 740. reach.cjs đạt cả ba nhà. Build, hướng dẫn và ZIP 68.205.151 byte đã cập nhật, package-tour.py --test đạt 38 mẫu và 76 liên kết.
- Chưa dựng tay, chưa trừ nước trong ấm sau mỗi lần rót. Tiếp theo giới hạn dung tích và thêm thao tác châm nước từ máy lọc. Map tiếp tục tạm dừng.

## 27/12/2026 · Châm ấm ở máy lọc
- Tận dụng ấm men và máy lọc sẵn có trong ba nhà ống. Quy ước 4 tách mỗi ấm, trừ một lần khi rót xong, khóa đun cạn. Nhấn 6 mang ấm cạn, P châm trong 2,4 giây, 6 đặt lại đúng kiềng. Quay đi hoặc rời máy sẽ hủy châm. Phải đun lại nước mới.
- Edge .tour-tools/kettle-fill.cjs đạt 3 nhà với cả hai kiềng, tua nhanh mô phỏng đun, rót và uống, kiểm tra đủ 4 lượt, khóa rót lặp, châm ngắt quãng, châm đầy theo thời gian thực và đun lại. Sai lệch dòng nước và đầu vòi dưới 0,1 mm. Đã xem kettle-fill.png ở 360 × 740, xoay quai để thấy vòi. refill.cjs kiểm tra chai nước đạt 3 nhà. Build, hướng dẫn và ZIP 68.205.857 byte đã cập nhật, package-tour.py --test đạt 38 mẫu và 76 liên kết.
- Chỉ châm khi cạn, chưa lưu lượng nước qua lần tải nhà, chưa dựng tay. Tiếp theo ưu tiên tối ưu cập nhật giao diện bếp khi đứng yên và đo số lần ghi DOM. Map tiếp tục tạm dừng.

## 27/12/2026 · Giảm cập nhật giao diện khi đứng yên
- Đo bằng MutationObserver trên document.body trong Edge, 60 khung hình sau khi đứng trước bếp từng nhà ống. Trước sửa cả 3 nhà đều có 660 thay đổi hidden và 60 childList. Sau khi chỉ cập nhật thuộc tính ẩn, khóa nút và nhãn khi giá trị đổi trong tour.js, cả ba đều còn 0 thay đổi trong cùng phép đo.
- .tour-tools/idle-dom.cjs kiểm tra thêm bật bếp, quay đi và rời bếp. kettle-fill.cjs và spot.cjs đều đạt 3 nhà. Đã build và chạy package-tour.py --test đạt 38 mẫu, 76 liên kết, 3 biến thể bếp. ZIP 216 mục, 68.205.943 byte.
- Chỉ đo thay đổi DOM khi đứng yên, chưa đo FPS hay tải GPU. Tiếp theo kiểm kê bộ phin cà phê và ly thủy tinh để dựng mẫu Việt Nam còn thiếu. Map tiếp tục tạm dừng.

## 27/12/2026 · Pha cà phê phin tại bàn ăn
- Kho đã có do-uong/phin. Lưu bản gốc tại .tour-tools/backup-phin-static và nâng cấp trong goods.py. Tách cà phê, nắp, thân phin, thêm gân ly, viền, tay cầm và lớp sữa. Blender 5.3 verify_blend.py đạt. GLB gần 101.032 byte sau tối ưu vành ly (bản thử 123.568, gốc 29.088), xa 16.680 byte. Bản gần nặng hơn gốc để có phần chuyển động.
- Ba nhà ống dùng E ngồi bàn ăn, 7 pha trong 10 giây mô phỏng. Edge phin.cjs đạt 3 nhà, thử phím, nút, khóa lặp, tua nhanh cuối chu trình, xem ảnh 360 × 740. Đã chuyển phin sang phải sau khi phát hiện che đường lấy chén, reach.cjs đạt lại 18 góc. Build và ZIP 68.377.038 byte, 220 mục. package-tour.py --test đạt 38 mẫu, 76 liên kết.
- Mặc định phin có sẵn bột và nước, một ly mỗi lần tải nhà, chưa uống được. Tiếp theo thêm thao tác khuấy sữa và uống cà phê tại bàn. Map tạm dừng.

## 27/12/2026 · Khuấy sữa và uống cà phê
- Sao lưu mẫu phin vào .tour-tools/backup-phin-brew. Tách Milk khỏi đáy ly trong goods.py, Blender 5.3 mở lại đạt verify_blend.py. GLB gần 101.876 byte, xa 16.680 byte. Sau khi phin nhấc khỏi ly, dùng 8 để khuấy và hòa màu hai lớp, 9 để nâng ly, uống và đặt lại ly rỗng. Khóa thao tác ăn và đứng dậy trong lúc khuấy hoặc uống.
- Edge .tour-tools/phin.cjs đạt cả ba nhà, thử phím và nút, chặn uống trước khi khuấy, chống lặp, kiểm tra phin đứng yên và ly về bàn. Tua nhanh phần cuối pha, chạy khuấy và uống theo thời gian thực. Đã xem stir.png và drink-coffee.png ở 360 × 740. reach.cjs đạt 18 góc lấy chén. Build, hướng dẫn và ZIP 68.379.074 byte đã cập nhật, package-tour.py --test đạt 38 mẫu, 76 liên kết.
- Mỗi lần tải nhà vẫn chỉ pha một ly. Muỗng khuấy và thành ly trong suốt chỉ có trong trình xem, chưa có tay nhân vật. Tiếp theo kiểm kê mẫu đồ ăn sáng Việt Nam cho bàn ăn. Map tiếp tục tạm dừng.

## 27/12/2026 · Bánh cuốn chả lụa
- Kho có khuôn thương hiệu nhưng chưa có suất bánh cuốn. Tạo banh_cuon.py và mon-an/banh-cuon-cha-lua gồm bốn cuốn, chả, lá chuối, hành phi, rau và nước chấm. Blender 5.3 mở lại đạt verify_blend.py, GLB gần 146.844 byte, xa 30.700 byte. Tích hợp trên đĩa phía đối diện ghế bếp trong ba nhà ống.
- Edge breakfast.cjs đo phần bánh rộng 224 mm trên đĩa 254 mm, sai lệch mặt tiếp xúc dưới 0,001 mm cả ba nhà. Xem breakfast-close.png và breakfast-2.png ở 360 × 740. Đã sửa gân lá và hành phi. reach.cjs đạt 18 góc. Build, hướng dẫn và ZIP 68.629.014 byte, package-tour.py --test đạt 38 mẫu và 76 liên kết.
- Mẫu trưng bày, chưa gắp ăn được. Tiếp theo tách các cuốn để tương tác gắp bằng đũa và chấm nước mắm. Map tiếp tục tạm dừng.

## 27/12/2026 · Gắp bánh cuốn và chấm nước mắm
- Sao lưu mẫu cũ trong .tour-tools/backup-banh-cuon-static. Tách Roll0–Roll3 kèm nhân và hành phi, thêm điểm Tip0–Tip3 và Sauce. Blender 5.3 mở lại đạt verify_blend.py. GLB gần 150.936 byte, xa 31.184 byte. Khi ngồi bàn ăn, nhấn 0 hoặc chạm Gắp bánh. Mỗi lượt gắp một cuốn, chấm đầu bánh xuống 4 mm rồi ăn. Khóa đứng lên và thao tác ăn uống khác khi gắp.
- Edge roll.cjs kiểm tra 12 cuốn trong ba nhà, tua nhanh một phần chuyển động, thử bấm lặp, đo điểm chấm, chặn gắp khi hết và thử pha cà phê sau ăn. Đã xem dip-2.png ở 360 × 740 và dời nhãn để không che đũa. reach.cjs đạt 18 góc. Build, hướng dẫn, ZIP 68.618.660 byte đã cập nhật. package-tour.py --test đạt 38 mẫu, 76 liên kết.
- Đũa chỉ hiện trong trình xem, chưa có bàn tay. Chả và rau còn là trang trí. Tiếp theo kiểm kê các mẫu đũa, dựng bộ đũa và gác đũa tái sử dụng ở bàn ăn. Map tạm dừng.

## 27/12/2026 · Đũa tre và gác men ngọc
- Kho chưa có bộ đũa ăn riêng. Dựng chopsticks.py → vat-pham/dua-tre-gac-men-ngoc. Hai đũa 25 cm cán sơn đỏ viền vàng, gác men ngọc. Blender 5.3 mở lại đạt verify_blend.py, GLB gần 39.996 byte, xa 7.516 byte. Thay đũa tạm bằng mẫu thật trên bàn, dùng phím 0 để nhấc, gắp và đặt lại. Chỉnh vị trí ngồi khi màn hình hẹp.
- Edge roll.cjs đạt 12 cuốn ở ba nhà, kiểm tra hai đầu đũa khi chấm và vị trí trả về sau mỗi lượt, có tua nhanh một phần. Đã xem sticks-2.png và dip-2.png ở 360 × 740. reach.cjs đạt 18 góc, phin.cjs đạt ba nhà. Lần đầu offline.cjs chờ quá 8 giây, thêm ghi lỗi và thử lại cùng giới hạn đạt 38 mẫu và 76 liên kết. Build, hướng dẫn và ZIP 68.741.042 byte đã cập nhật.
- Chưa có tay nhân vật. Lần sau ưu tiên đo thời gian tải ngoại tuyến và kiểm tra khả năng trì hoãn đọc phụ kiện với các công trình không có bếp. Map tiếp tục tạm dừng.

## 27/12/2026 · Tải phụ kiện theo công trình
- Tách 10 GLB bếp thành kitchen-props.js nén gzip, chỉ tải và giải mã khi mở nhà có bếp, dùng lại trong phiên. Thêm ?place= theo khóa công trình, mặc định vẫn là nhà ống hai tầng. Hai tệp phụ kiện tổng 954.452 byte thay vì 1.712.847 byte (giảm 44,3%). Mở thẳng nhà không bếp chỉ cần 688.310 byte (giảm 59,8%).
- Edge offline load-props.cjs xác nhận không yêu cầu tệp bếp ở nhà tôn và nhà góc phố, chỉ tải một lần khi chuyển tiếp qua hai nhà ống, thử đường dẫn trực tiếp và khóa sai. Lượt mở mặc định đo từ điều hướng đến khi hiện Trước cửa trước và sau lần lượt 3.802 và 2.665 ms. Mỗi bản chỉ đo một lượt, chưa đủ kết luận về tốc độ trung bình hay FPS. roll.cjs đạt 3 nhà. Build, hướng dẫn và ZIP 68.701.387 byte đã cập nhật, package-tour.py --test đạt 38 mẫu, 76 liên kết.
- Chưa thu hồi mô hình bếp trong phiên sau khi dùng. Tiếp theo kiểm kê và bổ sung mẫu món ăn hoặc đồ dùng Việt Nam còn thiếu, giữ bản đồ tạm dừng.

## 27/12/2026 · Hộp khăn sơn mài hoa sen
- Kiểm kê chưa có hộp khăn giấy. Tạo tissue_box.py → vat-pham/hop-khan-son-mai-sen, thân xanh cổ vịt viền vàng và hoa sen hai mặt, khăn xếp nếp có phần Tissue riêng và điểm Pull. Blender 5.3 mở lại đạt verify_blend.py, GLB gần 61.908 byte, xa 12.708 byte. Đặt đối diện chậu cây trong ba nhà ống. Gói bếp nén tăng 23.728 byte.
- Edge tissue.cjs đo đáy sát mặt bàn trong cả ba nhà, không giao hộp bao phin, đũa, đĩa bánh. Đã xem ảnh cận cảnh tissue-1.png và tissue-2.png ở 360 × 740. reach.cjs đạt 18 góc. load-props.cjs xác nhận nhà tôn không tải gói bếp. Build, hướng dẫn và ZIP 68.850.232 byte, package-tour.py --test đạt 38 mẫu, 76 liên kết.
- Mẫu hiện để trưng bày. Tiếp theo thêm rút khăn và lau miệng khi ngồi bàn, tránh xung đột với ăn và uống. Giữ map tạm dừng.

## 27/12/2026 · Rút khăn và lau miệng
- Ba nhà ống dùng phím dấu trừ hoặc nút Rút khăn khi ngồi bàn. Tái sử dụng phần Tissue, kéo khăn tiếp theo lên, lau rồi đặt khăn đã dùng cạnh hộp theo điểm thấp nhất của nếp gấp. Căn theo góc nhìn và tỉ lệ màn hình. Khóa thao tác ăn uống và đứng dậy khi lau, R hủy và đặt lại.
- Edge wipe.cjs đạt cả ba nhà, thử phím và nút, bấm lặp, khóa hai chiều với gắp bánh, đổi nhà và R giữa chừng. Đã xem ảnh wipe-2.png và wipe-3.png ở 360 × 740 với góc nhìn 70 và 30 độ. roll.cjs đạt 12 cuốn. Build, hướng dẫn và ZIP 68.850.981 byte, package-tour.py --test đạt 38 mẫu, 76 liên kết.
- Chỉ hiện một khăn đã dùng, chưa mô phỏng tay hoặc giới hạn số tờ. Tiếp theo kiểm kê thùng rác gia đình để thêm thao tác thu dọn khăn sau bữa ăn. Map tạm dừng.

## 27/12/2026 · Thùng khăn để bàn và dọn khăn
- Kho có thùng rác đường phố, chưa có thùng nhỏ để bàn. Dựng tissue_bin.py → vat-pham/thung-khan-de-ban, nắp bản lề và điểm Opening. Blender 5.3 mở lại đạt verify_blend.py. GLB gần 51.652 byte, xa 15.288 byte. Dùng lại phím dấu trừ sau khi lau để nhấc khăn qua hộp, mở nắp và thả vào thùng rồi đóng nắp. R hủy và đặt lại.
- Edge bin.cjs đạt ba nhà, kiểm tra vị trí trên bàn, khoảng hở, thả đúng miệng thùng, khóa thao tác khác và hủy. Tua nhanh phần lau, thử dọn theo thời gian thực. Đã xem bin-2.png và bin-open-2.png ở 360 × 740. wipe.cjs và reach.cjs đều đạt. Hai lần kiểm tra ngoại tuyến vượt 8 giây. Thêm đo thời gian chờ, cảnh báo trên 8 giây và chờ tối đa 30 giây riêng bước Trước cửa. Lần cuối chờ lâu nhất 936 ms, đạt 38 mẫu, 76 liên kết. ZIP 68.982.568 byte.
- Chưa xác định nguyên nhân chậm không ổn định. Khăn được bỏ khỏi cảnh khi nắp đóng, chưa tích lũy rác hoặc dựng tay. Tiếp theo đo thời gian chuyển công trình và tài nguyên khi tải lại nhiều vòng. Map tạm dừng.

## 27/12/2026 · Tối ưu giải mã khi chuyển công trình
- tour.js dùng Uint8Array.fromBase64 cho công trình và phụ kiện, dự phòng bằng atob và vòng lặp ghi byte. Xóa tham chiếu window.data sau khi nhận, bỏ qua công trình cũ trước khi phân tích GLB nếu người xem đã đổi lựa chọn, không để lỗi tải cũ ghi đè trạng thái mới.
- Edge ngoại tuyến .tour-tools/switch-bench.cjs đo từ đổi lựa chọn đến hiện Trước cửa, 3 vòng chung cư → trung tâm thương mại → đại học → nhà ống hai tầng. Trung vị 12 lượt từ 333 xuống 158,5 ms, phần giải mã từ 166 xuống 1 ms. Khi tắt API mới, trung vị tổng 150,5 ms. Cả hai nhánh qua thử đổi nhanh 5 lần và vào đúng nhà cuối. Số bộ đệm và texture WebGL đang dùng theo bộ đếm tạo/trừ xóa ổn định giữa vòng 2 và 3. ZIP 68.982.595 byte, package-tour.py --test đạt 38 mẫu, 76 liên kết, chờ Trước cửa lâu nhất 934 ms.
- Số đo cục bộ, chưa tái hiện lần chờ trên 8 giây hay xác nhận nguyên nhân của lần đó. Chưa đo FPS hoặc tổng RAM. Tiếp theo kiểm kê mẫu đồ gia dụng cho phòng khách và ưu tiên bổ sung mẫu thiếu. Map tiếp tục tạm dừng.

## 27/12/2026 · Đồng hồ sơn mài mặt trời
- Đã có đồng hồ điện trong kho lắp ghép, chưa có đồng hồ kim phòng khách. Tạo wall_clock.py → noi-that/dong-ho-son-mai đường kính 38 cm, mặt ngà viền vàng, ba kim riêng. Blender 5.3 mở lại đạt verify_blend.py. Tối ưu GLB gần 77.656 byte và xa 12.148 byte. Ba nhà ống dùng tia tìm tường phía trên TV, tâm cao 2,18 m. Trình xem cập nhật kim mỗi giây khi ở tầng trệt theo giờ thiết bị quy đổi UTC+7.
- Edge clock.cjs đạt ba nhà. Lưng sát tường, cách TV 19,5 cm, sai số góc kim dưới 0,01 độ ở 00:00 và 03:30:15. Đã xem clock.png. tv.cjs đạt 6 trường hợp. ZIP 69.137.057 byte, package-tour.py --test đạt 38 mẫu, 76 liên kết, chờ lâu nhất 1.318 ms.
- GLB độc lập là mẫu tĩnh, bản xa bỏ kim giây. Giờ hiển thị phụ thuộc đồng hồ máy và không đổi theo nút ngày đêm. Tiếp theo kiểm tra khả năng nhìn giờ từ sofa và cân nhắc thao tác nhìn gần. Map tiếp tục tạm dừng.

## 27/12/2026 · Xem giờ từ sofa
- Đo mặt đồng hồ chỉ cao 42–46 px từ hai chỗ ngồi trong ba nhà ống ở 950 × 600. Thêm nút Xem giờ và phím = khi ngồi sofa tầng trệt. Máy quay xoay và thu góc nhìn trong 0,42 giây, giữ nguyên vị trí. Nhấn Esc, = hoặc Trở lại để về góc cũ, E để đứng dậy.
- Edge clock-view.cjs đạt 6 chỗ ngồi, kiểm tra căn giữa, khôi phục góc nhìn và thoát khi đứng lên. Mặt đồng hồ cao 224–227 px ở nhà hai và bốn tầng trên 950 × 600, 236 px ở nhà ba tầng trên 360 × 740. Đã xem clock-view-1.png và clock-view-2.png. tv.cjs đạt 6 trường hợp. ZIP 69.137.658 byte, package-tour.py --test đạt 38 mẫu, 76 liên kết.
- Chỉ áp dụng sofa tầng trệt có đồng hồ. Chưa thử trên điện thoại vật lý. Tiếp theo kiểm kê đồ phòng khách như loa và kệ sách, chọn mẫu còn thiếu. Map tiếp tục tạm dừng.

## 27/12/2026 · Loa thanh vỏ gỗ phòng khách
- Kho có loa phát thanh, chưa có loa thanh TV. Tạo soundbar.py → noi-that/loa-thanh-vo-go, bốn màng loa viền vàng, thân gỗ 1,06 m, đèn Indicator riêng. Blender 5.3 mở lại đạt verify_blend.py. GLB gần 73.404 byte, xa 15.500 byte. Đèn cam khi chờ, xanh khi bật TV bằng T hoặc nút bấm. Tải cùng phụ kiện ba nhà ống.
- Edge soundbar.cjs kiểm tra ba điểm áp tường mỗi nhà, mép trên cách TV 12,05 cm. Đạt ba chu kỳ tắt → bật → tắt và xác nhận không giữ loa khi đổi sang nhà tôn. Xem soundbar.png. Build, hướng dẫn, ZIP 69.282.136 byte. package-tour.py --test đạt 38 mẫu, 76 liên kết, chờ lâu nhất 1.572 ms.
- Mẫu chưa phát âm thanh. Tiếp theo ưu tiên cải thiện tương tác điều khiển TV từ sofa, kiểm tra bố cục màn hình hẹp. Map tạm dừng.

## 28/12/2026 · Đổi kênh TV từ sofa
- Giữ cảnh Vịnh Hạ Long, vẽ thêm Hội An và Mù Cang Chải. Phím T bật/tắt TV, [ và ] đổi kênh hai chiều hoặc chạm mũi tên cạnh tên kênh. Căn góc ngồi sofa tầng trệt theo màn hình TV, ẩn điều khiển khi xem gần đồng hồ. Lưu kênh theo từng nhà trong phiên, vẽ lại vào cùng một texture khi đổi kênh.
- Edge channels.cjs đạt ba nhà, kiểm tra quay vòng, nhớ kênh sau tắt/bật, khóa khi xem đồng hồ, không tải lại texture khi đứng yên. Đã xem lanterns-2.png 360 × 740 và terraces-1.png 950 × 600. tv.cjs đạt 6 trường hợp. Build, hướng dẫn và ZIP 69.283.643 byte, package-tour.py --test đạt 38 mẫu, 76 liên kết.
- Ba kênh là hình minh họa tĩnh, không có âm thanh và không lưu sau tải lại. Tiếp theo thử chuyển động nhấc điều khiển từ bàn khi bật TV, tránh che góc nhìn. Map tiếp tục tạm dừng.

## 28/12/2026 · Nhấc điều khiển TV từ bàn
- Dùng lại mẫu viền đồng trong ba nhà ống. Bật/tắt TV hoặc đổi kênh sẽ nhấc điều khiển, nghiêng nhẹ và nháy đèn. Bấm tiếp để giữ trong tầm nhìn, sau đó tự đặt lại. Khi xem đồng hồ, trả ngay về bàn.
- Edge remote.cjs đạt 6 vị trí ngồi, kiểm tra vị trí và góc xoay khi trả về bàn. Đã xem remote-1.png 950 × 600 và remote-2.png 360 × 740. channels.cjs đạt cả ba nhà. Đã build và cập nhật hướng dẫn, package-tour.py --test đạt 38 mẫu ngoại tuyến, 76 tệp liên kết và 3 biến thể bếp. ZIP 69.284.149 byte.
- Chuyển động chỉ có trong trình tham quan, chưa có bàn tay cầm. Tiếp theo thử bổ sung mẫu khay trà gốm Việt cho bàn khách sau khi đối chiếu kho và khoảng trống quanh điều khiển. Map tiếp tục tạm dừng.

## 28/12/2026 · Khay trà sen men lam
- Dựng mẫu riêng khay gỗ 38 × 20,4 cm, tay cầm màu đồng, ấm họa tiết sen và ba chén. Lưu Blender và GLB gần 3.500 tam giác, xa 872 tam giác, mỗi bản một mesh. Đặt trên bàn khách tầng trệt ba nhà ống, dùng chung gói phụ kiện nạp theo nhu cầu.
- Edge tray.cjs xác nhận mỗi nhà có một khay, cách hộp bao điều khiển 18,9 mm, gỡ khi đổi sang nhà khác. Đã xem ảnh cận cảnh .tour-tools/tray-2.png. remote.cjs đạt 6 chỗ ngồi, load-props.cjs đạt 4 tình huống. ZIP 69.505.239 byte, package-tour.py --test đạt 38 mẫu ngoại tuyến, 76 tệp liên kết, 3 biến thể bếp.
- Khay hiện là vật trang trí tĩnh, ba điểm Tea1–Tea3 đánh dấu mặt trà. Tiếp theo thử thêm góc nhìn gần khi ngồi sofa để ngắm khay, tránh xung đột với TV và đồng hồ. Map tiếp tục tạm dừng.

## 28/12/2026 · Ngắm khay trà từ sofa
- Ba nhà ống có nút Khay trà và phím / ở sofa tầng trệt. Camera tiến gần trong 0,58 giây, tự lùi theo tỷ lệ màn hình dọc. Tạm ẩn TV và nút đồng hồ khi xem. Nhấn Esc, / hoặc Trở lại để khôi phục góc nhìn, E để đứng dậy.
- Edge tray-view.cjs, clock-view.cjs và remote.cjs đều đạt 6 chỗ ngồi. Đã kiểm tra ảnh tray-view-1.png 950 × 600 và tray-view-2.png 360 × 740, vị trí và hướng camera sau khi thoát. Đã build, cập nhật hướng dẫn và ZIP 69.505.606 byte. package-tour.py --test đạt 38 mẫu ngoại tuyến, 76 tệp liên kết và 3 biến thể bếp.
- Hiện mới ngắm được bộ trà, chưa nhấc chén. Tiếp theo tách chén gần sofa thành phần riêng ở GLB gần để thử tương tác, giữ GLB xa một mesh. Map vẫn tạm dừng.

## 28/12/2026 · Nhấc chén sen từ khay
- Lưu bản cũ ở .tour-tools/before-lotus-lift. Thêm họa tiết sen trên ba chén, tách LotusCup bên phải và cho điểm Tea3 di chuyển cùng chén trong trình xem. Blender 5.3 xuất GLB gần 3.644 tam giác, 2 mesh. GLB xa 872 tam giác, 1 mesh, so sánh từng byte trùng bản cũ.
- Ở chế độ Khay trà, bấm dấu chấm hoặc Nhấc chén để nâng và đặt lại. Đã sửa lỗi cắt mép phải trên màn hình dọc. Edge lift.cjs và tray-view.cjs đạt cả 6 chỗ ngồi ở ba nhà ống, kiểm tra đổi chiều giữa chừng, Esc, đứng dậy và các đỉnh chén nằm trong khung khi nâng. Xem lift-1.png 950 × 600 và lift-2.png 320 × 740. Đã build, cập nhật hướng dẫn và ZIP 69.514.732 byte. package-tour.py --test đạt 38 mẫu ngoại tuyến, 76 tệp liên kết và 3 biến thể bếp.
- Chỉ chén bên phải nhấc được, chưa có bàn tay hoặc động tác uống. Tiếp theo thử tách mặt trà và hoàn thiện lòng chén để thay đổi mực trà sau từng ngụm. Map vẫn tạm dừng.

## 28/12/2026 · Uống trà trên sofa
- Sao lưu mẫu cũ tại .tour-tools/before-lotus-sip. Dựng lòng chén, đáy và mặt trà LotusTea. GLB gần 3.662 tam giác, 3 mesh. GLB xa giữ nguyên từng byte, 872 tam giác, 1 mesh. Sau khi nhấc chén bên phải, bấm dấu phẩy hoặc Uống để uống một trong ba ngụm. Mặt trà nằm ngang theo độ nghiêng chén. Chỉnh hàng nút tránh che chén.
- Edge sip-lotus.cjs đạt 6 chỗ ở 3 nhà ống, thử hủy sớm, bấm lặp, độ ngang mặt trà, mực trà từng ngụm và khóa khi cạn. lift.cjs đạt 6 chỗ. Kiểm tra ảnh drinking-1.png 950 × 600, drinking-2.png và sip-2-3.png 320 × 740. Đã build và cập nhật hướng dẫn. package-tour.py --test đạt 38 mẫu, 76 tệp liên kết, 3 biến thể bếp. ZIP 69.516.527 byte.
- Chưa có bàn tay và chưa rót lại được từ ấm. Tải lại nhà để có trà mới. Tiếp theo tách ấm và đánh dấu đầu vòi để rót vào chén đã đặt trên khay. Map vẫn tạm dừng.

## 28/12/2026 · Rót trà từ ấm sen
- Sao lưu tại .tour-tools/before-lotus-pour. Tách LotusPot và đánh dấu LotusSpout trong Blender. GLB gần 4 mesh, vẫn 3.662 tam giác. GLB xa giữ nguyên từng byte, 872 tam giác. Khi chén đã uống được đặt trên khay, nhấn 4 hoặc Rót trà. Ấm tự nâng, nghiêng, rót theo lượng thiếu rồi về chỗ. Camera lùi nhẹ để thanh công cụ không che quai ấm.
- Edge pour-lotus.cjs đạt 6 chỗ ngồi ở 3 nhà. Đã thử chén thiếu một ngụm và chén cạn, kiểm tra hai đầu dòng trà, khóa nhấc chén khi rót, bấm lặp, vị trí ấm sau rót và mở lại nút uống. Đã xem lotus-pour-1.png 950 × 600 và lotus-pour-2.png 320 × 740. Đã build, cập nhật hướng dẫn và ZIP 69.510.842 byte. package-tour.py --test đạt 38 mẫu, 76 tệp liên kết và 3 biến thể bếp.
- Chỉ rót cho chén bên phải, chưa giới hạn lượng trà trong ấm. Tiếp theo ưu tiên đo chi phí dựng phòng khách và giảm số lần vẽ phụ kiện ngoài tầm nhìn. Map vẫn tạm dừng.

## 28/12/2026 · Giảm lượt vẽ phụ kiện bị sàn che
- Ba nhà ống lưu trước hộp bao 11 nhóm phụ kiện tầng trệt. Chiếu hộp lên mặt sàn tầng hai theo vị trí mắt, giữ nhóm nếu có thể nhìn qua ô thang hoặc mép sàn. Bỏ qua khi bật đèn pin, khôi phục khi xuống dưới hoặc đổi nhà. Không tính lại khi chỉ xoay camera.
- Edge floor-bench.cjs so sánh trực tiếp bộ đệm màu WebGL 640 × 420, 36 cặp ảnh trùng từng pixel. Riêng 18 góc trên lầu giảm 970 xuống 701 lượt vẽ (27,7%), 881.840 xuống 690.422 tam giác (21,7%). Số liệu trong .tour-tools/floor-bench.json. stairs.cjs đạt 38 mẫu, beam-shadow.cjs đạt 3 nhà. Đã build và đóng ZIP 69.511.288 byte, package-tour.py --test đạt 38 mẫu, 76 tệp liên kết và 3 biến thể bếp.
- Chưa đo FPS trên thiết bị thật, chỉ áp dụng cho ba nhà có phụ kiện và một ô thang. Tiếp theo đối chiếu kho để bổ sung mẫu quạt nan tre đan thủ công cho phòng khách, có bản gần và xa. Map vẫn tạm dừng.

## 28/12/2026 · Quạt nan tre đan viền son
- Sau khi đối chiếu kho, dựng mẫu mới vat-pham/quat-nan-tre bằng Blender 5.3. Mặt tròn 25,2 cm, dài cả cán 41,5 cm, nan đan chéo màu tre, đỏ và xanh, có điểm cầm FanGrip. Bản gần 3.504 tam giác, xa 384 tam giác (giảm 89%), mỗi bản 1 mesh. Đặt ở mép trước bàn khách ba nhà ống, thêm vào nhóm phụ kiện bị sàn che.
- Edge woven.cjs kiểm tra ba nhà có đúng một quạt, các đỉnh cách mép bàn tối thiểu 47 mm, không chồng khay hoặc điều khiển và gỡ khi đổi nhà. Đã xem ảnh woven-2.png. floor-bench.cjs đạt 36 cặp ảnh trùng từng pixel với 12 nhóm phụ kiện. Đã build, ZIP 69.750.303 byte, package-tour.py --test đạt 38 mẫu ngoại tuyến, 76 tệp liên kết và 3 biến thể bếp.
- Quạt đang là vật trang trí. Tiếp theo dùng FanGrip để nhấc quạt và thử chuyển động quạt tay từ sofa, tránh che TV. Map vẫn tạm dừng.

## 28/12/2026 · Quạt tay từ sofa
- Nhấn G hoặc chọn Quạt tay để nhấc quạt và xoay quanh điểm FanGrip. Nhấn lại để cất. Quạt tạm hạ khi dùng điều khiển TV, tự cất khi xem khay trà, đồng hồ hoặc đứng dậy. Dùng lại GLB, không thêm mesh. Sửa hàng nút sofa tràn màn hình dọc do giới hạn chiều rộng 45vw.
- Edge hand-fan.cjs thử 6 chỗ ở 3 nhà, quét 20 tư thế mỗi chỗ, kiểm tra điểm cầm cố định, đỉnh quạt trong khung và không chạm vùng TV ở góc mặc định. Kiểm tra nút và phím, hạ quạt khi bật TV, tự tiếp tục, cất khi xem khay hoặc đứng dậy. Ảnh hand-fan-1.png 950 × 600 và hand-fan-2.png 360 × 740. channels.cjs và drawers.cjs đạt. Build và ZIP 69.750.980 byte, package-tour.py --test đạt 38 mẫu, 76 tệp liên kết và 3 biến thể bếp.
- Chưa có bàn tay nhân vật, chỉ quạt ở sofa tầng trệt. Tiếp theo thử thêm tùy chọn tốc độ và giảm chuyển động trên màn hình nhỏ. Map vẫn tạm dừng.

## 28/12/2026 · Tùy chỉnh nhịp quạt nan
- Thêm bộ chọn Quạt tay khi ngồi sofa ở ba nhà ống. Chậm, Vừa, Nhanh và Giữ yên có thể đổi lúc đang quạt. Tự động theo thiết lập giảm chuyển động của thiết bị, mặc định Vừa. Giữ yên bỏ cả chuyển động nhấc và hạ. Lưu lựa chọn cục bộ nếu trình duyệt cho phép.
- Edge fan-speed.cjs thử 5 chế độ, đổi thiết lập giảm chuyển động khi đang chạy, ẩn khi đứng dậy và nhớ sau tải lại ở ba nhà. Kiểm tra fan-speed-1.png 950 × 600 và fan-speed-2.png 320 × 740. hand-fan.cjs đạt 6 chỗ ngồi, 20 tư thế mỗi chỗ. Đã build, cập nhật hướng dẫn, ZIP 69.751.415 byte. package-tour.py --test đạt 38 mẫu, 76 tệp liên kết, 3 biến thể bếp.
- Giảm chuyển động hiện chỉ áp dụng cho quạt nan. Màn hình dọc được mô phỏng trên Edge. Tiếp theo kiểm tra kho để dựng mẫu đèn dầu hột vịt Việt Nam có bản gần và xa. Map vẫn tạm dừng.

## 28/12/2026 · Đèn dầu hột vịt men ngọc
- Dựng mẫu mới den/den-dau-hot-vit cao 23,2 cm, thân men hoa sen, bộ chỉnh bấc, chụp kính và lửa tách riêng. kit.py hỗ trợ giữ vật liệu riêng khi gộp bản xa. Blender và GLB gần 3.900 tam giác, xa 612 tam giác. Đặt đèn cạnh chậu cây trên bàn khách ba nhà ống. Phím N đổi buổi, ban đêm hiện lửa và quầng sáng, không thêm nguồn sáng động.
- Edge oil.cjs nạp cả hai GLB, kiểm tra kính, lửa, kích thước và vị trí, ngày đêm, gỡ khi đổi nhà. Ảnh oil-night-2.png và oil-far.png. Đã build, cập nhật hướng dẫn, ZIP 69.979.035 byte. package-tour.py --test đạt 38 mẫu, 76 tệp liên kết và 3 biến thể bếp.
- floor-bench.cjs mặc định còn sai 3–6 pixel ở một số góc khi cả 13 nhóm đều hiện. Chạy --no-msaa cho 36 cặp ảnh trùng hoàn toàn. Giữ khử răng cưa trong trình xem thật. Tiếp theo kiểm tra độ ổn định khi vẽ kính và thêm thao tác bật/tắt đèn riêng. Map vẫn tạm dừng.

## 28/12/2026 · Xem gần và điều khiển đèn dầu
- Khi ngồi sofa tầng trệt ở ba nhà ống, chọn Đèn dầu hoặc nhấn B. Chọn Bật đèn, Tắt đèn hoặc Tự động theo ngày đêm. Mỗi nhà nhớ chế độ riêng trong phiên. B hoặc Esc trở lại, E đứng dậy. Ngoài sofa phím B vẫn dành cho đèn ngủ.
- Edge oil-view.cjs đạt 6 chỗ ngồi, đổi chế độ và ngày đêm, nhớ khi trở lại nhà cũ, khôi phục camera và ẩn nút khi đứng dậy. Đã xem oil-view-1.png 950 × 600 và oil-view-2.png 320 × 740. Sửa phép đo khay trà để chỉ chiếu các đỉnh đang hiển thị, loại dòng trà ẩn. tray-view.cjs và clock-view.cjs đạt cả 6 chỗ. Build và ZIP 69.979.445 byte, package-tour.py --test đạt 38 mẫu, 76 tệp liên kết, 3 biến thể bếp.
- Đèn chỉ hiện lửa và quầng sáng, chưa chiếu lên mặt bàn. Tải lại trang sẽ về Tự động. Chưa xử lý sai lệch pixel kính khi khử răng cưa. Tiếp theo thử vùng sáng dịu trên mặt bàn và đo chi phí vẽ. Map vẫn tạm dừng.

## 28/12/2026 · Ánh đèn dầu trên bàn khách
- Thêm vùng sáng màu hổ phách mờ dần trong bán kính 30 cm. Chừa bóng ở chân đèn, cách cạnh bàn ít nhất 2 cm để không tràn mép vát. Dùng chung một ảnh 128 × 128 cho ba nhà, đồng bộ theo Bật, Tắt và Tự động.
- Edge oil-pool.cjs so sánh từng khung có và không có vùng sáng. Cả ba nhà đều thêm 1 lượt vẽ và 2 tam giác khi sáng, 0 khi tắt. Kiểm tra tái sử dụng ảnh và gỡ khi đổi nhà. oil-view.cjs đạt 6 chỗ ngồi, xem ảnh oil-view-1.png và oil-view-2.png. floor-bench.cjs --no-msaa đạt 36 cặp ảnh. Đã build và đóng ZIP 69.979.788 byte, package-tour.py --test đạt 38 mẫu, 76 tệp liên kết và 3 biến thể bếp.
- Ánh sáng mô phỏng trên mặt bàn, chưa tạo bóng động hoặc chiếu lên vật bên cạnh. Sai lệch pixel kính khi khử răng cưa vẫn còn. Tiếp theo đối chiếu kho trước khi dựng mẫu bình thủy bọc mây cho góc bếp. Map vẫn tạm dừng.

## 28/12/2026 · Bình thủy bọc mây nắp hoa
- Dựng Blender và hai GLB vat-pham/binh-thuy-boc-may. Bình cao 31,9 cm, nan đan hình thoi, quai xanh, nắp đỏ tách riêng, điểm FlaskGrip và FlaskMouth. Đặt góc trước bàn ăn gần bếp ba nhà ống để tránh lá cây che nắp. Tối ưu bản gần từ 6.328 xuống 5.440 tam giác (2 mesh), xa 712 tam giác (1 mesh).
- Edge flask.cjs tải hai bản, kiểm tra kích thước, khoảng cách mép bàn tối thiểu 44,5 mm, gỡ khi đổi nhà. Xem flask-2.png và flask-far.png. carry.cjs đạt thao tác bưng chén ba nhà. floor-bench.cjs --no-msaa đạt 36 cặp ảnh, 14 nhóm phụ kiện. Build, ZIP 70.275.064 byte, package-tour.py --test đạt 38 mẫu, 76 tệp liên kết và 3 biến thể bếp.
- Bình hiện là vật trang trí. Tiếp theo hoàn thiện mặt trong nắp và thử mở nắp từ bàn ăn, kiểm tra khoảng trống khi cầm bình. Map tiếp tục tạm dừng.

## 28/12/2026 · Mở nắp bình thủy từ bàn ăn
- Sao lưu mẫu tại .tour-tools/before-flask-cap. Dựng lòng nắp màu kem, thay đĩa vàng chắn lòng bằng viền. Blender và GLB gần 5.760 tam giác, GLB xa 712 tam giác trùng từng byte với bản cũ. Ngồi bàn ăn, B xem gần bình, dấu chấm mở hoặc đóng nắp. Nắp xoay, nhấc qua nút bần rồi lật ngửa trên bàn. B, Esc hoặc đứng dậy tự đóng lại.
- Edge flask-cap.cjs đạt ba nhà, kiểm tra mặt tiếp xúc với bàn, đổi chiều giữa chừng, khóa phím ăn uống khi xem bình và khôi phục khi thoát. Xem flask-open-1.png 1080 × 720 và flask-open-2.png 320 × 740. roll.cjs đạt ba nhà, oil-view.cjs đạt sáu vị trí sofa. Đã build, cập nhật hướng dẫn và ZIP 70.283.351 byte. package-tour.py --test đạt 38 mẫu, 76 tệp liên kết, 3 biến thể bếp.
- Chỉ mở nắp ngoài, chưa rút nút bần hoặc rót nước. Tiếp theo tách nút bần, hoàn thiện lòng cổ bình và kiểm tra quỹ đạo rút nút trước khi cho rót nước vào nắp. Map tiếp tục tạm dừng.

## 28/12/2026 · Rút và đậy nút bần bình thủy
- Sao lưu mẫu ở .tour-tools/before-flask-cork. Tách FlaskCork và dựng lòng cổ bình. Bỏ mặt khuất giảm 282 tam giác, GLB gần còn 6.362 tam giác, GLB xa 712 tam giác trùng từng byte bản trước. Ở bàn ăn, B xem bình, dấu chấm mở nắp, dấu phẩy rút hoặc đậy nút. Khi đóng nắp hoặc thoát, nút tự về trước nắp ngoài.
- Edge flask-cork.cjs kiểm tra 122 vị trí mỗi nhà, khóa rút khi nắp chưa mở, khoảng hở cổ bình và nắp, mặt bàn, đảo chiều, đóng nắp, đứng dậy và Esc. flask-cap.cjs đạt cả ba nhà. Đã xem cork-1.png 1080 × 720 và cork-2.png 320 × 740. Đã build, cập nhật hướng dẫn, ZIP 70.302.879 byte. package-tour.py --test đạt 38 mẫu, 76 tệp liên kết và 3 biến thể bếp.
- Chưa có thao tác rót nước từ bình. Tiếp theo thử nâng bình theo điểm FlaskGrip, canh FlaskMouth vào giữa nắp và kiểm tra khoảng hở với nút bần, chậu cây. Map vẫn tạm dừng.

## 28/12/2026 · Rót nước bình thủy và uống bằng nắp
- Sau khi mở nắp và rút nút bần, chọn Rót nước hoặc nhấn 4. Bình nâng theo FlaskGrip, nghiêng đưa dòng nước từ mép FlaskMouth vào nắp, tự đặt lại. Nhấn 4 để uống. Khóa nút đậy khi đang rót hoặc nắp còn nước. Thoát góc xem sẽ đặt lại bình, làm trống nắp và đậy bình.
- Edge flask-pour.cjs đạt 3 nhà. Quét 365 bước mỗi nhà, phát hiện và sửa đáy bình xuyên bàn 13 mm. Kiểm tra khoảng hở với nút và nắp, hai đầu dòng nước, mực nước, bấm lặp, uống, rót lại, thoát giữa chừng. Đã xem flask-jet-1.png và flask-jet-2.png, sửa tràn nút ở 320 px. flask.cjs đạt bản gần và xa. Đã build, cập nhật hướng dẫn và ZIP 70.304.019 byte. package-tour.py --test đạt 38 mẫu, 76 tệp liên kết và 3 biến thể bếp.
- Nước mô phỏng, chưa giới hạn số lần rót hoặc hiển thị bàn tay. Tiếp theo đối chiếu kho trước khi dựng mẫu giỏ đi chợ đan lát Việt Nam với GLB gần và xa. Map tiếp tục tạm dừng.

## 28/12/2026 · Rau củ chợ sáng cho giỏ đi chợ
- Giữ nguyên vat-pham/gio-di-cho hai quai. Dựng bộ rau cải, hành buộc dây, cà chua và dưa leo trên lá chuối, tách riêng tại mon-an/rau-cu-cho-sang. Có nguồn Blender và hai GLB, mỗi bản một mesh. Bản gần 3.268 tam giác (103.324 byte), bản xa 448 tam giác (17.764 byte).
- Đặt giỏ trên ghế đối diện người ăn tại ba nhà ống. Blender basket-check.py kiểm tra cả hai mức chi tiết sau khi chỉnh bó hành và lá lót, không còn giao với quai. Edge basket.cjs xác nhận đáy giỏ chạm mặt ghế cao 45,7 cm, cách bàn 1,09 cm, không sót giỏ khi chuyển sang nhà thứ tư. Đã xem ảnh gần và xa. carry.cjs và roll.cjs đạt cả ba nhà. floor-bench.cjs --no-msaa đạt 36 góc, không lệch điểm ảnh khi ẩn 15 nhóm. Đã build và kiểm thử ZIP 70.680.216 byte với 38 mẫu, 76 tệp liên kết và 3 biến thể bếp.
- Giỏ hiện đặt cố định. Tiếp theo thêm thao tác nhấc giỏ bằng quai và đặt lại ghế, kiểm tra đường di chuyển tránh mép bàn. Map vẫn tạm dừng.

## 28/12/2026 · Nhấc giỏ rau bên bàn ăn
- Trong ba nhà ống, đứng bên trái hoặc phải ghế, nhìn xuống quai và nhấn B hoặc chạm Nhấc giỏ. Dùng điểm Cam của giỏ gốc để kiểm tra tầm với. Giỏ lên 54 cm và dịch 14 cm về bên người chơi. B, nút Đặt lại ghế, Esc hoặc di chuyển sẽ hạ giỏ. R trả giỏ về chỗ ngay.
- Edge basket-lift.cjs đạt cả hai bên ở 3 nhà. Quét 201 bước mỗi bên, kiểm tra giao cắt tam giác với công trình phía trên mặt ghế, bỏ qua 1 mm tiếp xúc đáy. Không phát hiện xuyên bàn hoặc tựa ghế. Đã thử nút, Esc, đi tiếp và R khi đang nâng. basket.cjs đạt 3 nhà. floor-bench.cjs --no-msaa đạt 36 góc, 0 điểm ảnh lệch. Đã build, cập nhật hướng dẫn và ZIP 70.680.655 byte, package-tour.py --test đạt 38 mẫu, 76 liên kết và 3 biến thể bếp.
- Chỉ nhấc xem tại ghế, chưa xách đi hoặc hiển thị bàn tay. Bước sau kiểm tra kho dụng cụ bếp để bổ sung thớt và dao sơ chế rau với hai mức chi tiết. Map tiếp tục tạm dừng.

## 28/12/2026 · Thớt gỗ tròn, dao và chanh thái lát
- Đã rà kho và thêm mẫu riêng vat-pham/thot-go-dao-chanh bằng lime_board.py, giữ nguyên các mẫu cũ. Thớt đường kính 23 cm, dày 24 mm, dao cán gỗ ba đinh tán, hai lát và nửa quả chanh. Có Blender và hai GLB một mesh. Bản gần 3.244 tam giác, 145.024 byte. Bản xa giảm từ 1.100 xuống 452 tam giác, 21.964 byte.
- Đặt trên bàn ăn ba nhà ống. Edge board.cjs kiểm tra 16 điểm tựa mỗi nhà, cách mép bàn 2 cm, không giao với hình học công trình, đĩa và các đồ dùng đã kiểm tra. Đổi nhà không sót mẫu. Đã xem ảnh gần và xa, chỉnh mũi dao hạ 7,8 mm. floor-bench.cjs --no-msaa đạt 36 góc, không lệch điểm ảnh khi lọc 16 nhóm. Đã build và kiểm thử ZIP 70.886.913 byte với 38 công trình, 76 liên kết và 3 biến thể bếp.
- Bộ thớt đang là vật trang trí tĩnh. Tiếp theo tách lát chanh để gắp vào chén nước chấm khi ngồi ăn, kiểm tra đường đi tránh phin và bình thủy. Map tiếp tục tạm dừng.

## 28/12/2026 · Vắt chanh vào chén nước chấm bánh cuốn
- Giữ nguyên Blender và GLB gốc trong viet-nam-26. Xuất biến thể tham-quan-bep/vat-pham/thot-go-dao-chanh có LimeSlice riêng ở bản gần, bản xa vẫn gộp. Khi ngồi bàn ăn, nhấn / hoặc chọn Vắt chanh. Đũa nhấc lát chanh, ép hai giọt xuống tâm chén Sauce rồi trả về thớt sau 4 giây. Dùng chung phím với khay trà theo vị trí ngồi.
- Edge lime.cjs đạt cả 3 nhà, quét 400 bước mỗi nhà, kiểm tra lát chanh và thân đũa với phin và bình thủy, vị trí giọt, bấm lặp, khóa thao tác, gắp bánh sau khi vắt và R giữa chừng. Đã xem ảnh màn hình 360 px. Sửa vị trí giọt ẩn làm sai hộp bao thớt, board.cjs đạt 3 nhà. floor-bench.cjs --no-msaa đạt 36 góc, 0 điểm ảnh lệch. ZIP 70.888.796 byte và hướng dẫn đã cập nhật. package-tour.py --test đạt 38 mẫu, 76 liên kết và 3 biến thể bếp.
- Mỗi lần tải nhà vắt được một lần, giọt mô phỏng, chưa có gợn nước. Tiếp theo thêm hiệu ứng gợn nhỏ khi chanh rơi hoặc bánh chạm nước chấm, dùng lại hình học giữa các lần chấm. Map vẫn tạm dừng.

## 28/12/2026 · Gợn nước chấm khi vắt chanh và chấm bánh
- Hai vòng gợn dùng chung một lưới 80 tam giác tại điểm Sauce, bán kính tối đa 28 mm trong lòng chén 29 mm. Gợn lan và mờ dần khi hai giọt chanh chạm nước, đầu bánh nhúng xuống và nhấc lên. Ẩn khi hết hiệu ứng, không bắt tia tương tác. Sửa lỗi tái sử dụng đĩa khi đổi nhà làm vòng gợn đổ bóng. Giữ nguyên GLB và Blender gốc.
- Edge ripple.cjs đạt ba nhà với bước thời gian mô phỏng 20, 60 và 120 khung hình/giây. Đủ 90 lần xuất hiện dự kiến, kiểm tra lúc đầu bánh qua mặt nước, bán kính, dùng lại lưới và R giữa chừng. Đã xem ảnh cận cảnh 360 px. lime.cjs đạt 3 nhà, floor-bench.cjs --no-msaa đạt 36 góc không lệch điểm ảnh. Đã build, package-tour.py --test đạt 38 công trình, 76 liên kết và 3 biến thể bếp, ZIP 70.889.305 byte.
- Hiệu ứng mô phỏng bằng vòng sáng, chưa làm tỏi ớt nổi chuyển động. Ảnh cận cảnh dùng camera kiểm thử. Tiếp theo rà kho và bổ sung hũ tỏi ớt ngâm với nắp rời, Blender và GLB gần xa nếu chưa có. Map tiếp tục tạm dừng.

## 28/12/2026 · Hũ tỏi ớt ngâm nắp men xanh
- Rà kho trước khi dựng vat-pham/hu-toi-ot-ngam bằng pickle_jar.py. Hũ cao 13 cm, đường kính 8,4 cm, thân kính trong, tỏi thái lát ở đáy, tép tỏi và ớt cong. Blender và GLB gần có nắp PickleLid rời, điểm PickleGrip và PickleMouth. Bản gần 5.644 tam giác, 3 mesh, 189.584 byte. Bản xa gộp nắp, giảm từ 1.096 xuống 924 tam giác, 2 mesh, 38.328 byte.
- Đặt hũ cạnh đũa trong ba nhà ống. Edge pickle.cjs đạt 16 điểm tựa mỗi nhà, cách mép bàn 7,3 cm, kiểm tra kính, nắp, giao cắt với bàn và đồ lân cận, không sót hũ khi đổi nhà. Đã xem ảnh gần và xa. lime.cjs quét đường đũa và lát chanh tránh hũ ở 3 nhà. floor-bench.cjs --no-msaa đạt 36 góc, 0 điểm ảnh lệch khi lọc 17 nhóm. Đã build, ZIP 71.208.268 byte, package-tour.py --test đạt 38 công trình, 76 liên kết và 3 biến thể bếp.
- Nắp chưa mở được trong trình tham quan. Bước tiếp theo thêm thao tác nhấc nắp bằng núm, đặt cạnh hũ và đậy lại, tránh hộp khăn và đũa. Map vẫn tạm dừng.

## 28/12/2026 · Mở hũ tỏi ớt tại bàn ăn
- Ngồi ăn tại ba nhà ống, nhấn G để xem gần, dấu chấm hoặc nút cảm ứng để mở và đậy hũ. Nắp nhấc 55 mm, dịch 112 mm rồi hạ sát bàn. G, Esc hoặc đứng dậy tự đậy lại. Giữ nguyên Blender và GLB.
- Edge pickle-open.cjs đạt ba nhà, quét 241 vị trí mỗi nhà, kiểm tra núm, khoảng hở với đũa, hộp khăn, phin và 16 điểm tựa trên bàn. Đã thử bấm lặp, khóa gắp bánh và vắt chanh, G, Esc, R giữa chừng, đứng dậy khi mở. Sửa lỗi bỏ lỡ phím chuyển góc ngay sau khi thoát, kiểm thử lại chuỗi hũ → bình thủy → hũ. Đã xem ảnh 1080 và 360 px. flask.cjs đạt ba nhà. floor-bench.cjs --no-msaa đạt 36 góc không lệch điểm ảnh. Đã build và cập nhật hướng dẫn, ZIP 71.208.801 byte đạt 38 công trình, 76 liên kết, 3 biến thể bếp.
- Chưa lấy gia vị ra khỏi hũ. Tiếp theo kiểm tra kho muỗng nhỏ và khoảng trống cho thao tác múc tỏi ớt vào chén. Map tiếp tục tạm dừng.

## 28/12/2026 · Múc tỏi ớt vào chén bánh cuốn
- Sau G và dấu chấm, nhấn 4 hoặc chọn Múc tỏi ớt. Dùng lại hình học muỗng cà phê, chỉnh cán và lòng riêng. Camera theo muỗng từ hũ đến chén rồi trở lại. Gia vị chạm nước tạo gợn. Khóa nắp khi đang múc. Thoát trước khi thả gia vị trả phần đó về hũ. Giữ nguyên Blender và GLB.
- Edge season.cjs quét 442 bước mỗi nhà, lấy mẫu dọc cán cách 1 mm, khoảng hở nhỏ nhất đo được với miệng hũ khoảng 6,2 mm. Đạt 3 nhà, thử phím, nút ở 360 px, bấm lặp, chặn đóng nắp, vị trí gia vị và Esc giữa chừng. pickle.cjs đạt 3 nhà. floor-bench.cjs --no-msaa đạt 36 góc không lệch điểm ảnh. Đã build, cập nhật hướng dẫn và ZIP 71.209.683 byte, package-tour.py --test đạt 38 công trình, 76 liên kết và 3 biến thể bếp.
- Mỗi lần tải nhà chỉ thêm một phần. Muỗng hiện trong lúc múc, chưa mô phỏng bàn tay. Tiếp theo rà kho và dựng gác muỗng gốm nhỏ để đặt muỗng sau khi dùng nếu bàn còn đủ chỗ. Map tiếp tục tạm dừng.

## 28/12/2026 · Gác muỗng men ngọc cánh sen
- Rà kho và dựng vat-pham/gac-muong-sen-ngoc 48 × 60 × 9 mm, vành viền vàng hạ thấp dưới cán, điểm SpoonSeat. Có nguồn Blender, GLB gần 812 tam giác (26.628 byte) và xa 164 tam giác (7.640 byte), mỗi bản một mesh. Giữ nguyên mẫu gốc và dùng lại muỗng trong trình tham quan.
- Muỗng nằm giữa hũ và đũa, nhấc khỏi gác khi nhấn 4 trong góc hũ mở rồi hạ lại sau khi múc. Edge rest.cjs kiểm tra 16 điểm tựa, khe tiếp xúc muỗng với gác trong 0,25 mm, cán cách mép bàn 49 mm, không còn gác khi đổi sang nhà thứ tư. Đã xem ảnh gần và xa. season.cjs đạt 565 bước mỗi nhà, khoảng hở nhỏ nhất lấy mẫu tại cổ hũ 6,2 mm. Đã thử Esc và nút cảm ứng. floor-bench.cjs --no-msaa đạt 36 góc không lệch điểm ảnh, 18 nhóm. Đã build và cập nhật hướng dẫn, ZIP 71.333.344 byte đạt 38 công trình, 76 liên kết, 3 biến thể bếp.
- Khi thoát giữa chừng muỗng về gác ngay. Tệp Blender chỉ chứa gác, muỗng do trình xem gắn vào. Tiếp theo kiểm tra các vật dụng nhỏ trên bàn khi nhìn từ xa để giảm số lệnh vẽ trong nhà. Map vẫn tạm dừng.

## 28/12/2026 · Giảm lệnh vẽ sau vách phòng khách
- Dùng vách kín tầng trệt trong tour.py của 3 nhà ống. Chỉ ẩn nhóm có toàn bộ hộp bao chiếu vào trong vách, chừa 15 mm mỗi mép. Giữ đồ khi nhìn qua mép, ở gần vách và khi bật đèn pin. Dùng lại bộ nhớ đệm theo vị trí mắt, không sửa GLB hay Blender.
- Edge floor-bench.cjs mở rộng lên 117 góc ở 640 × 420, thử cả bật/tắt đèn pin tại chỗ. 73/81 góc mới giảm lệnh vẽ. Tại điểm phòng khách (0,84 m, -1,55 m), lệnh vẽ lần lượt giảm 68→33, 69→34 và 70→35, bớt 33.142 tam giác mỗi nhà. Không suy ra FPS từ số lệnh. Đã build và thử ZIP 71.333.561 byte đạt 38 công trình, 76 liên kết và 3 biến thể bếp.
- Tắt MSAA trong bài thử cho kết quả khớp 117/117 góc. Giữ MSAA trong trình xem. Kiểm tra khớp tuyệt đối với MSAA chưa đạt, lần cuối lệch tối đa 10 pixel ở 8 góc. Hai lần vẽ đối chứng cùng cảnh chưa lọc cũng lệch tối đa 20 pixel ở 7 góc. Bước sau khoanh vùng các pixel thay đổi để xác định nguyên nhân. Map vẫn tạm dừng.

## 28/12/2026 · Xác định sai khác MSAA trên hai lớp kính
- Mở rộng .tour-tools/floor-bench.cjs với --trace-glass. Ghi tọa độ, RGB của ba lần vẽ và các vật thể trên tia nhìn, so sánh thêm khi lần lượt ẩn từng lớp kính và cả hai trong phép thử. Giữ nguyên kiểm tra tuyệt đối trên toàn ảnh. --double-size thử 1280 × 840 không MSAA. Không đổi bản xem, GLB, Blender hoặc ZIP.
- Edge 117 góc ở ba nhà. Bật MSAA có 6 góc lệch tối đa 20 pixel, kiểm tra tuyệt đối vẫn báo lỗi. Hai lần vẽ cùng cảnh chưa lọc cũng lệch ở 5 góc. Tia qua 83 vị trí thay đổi trong cả hai phép so sánh gặp PickleGlass 66 lần và Chimney 17 lần. Ẩn riêng chụp đèn còn 9 pixel lệch sau lọc, ẩn riêng kính hũ còn 13, ẩn cả hai khớp toàn bộ. Báo cáo .tour-tools/floor-glass.json. Giữ kính và tắt MSAA đạt 117/117 ở cả 640 × 420 và 1280 × 840.
- Đã khoanh vùng hiện tượng, chưa xác định nguyên nhân ở mức trình điều khiển hay khử sai lệch trong bản xem. Tiếp theo thử cùng bộ đo trên cấu hình kết xuất khác trước khi thay đổi vật liệu. Map vẫn tạm dừng.

## 28/12/2026 · Đối chiếu kết xuất phần cứng và phần mềm
- Bổ sung --angle=d3d11 và --angle=swiftshader vào .tour-tools/floor-bench.cjs, xác minh bộ kết xuất thực, số mẫu MSAA và kích thước khung hình ở cả ba nhà, tách báo cáo từng cấu hình. Giữ phép kiểm tra khớp tuyệt đối. Tổng hợp trong .tour-tools/render-comparison.json.
- Edge 159, 640 × 420, 117 góc mỗi cấu hình. GTX 1650 Ti D3D11 bật MSAA 4 mẫu lệch 8 góc, tối đa 20 pixel, đối chứng lặp lệch 7 góc. SwiftShader 4 mẫu lệch 6 góc, tối đa 2 pixel, đối chứng lặp không lệch. Tắt MSAA, D3D11 đạt 117/117, SwiftShader đạt 116/117, lệch 1 pixel ở front1 nhà 2 tầng.
- Ba cấu hình chưa đạt khớp tuyệt đối. Không kết luận tất cả do kính, chưa đổi vật liệu hoặc bản xem. Tiếp theo truy vết riêng pixel front1 của SwiftShader trước khi chỉnh phần ẩn vật dụng, sau đó quay lại dựng mẫu. Map vẫn tạm dừng.

## 28/12/2026 · Truy vết điểm ảnh xuyên sàn nhà ống hai tầng
- Thêm --probe-front vào .tour-tools/floor-bench.cjs. Bài thử bật lại từng nhóm đã ẩn, ghi giao điểm tia nhìn, đánh dấu vật thể gây khác biệt bằng màu tím trong lúc đo rồi khôi phục. Đối chiếu thêm toàn ảnh với cảnh chỉ bỏ điều khiển TV. Giữ nguyên kiểm tra tuyệt đối của bộ 117 góc.
- Edge 640 × 420 không MSAA. SwiftShader tái hiện điểm (448, 3) tính từ trái dưới. Tia gặp sàn cao 3,528 m trước điều khiển ở 0,6595 m. Chỉ bật lại điều khiển làm đổi điểm đó, tô thử cho RGB 255/0/255. Bản tối ưu giữ màu sàn 234/205/173, khớp toàn ảnh với cảnh chỉ bỏ điều khiển trên cả SwiftShader và D3D11. Giảm 83 xuống 40 lệnh vẽ ở góc này. D3D11 đạt thêm 117/117 góc không MSAA.
- Sai lệch nằm ở ảnh đối chứng SwiftShader chưa lọc, chưa xác định nguyên nhân bên trong bộ kết xuất. Không đổi trình xem, vật liệu, Blender, GLB hoặc ZIP. Chưa kết luận về các góc bật MSAA. Bước sau quay lại dựng mẫu, rà kho trước khi bổ sung quạt bàn kiểu Việt Nam có lồng và cánh riêng. Map vẫn tạm dừng.

## 28/12/2026 · Quạt bàn ba cánh sen ngọc
- Kho có quạt đứng, quạt đứng đảo gió và quạt nan. Dựng mới noi-that/quat-ban-sen-ngoc cao 41,2 cm bằng desk_fan.py. Đế bốn phím, lồng hai mặt, đầu xoay và ba cánh cong. Blender và GLB gần 4.280 tam giác, 3 mesh, 213.324 byte. GLB xa tĩnh 1.068 tam giác, 1 mesh, 50.668 byte.
- Dùng quạt bàn trên 6 tầng lầu của 3 nhà ống, giữ quạt đứng ở tầng trệt và tệp gốc. Edge fan.cjs đạt cả 9 tầng, kiểm tra Q ba tốc độ, O giữ hướng và đảo gió trên lầu, bóng đèn pin, bốn điểm tựa và giới hạn quét 71 góc so với bàn và màn hình. Blender desk-clearance.py kiểm tra 120 góc quay quanh trục Y của Blender sau khi nhập GLB, không phát hiện cánh xuyên lồng. Đã sửa trục kiểm thử ban đầu. Đã build và cập nhật hướng dẫn, ZIP 71.585.329 byte đạt 38 công trình, 76 liên kết, 3 biến thể bếp.
- Quạt đổi trạng thái bằng phím hoặc nút giao diện, phím vật lý trên đế đang tĩnh. Tiếp theo thêm chuyển động nhấn phím theo tốc độ. Map vẫn tạm dừng.

## 28/12/2026 · Bấm trực tiếp bốn nút trên quạt bàn
- Giữ tệp gốc viet-nam-26. Chạy riêng desk_fan.py xuất Blender và GLB tham-quan-bep/noi-that/quat-ban-sen-ngoc. Bản gần 4.508 tam giác, 7 mesh, 226.780 byte. Bản xa tĩnh 1.068 tam giác, 1 mesh, 50.680 byte.
- Có thể nhấp hoặc chạm phím một đến ba chấm trong 1,6 m, phím giữ thấp 5 mm. Nút đỏ tắt rồi bật lại. Đồng bộ Q, nút giao diện và trạng thái từng tầng. Bỏ qua kéo từ 5 px và kiểm tra vật cản của công trình. Edge desk-keys.cjs đạt ba nhà, thử chuột, cảm ứng mô phỏng, kéo, tắt, Q, trở lại tầng cũ. fan.cjs đạt cả 9 tầng, thử tốc độ, đảo gió và bóng đổ. Đã xem ảnh phóng gần. Đã build và cập nhật hướng dẫn, ZIP 71.590.869 byte đạt 38 công trình, 76 liên kết và 3 biến thể bếp.
- Chưa thử thiết bị cảm ứng thật. Bốn phím rời tăng 4 mesh bản gần. Tiếp theo làm núm đảo gió trên mô-tơ chuyển động đồng bộ phím O. Map vẫn tạm dừng.

## 28/12/2026 · Núm đảo gió trên quạt bàn
- Giữ nguyên kho viet-nam-26. Tách SwingPin làm con FanHead trong bản tham-quan-bep, thêm cổ núm và viền vàng. Nhấn O hoặc bấm núm khi quạt chạy trong tầm 1,6 m. Núm hạ 8 mm để đảo gió, nhô lên khi giữ hướng. Đồng bộ theo từng tầng. GLB gần 4.736 tam giác, 8 mesh, 236.720 byte. GLB xa tĩnh 1.068 tam giác, 1 mesh, 50.680 byte.
- Edge desk-pin.cjs đạt ba nhà, kiểm tra bấm khi tắt, khi đang quay, phím O, chuột, cảm ứng mô phỏng và trở lại tầng cũ. Đã xem ảnh phóng gần. Sửa cập nhật bóng thừa khi đèn pin quay đi. fan.cjs đạt 9 tầng, desk-keys.cjs đạt 3 nhà. Đã build và cập nhật hướng dẫn, ZIP 71.597.803 byte đạt 38 công trình, 76 liên kết và 3 biến thể bếp.
- Chưa thử màn hình cảm ứng thật. Núm nhỏ có thể bị lồng che từ phía trước. Tiếp theo rà kho đèn học để bổ sung ánh sáng cục bộ cho bàn làm việc, giữ lối đi và khoảng quét quạt. Map vẫn tạm dừng.

## 28/12/2026 · Đèn học sen ngọc
- Đã rà kho và dựng mới den/den-hoc-sen-ngoc với chụp lượn tám cánh, khớp màu đồng, chân đế và công tắc. Blender và hai GLB, mỗi bản 2 mesh. Bản gần 2.788 tam giác, 135.832 byte. Bản xa 1.124 tam giác, 53.912 byte.
- Đặt trên bàn làm việc 6 tầng lầu của 3 nhà ống. Phím J hoặc nút giao diện bật nguồn sáng riêng, nhớ theo tầng trong phiên. Giữ phím J cho nồi cơm ở tầng trệt. Edge study.cjs kiểm tra 16 điểm tựa, khoảng trống với màn hình và quạt, ghi nhớ trạng thái, đổi nhà, đo vùng 16 × 16 pixel khi tắt đèn trần ban đêm. Đã sửa nguồn sáng đặt cao dư 1 m. Giá trị RGB trung bình vùng đo tăng từ 28–40 lên 85–109. desk-pin.cjs đạt 3 nhà. Đã build và cập nhật hướng dẫn, ZIP 71.795.188 byte đạt 38 công trình, 76 liên kết, 3 biến thể bếp.
- Đèn chưa tạo bóng riêng, công tắc trên đế còn tĩnh. Tiếp theo thêm thao tác chạm công tắc và kiểm tra tầm với. Map vẫn tạm dừng.

## 28/12/2026 · Công tắc đèn học bấm trực tiếp
- Giữ nguyên mẫu viet-nam-26. Xuất biến thể tham-quan-bep/den/den-hoc-sen-ngoc có nút nguồn màu kem in biểu tượng nguồn, hạ 3 mm khi bật. GLB gần 2.840 tam giác, 3 mesh, 139.156 byte. Bản xa tĩnh 1.124 tam giác, 2 mesh, 53.940 byte.
- Nhấp hoặc chạm trong tầm 1,6 m, kiểm tra vật cản, bỏ qua kéo camera. Đồng bộ phím J, nút giao diện và trạng thái từng tầng. Edge study-switch.cjs đạt 6 tầng lầu, nhận bấm ở 1,25 m, bỏ qua ở 1,74 m và khi kéo, thử chuột và cảm ứng mô phỏng. Xem ảnh phóng gần. desk-keys.cjs đạt ba nhà, study.cjs đạt kiểm tra ánh sáng và chuyển tầng. Đã build và cập nhật hướng dẫn, ZIP 71.796.483 byte đạt 38 công trình, 76 liên kết và 3 biến thể bếp.
- Chưa thử trên màn hình cảm ứng thật. Tiếp theo rà kho sách vở, chọn mẫu sổ tay mở trên bàn dưới đèn nếu đủ chỗ. Map vẫn tạm dừng.

## 28/12/2026 · Sổ tay sen hồng và bút chì
- Thêm vat-pham/so-tay-sen-hong bằng lotus_notebook.py, bìa xanh, trang kẻ dòng, tranh sen, dây đánh dấu và bút chì. Có bản Blender, GLB gần 570 tam giác (31.592 byte), xa 158 tam giác (10.624 byte), mỗi bản một mesh.
- Đặt trên bàn làm việc ở 6 tầng lầu của 3 nhà ống. Chạy notebook.cjs và study-switch.cjs trên Edge, kiểm tra mặt bàn tại 16 điểm mỗi tầng, không chồng đèn, quạt hay màn hình. Bật đèn làm sáng trang sổ, công tắc vẫn hoạt động. Ảnh cận cảnh bằng camera kiểm thử ở .tour-tools/notebook-1.png.
- Đóng gói lại và chạy package-tour.py --test đạt 38 cảnh ngoại tuyến, 76 tệp liên kết và 3 biến thể bếp. Trang tham quan trả HTTP 200.
- Sổ và bút còn tĩnh. Bước sau thêm chế độ xem gần tranh sen khi chạm vào trang, trả lại góc nhìn khi thoát. Map tiếp tục tạm dừng.

## 28/12/2026 · Xem gần sổ tay sen hồng
- Nhấp hoặc chạm sổ trong tầm 1,6 m. Camera tự căn theo tỷ lệ màn hình, giữ vị trí người xem. Chạm lại, chọn Trở lại hoặc Esc để thoát. Chuyển tầng tự hủy chế độ xem gần.
- Edge chạy .tour-tools/book-view.cjs đạt 6 tầng lầu của 3 nhà ống. Kiểm tra ngoài tầm, khung hình, giữ W, phục hồi vị trí, hướng và góc mở, đổi tầng. Đã chuyển nút thoát khỏi menu thu gọn sau khi thử cảm ứng giả lập 410 × 860. study-switch.cjs đạt cả 6 tầng lầu. package-tour.py --test đạt 38 cảnh ngoại tuyến, 76 tệp và 3 biến thể bếp.
- Chưa thử điện thoại thật, chưa lật trang hay cầm bút. Bước sau tách bút thành mesh riêng ở bản gần để thử nhấc và đặt lại theo PencilGrip. Tiếp tục tạm dừng map.

## 28/12/2026 · Nhấc và đặt bút chì trên sổ sen
- Lưu bản trước vào .tour-tools/notebook-before-pencil.zip. Blender 5.3 xuất lại StudyPencil xoay quanh PencilGrip. GLB gần 2 mesh, 570 tam giác, 32.496 byte. GLB xa vẫn 1 mesh, 158 tam giác, 10.624 byte.
- Trong góc xem sổ, chạm bút hoặc dùng nút để nhấc và đặt lại trong 0,38 giây. Tự trả bút khi thoát hoặc đổi tầng. Cập nhật hướng dẫn và gói ngoại tuyến.
- Edge chạy book-view.cjs và notebook.cjs đạt 6 tầng lầu của 3 nhà ống. Đã thử nhấp, chạm giả lập 410 × 860, nút, khoảng hở khi nhấc, vị trí và góc bút khi đặt, thoát và chuyển tầng. Ảnh .tour-tools/pencil-2.png. package-tour.py --test đạt 38 cảnh ngoại tuyến, 76 tệp và 3 biến thể bếp.
- Chưa có bàn tay hay nét viết, chưa thử điện thoại thật. Bước sau thử vẽ một nét lá sen theo đầu bút trên trang trái. Map tiếp tục tạm dừng.

## 28/12/2026 · Vẽ lá sen bằng bút chì
- Trong góc xem sổ, nhấc bút rồi chọn Vẽ lá sen. Bút đi theo cuống, viền và gân lá trong 4,9 giây tính cả lúc hạ và nâng ngòi, sau đó dịch sang lề trái. Có thể xóa nét khi nhấc bút. Thoát giữa chừng hủy nét dở, đổi tầng xóa hình.
- Chỉ tạo một mesh nét chì khi vẽ lần đầu, dùng lại 480 đoạn bằng drawRange. Không đổi Blender, GLB hay map.
- Edge chạy .tour-tools/leaf.cjs và book-view.cjs đạt 6 tầng lầu của 3 nhà ống. Kiểm tra vị trí đầu chì so với nét đang hiện, hoàn tất và xóa trên mỗi nhà, thoát khi vẽ, chuyển tầng, phục hồi camera. Đã xem ảnh dọc giả lập 410 × 860 ở .tour-tools/leaf-2.png. package-tour.py --test đạt 38 cảnh ngoại tuyến, 76 tệp và 3 biến thể bếp.
- Chỉ vẽ theo mẫu, chưa vẽ tự do hay thử điện thoại thật. Lượt sau rà kho để dựng thêm một vật dụng học tập Việt Nam chưa trùng mẫu, ưu tiên hộp bút có nắp trượt nếu bàn còn chỗ.

## 28/12/2026 · Hộp bút tre hoa mai
- Đã rà tên tệp và danh mục, chưa thấy mẫu trùng. Dựng bamboo_case.py, xuất Blender và GLB vat-pham/hop-but-tre-hoa-mai. Hộp 206 × 76 × 30 mm, nắp xanh có cành mai, hai bút màu, tẩy và thước. Bản gần 2 mesh, 2.584 tam giác, 130.040 byte. Bản xa 1 mesh, 24 tam giác, 2.864 byte.
- Đặt cạnh sổ trên lầu nhà ống. Chọn trong tầm 1,6 m rồi chạm hộp hoặc dùng nút mở và đóng. Nắp trượt 155 mm trong 0,53 giây. Đã chuyển tẩy sang trái và căn camera theo nắp sau khi xem ảnh.
- Edge chạy .tour-tools/case.cjs và book-view.cjs đạt 6 tầng lầu của 3 nhà. Kiểm tra mặt bàn, khoảng trống lúc đóng và mở, khung hình, thoát và đổi tầng, thao tác sổ. Xem ảnh .tour-tools/case-open-2.png trên màn hình dọc giả lập. package-tour.py --test đạt 38 cảnh ngoại tuyến, 76 tệp và 3 biến thể bếp.
- Chưa thử điện thoại thật, chưa lấy đồ ra khỏi hộp. Bước sau giảm số tam giác ở các cánh mai bằng mặt phẳng có viền và so ảnh gần. Tiếp tục tạm dừng map.

## 28/12/2026 · Giảm hình học hộp bút tre hoa mai
- Lưu nguồn, Blender, GLB, JSON và ảnh cũ vào .tour-tools/case-before-inlay.zip. Dựng lại 20 cánh mai dạng phù điêu 12 tam giác mỗi cánh. Đổi vạch thước, cành mai và chỉ viền thành dải phẳng. Xuất lại Blender và GLB.
- Bản gần vẫn 2 mesh, từ 2.584 xuống 1.522 tam giác (giảm 41,1%), từ 130.040 xuống 95.500 byte (giảm 26,6%). GLB xa 24 tam giác, 2.864 byte, trùng từng byte với bản lưu.
- So ảnh cùng góc .tour-tools/mai-before.png và mai-after.png bằng mai.cjs, vẫn rõ bốn bông mai. Edge case.cjs đạt 6 tầng lầu của 3 nhà ống khi mở, đóng, thoát, đổi tầng. package-tour.py --test đạt 38 cảnh ngoại tuyến, 76 tệp và 3 biến thể bếp.
- Chưa đo FPS trên máy yếu hay điện thoại thật. Lượt sau thử lấy tẩy từ hộp để xóa lá sen trên sổ. Map vẫn tạm dừng.

## 28/12/2026 · Tẩy lá sen từ hộp bút tre
- Lưu mẫu cũ ở .tour-tools/case-before-eraser.zip. Tách StudyEraser trong Blender. GLB gần 3 mesh, 1.522 tam giác, 96.408 byte (tăng 908 byte). GLB xa 24 tam giác, trùng từng byte bản trước.
- Khi bút đang nhấc và lá đã vẽ xong, chọn Dùng tẩy. Hộp tự mở, camera theo tẩy, ba lượt xóa dọc dùng lại lưới nét chì, tẩy trở về và nắp khôi phục trạng thái. Chu trình 5,6 giây. Thoát trước khi xóa hết khôi phục hình.
- Edge chạy leaf.cjs trên 6 tầng lầu, trong đó thử xóa hoàn chỉnh tại tầng 2 của cả 3 nhà, có màn hình dọc giả lập. erase-cancel.cjs kiểm tra nắp mở sẵn, hủy, thử lại và đổi tầng giữa lúc xóa. Ảnh .tour-tools/eraser-1.png. package-tour.py --test đạt 38 cảnh ngoại tuyến, 76 tệp và 3 biến thể bếp.
- Tẩy di chuyển tự động, chưa kéo bằng tay hay thử điện thoại thật. Lượt sau rà kho mẫu trước khi bổ sung vật dụng Việt Nam mới ngoài góc học tập. Map tiếp tục tạm dừng.

## 28/12/2026 · Đàn nguyệt khảm sen
- Rà kho chưa thấy đàn nguyệt hoặc đàn kìm. Dựng mẫu trang trí hai dây, bầu tròn 32 cm, cần gỗ sẫm, hai cụm sen và bốn trục. Có Blender, GLB gần và xa, ảnh và dữ liệu trình xem ở vat-pham/dan-nguyet-kham-sen. Dùng vỏ chung cho bầu đàn để bỏ các mặt khuất bên trong.
- GLB gần 2.712 tam giác, 131.684 byte. Xa 552 tam giác, 31.812 byte. Mỗi bản 1 primitive. Chạy check.cjs trên hai GLB và xem ảnh. Edge chạy .tour-tools/lute.cjs mở trực tiếp, đổi gần sang xa, đóng và tìm không dấu được đúng một mẫu. Đã thêm tham số model cho thư viện VN26.
- Xem http://127.0.0.1:5180/viet-nam-26/index.html?model=vat-pham/dan-nguyet-kham-sen
- Kích thước do mình chọn cho mẫu trang trí, chưa có âm thanh hay thao tác chơi đàn, chưa đặt vào nhà. Bước sau kiểm tra giá đàn sẵn có để bố trí trong phòng khách và thử khoảng trống lối đi. Map tiếp tục tạm dừng.

## 28/12/2026 · Đàn nguyệt trong phòng khách
- Giá đàn có sẵn rộng 5,8 m là giá đàn đá. Giữ nguyên mẫu đó và dùng móc treo hai nhánh cho đàn nguyệt ở khoảng tường giữa TV và cầu thang trên tầng trệt của 3 nhà ống. Thêm vùng va chạm và nút Đàn nguyệt khi ngồi sofa. Đã chỉnh khung hình và hàng nút cho màn hình hẹp.
- Edge chạy wall-probe.cjs và lute-view.cjs. Kiểm tra khoảng trống với hình học ngôi nhà, lối đi cách cạnh nhà 68 cm, vùng chặn sát đàn, hai vị trí sofa mỗi nhà, thoát bằng Esc, nút Trở lại và đứng dậy. Đạt ở 950 × 600 và 360 × 740 giả lập. Ảnh .tour-tools/lute-view-2.png. package-tour.py --test đạt 38 cảnh ngoại tuyến, 76 tệp và 3 biến thể bếp.
- Đàn chỉ để ngắm từ sofa, chưa có âm thanh hay thao tác lấy xuống. Bước sau thử chạm trực tiếp đàn khi đứng gần và kiểm tra vật che. Map vẫn tạm dừng.

## 28/12/2026 · Chạm đàn nguyệt khi đứng và kết thúc phát triển tự động
- Ở tầng trệt 3 nhà ống, nhấp hoặc chạm đàn trong tầm 1,6 m để xem gần. Kiểm tra vật che và phân biệt kéo xoay với chạm. Khóa di chuyển trong lúc xem. Chạm lại, chọn Trở lại hoặc nhấn Esc để thoát.
- Edge chạy lute-tap.cjs đạt cả 3 nhà, gồm ngoài tầm, kéo, vật chắn thử nghiệm, phục hồi camera, đặt lại vị trí. lute-view.cjs đạt 6 vị trí sofa. Màn hình dọc dùng giả lập. Đàn chỉ để ngắm. Đóng gói lại Tham-quan-38-tuong-tac.zip, package-tour.py --test đạt 38 cảnh, 76 tệp và 3 biến thể bếp.
- Kiểm kê khi dừng có 267 mẫu VN26 đủ Blender, GLB gần và xa. Danh mục tĩnh hiện có 236 mẫu. Kho thương hiệu có 560 mục thuộc 28 nhóm. Tham quan có 38 công trình, 62 tầng, 46 cửa chính và 38 vế thang.
- Đã xác nhận lịch tắt và không có lần chạy kế tiếp. Dừng tại đây theo yêu cầu. Bản đồ 3D vẫn tạm dừng.
