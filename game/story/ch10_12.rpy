## =============================================================================
##  Chương 10 – 12
## =============================================================================

## -----------------------------------------------------------------------------
## Chương 10: Bảng kê khai cuối cùng
## -----------------------------------------------------------------------------
label ch10:
    call chapter_card(10, "Bảng kê khai cuối cùng", "Ngày 6 · Đêm", d=6)
    scene bg counter collapse
    $ mood("collapse")
    call chapter_card_out

    "Sau cú giật ngược ở ngưỡng cửa, tôi không còn đủ kiên nhẫn để tự dối mình rằng tầng hầm chỉ đang bị lệch áp suất."
    "Tờ lệnh niêm phong đã nhòe quá nhiều, các con dấu đỏ loang thành những vệt máu khô xám xịt."
    "Nhưng thứ khiến lồng ngực tôi thắt lại không phải tờ giấy đó, mà là sự im lặng kỳ lạ của những món đồ trên kệ phía sau lưng."
    "Bình thường, mỗi lọ giữ một nhịp riêng. Có lọ rung khẽ theo dòng khí nén tuyến Tây, có lọ ánh xanh khi tàu điện chạy qua đường ray phía trên, có lọ câm bặt suốt hàng năm trời."

    play sound resonance
    "Nhưng hôm nay, tất cả cùng rung."
    scene cg shelf_resonance with slow_dissolve
    $ mood("echo", ambient=False)
    "Không phải tiếng lách tách rời rạc. Đó là một tần số trầm, dày, đều đặn đến mức rung cả những chiếc ốc vít đồng trên tay vịn ghế."
    "Từng lọ thủy tinh bật lên một quầng sáng mờ — không phải vàng ấm của đèn treo, không phải xanh lam của bộ nhớ tràn. Một thứ ánh xám bạc pha tím nhạt, giống hệt lớp sương đọng trên rãnh thủy ngân hôm Mara đặt nó xuống quầy."
    k "Cái quái gì thế này…"

    "Tôi chạm vào thành một chiếc lọ ngang tầm mắt. Đầu ngón tay tê buốt — không phải dòng điện rò, mà độ rung cộng hưởng của một thứ đang cố phát lại cùng một đoạn ghi âm từ hàng trăm điểm phát khác nhau."
    "Nhãn dán vốn ghi GATE-04B // ECHO_LOW đang co giãn, tự xóa từng ký tự rồi xếp lại thành một dãy số mới."
    "EXP-09 // SHIFT-END // 00:59."
    "Lọ thứ hai. Lọ thứ ba. Tận tới những hộp gỗ dán nhãn Mẫu số 0 ở góc thấp nhất — tất cả đồng bộ vào một nhịp duy nhất."
    "Tần số ấy không dội ra cửa thông gió. Nó dội ngược vào trung tâm căn phòng — thẳng vào bàn hiệu chuẩn nơi bốn kỷ vật đang nằm."

    scene bg counter collapse with dissolve
    "Quay lại quầy, tôi thấy cả bốn món đồ đã tự xoay theo cùng một trục."
    "Cột thủy ngân đập liên hồi vào vách kính như muốn phá niêm phong. Kim la bàn quay tròn rồi khóa chặt vào khe hở giữa tấm lót và mép đồng. Lõi nứt đôi nối hai nửa vỡ bằng một sợi chỉ năng lượng run rẩy. Thẻ của Borin bốc lên làn khói mỏng mang vị kim loại nguội ngắt."
    k "Đủ rồi."
    play sound clank
    "Tôi vươn tay ngắt cầu dao phụ ở góc tường. Cần gạt lạnh buốt, cứng đờ như bị hàn chết vào khung đá từ nhiều năm trước."
    play sfx2 powerup
    $ diag("FREQ_LOCK: 59.00Hz", "ARCHIVE_INDEX: 09-KRAFT_M", "ECHO_COUNT: 34 // UNRESOLVED", "WARNING: REALITY_BUFFER_CONVERGING", tone="white")
    "Chiếc máy chẩn đoán bật sáng trở lại. Dấu gạch ngang biến mất; dữ liệu cuộn nhanh đến mức các đường sóng chồng lên nhau thành một khối sáng trắng xám."

    play sound page
    "Tôi lật mạnh qua các trang sổ cũ. Không trang nào còn giữ nét chữ tách rời của từng vị khách."
    "Từ trang đầu tới trang áp chót, các cột Người gửi, Vật gửi, Ghi chú đã hòa tan thành một bảng kê khai duy nhất — bằng nét mực xanh đậm, hơi nghiêng sang phải. Nét chữ của tôi."
    $ diag_off()
    $ paper("BẢNG KÊ KHAI", "Mục 01 — Thời gian giữ: 1 phút cuối trước khi ngắt van. Người ký: Kraft.", "Mục 02 — Tọa độ mất liên lạc: Hầm 00, trục dọc. Người ký: Kraft.", "Mục 03 — Lõi ổn định tách đôi: Dấu bảo trì 00. Người ký: Kraft.", "Mục 04 — Biên chế dự phòng cháy sém: Vân tay ngón trỏ phải. Người ký: Kraft.")
    k "Không phải họ. Không thể nào là tôi đã ký tất cả những thứ này."
    $ paper_off()

    "Nhưng ký ức không cho tôi thêm lối thoát nào. Khi tần số đạt đỉnh, âm thanh bẻ gãy thành một chuỗi tiếng vọng chồng lên nhau — như căn phòng đang mở cùng lúc bốn kênh bộ đàm."
    scene black_soft with flash_violet
    play sfx2 static
    radio "Khóa van phụ đi! Đừng chờ chuyến kế tiếp!"
    "Tiếng nước xiết trong khoang tàu ngầm."
    play sfx2 static
    radio "Tín hiệu dẫn đường lệch rồi, tôi không thấy đường xuống!"
    "Tiếng gió rít qua khe nứt."
    play sfx2 crystal
    radio "Lõi quá tải! Ai đã chỉnh lại ngưỡng đồng bộ?"
    "Tiếng tinh thể nứt toác dưới áp suất tím sẫm."
    play sfx2 clank
    radio "Cửa kẹt rồi! Rút đi, đừng giữ nữa!"
    "Tiếng đòn sắt va vào chốt khóa nặng nề."
    play sound alarm
    "Tất cả những giọng nói ấy đều kết thúc bằng cùng một âm thanh: tiếng còi báo động ngắt quãng của Ga Số 0, và một người đàn ông gào lên trong buồng hiệu chuẩn rằng ông sẽ không ngắt mạch cho tới khi toàn bộ biên chế bước qua được ngưỡng an toàn."
    stop sound fadeout 2.0

    scene bg counter collapse with dissolve
    "Tôi ôm đầu, lưng va vào mép kệ. Những lọ thủy tinh không rơi; chúng chỉ rung theo nhịp chung, như những chiếc chuông nhỏ đang cùng đọc kinh cầu cho một ca trực đã chết."
    "Bốn kỷ vật trên bàn không còn giống đồ của bốn người xa lạ ghé tiệm qua năm ngày nữa."
    "Chúng là bốn mảnh ghép của một bản ghi chép bị xé nát — mỗi mảnh giữ một phần lỗi kỹ thuật, một phần sự chần chừ, một phần lý do khiến tôi không bao giờ chịu ký vào biên bản kết thúc."
    play sound page
    "Tôi mở trang cuối cùng. Nay hiện lên một dòng kẻ ngang mờ nhạt, và ở cuối dòng là một khoảng trống dành cho chữ ký. Không có tên ai in sẵn. Chỉ một con số nhỏ ở góc dưới bên phải: Ngày 7 / 7."
    $ ledger_add("final", "Còn trống · Ngày 7 / 7")
    "Tiếng ống đồng ngân lên một nốt trầm kéo dài — như tiếng thở ra sau cùng của một người vừa nhận ra căn phòng này chưa từng có lối thoát, chỉ có một bản kê khai chưa bao giờ được khép lại."
    return


## -----------------------------------------------------------------------------
## Chương 11: Bản vẽ bị vùi lấp
## -----------------------------------------------------------------------------
label ch11:
    call chapter_card(11, "Bản vẽ bị vùi lấp", "Ngày 7 · Ngày cuối cùng", d=7)
    scene bg counter collapse
    $ mood("collapse")
    call chapter_card_out

    "Ngày thứ bảy không bắt đầu bằng tiếng chuông báo ca trực. Khi nhận thức của tôi quay lại, tầng hầm đã chìm trong một thứ ánh sáng nặng nề, đục như nước hồ sau cơn lũ."
    "Ánh đèn treo đứng yên ở một độ sáng yếu ớt. Lớp bụi xám quanh bốn kỷ vật dày lên trông thấy, như vừa có một lớp tro rơi xuống từ trần nhà."
    "Tôi không chạm vào máy chẩn đoán. Cỗ máy ấy đã hoàn thành việc chọc thủng lớp tự huyễn của tôi; giờ nó chỉ còn một viền sáng xanh nhạt quanh khung kính, im lặng như một người gác cổng đã hết ca."

    play sound page
    "Tôi mở ngăn kéo bên trái — nơi cất những cuộn giấy xanh đã ngả vàng khói từ thời Ga Số 0 mới dựng."
    "Bản vẽ kết cấu Ga Trung Chuyển Số 0."
    "Giấy cứng và giòn, các nếp gấp kêu lạo xạo dưới lòng bàn tay. Tôi kéo kính xuống, dùng ngón trỏ rà theo từng đường mực trắng."
    "Tầng hầm ở độ sâu âm bốn mươi hai mét. Phía trên là hành lang trung chuyển cũ. Phía trên nữa là trục cầu thang sắt dẫn lên sảnh vé và tuyến dân cư."
    "Ở rìa bản vẽ có một ô ghi chú bằng nét bút chì kỹ thuật của chính tôi: Van xả áp phụ — kiểm tra định kỳ mỗi 72 giờ."
    k "Nếu lối lên bị khóa, thì phải có một cái chốt ở đâu đó. Không thể nào một công trình của Hiệp hội lại tự bít đường thoát chỉ sau một tờ giấy niêm phong."

    "Tôi xoay cuộn bản vẽ, chuyển sang mặt cắt phụ của trục cầu thang. Rồi ngón tay khựng lại."
    scene cg blueprint with slow_dissolve
    "Ở khoảng giữa âm ba mươi và âm mười lăm mét — đúng đoạn cầu thang tôi vẫn tin là đang nằm sau cánh cửa sắt — đường nét không còn là những bậc thang song song nữa."
    "Một khối ký hiệu gạch chéo dày đặc, kèm dấu bê tông cốt thép đổ tràn và vệt nhiệt hóa thạch, phủ kín toàn bộ trục đứng."
    play sound thud
    "Dưới chân khối ký hiệu là một dòng chữ đóng dấu."
    "Vùi lấp vĩnh viễn."
    $ ledger_add("blueprint", "SEALED // PERMANENT_BURIAL")
    "Qua thấu kính đồng, những đường gạch chéo không nằm phẳng trên giấy; chúng nổi lên thành các lớp gờ mỏng, rung nhẹ theo nhịp ù của ống đồng."
    k "Không thể nào… Hai hôm trước, hai đứa nhóc Beastman còn đi ngang qua cửa. Chúng còn rọi đèn vào khe cửa."

    "Đúng vậy. Đèn pin magitech. Chùm sáng trắng lạnh."
    "Nhưng khi tôi nhớ lại góc chiếu của chùm sáng đó, một chi tiết rợn người bật ra: ánh sáng không hề đi từ phía cầu thang xuống."
    "Khi cố định vị trí hai bóng dáng trẻ tuổi ấy lên mặt cắt kết cấu, tôi nhận ra họ đang đứng ở một mặt bằng cao hơn hẳn trục hầm này — cách nhau bởi một lớp đá và hợp kim dày hàng chục mét mà không tiếng bước chân nào xuyên qua được."
    k "Lối lên đã sập từ lâu rồi. Từ trước khi có tờ lệnh niêm phong bảy ngày."

    scene bg door collapse with slow_dissolve
    "Tôi đi thẳng về phía cánh cửa sắt. Không cần thử kéo chốt nữa. Tôi chỉ áp lòng bàn tay lên mặt thép xỉn màu, lắng nghe."
    "Bên kia không có tiếng gió. Không tiếng ray tàu điện. Chỉ có một áp lực đặc quánh, nặng như hàng nghìn tấn đất đá đè thẳng xuống nóc hầm — âm thanh của một hầm trú ẩn đã bị chôn vùi sau sự cố của ca trực cuối."

    scene bg counter collapse with slow_dissolve
    "Khi tôi quay lại, bản vẽ đã tự đổi màu ở góc dưới bên phải. Những nét mực mô tả sảnh vé mờ dần, nhường chỗ cho một sơ đồ nhỏ hơn, khép kín hơn — với duy nhất một vòng tròn đỏ sẫm nằm ngay tại bàn làm việc của tôi."
    "Bên trong vòng tròn không có lối ra. Chỉ có tên của bốn kỷ vật, một dấu vân tay, và một dòng chữ nhỏ: BUFFER_LOCKED."
    $ ledger_add("blueprint", "BUFFER_LOCKED", "Vòng tròn đỏ khoanh đúng bàn hiệu chuẩn. Không có lối ra.")

    "Tôi ngồi sụp xuống ghế. Suốt bảy ngày tự dựng, tôi đã dùng tờ công văn phá dỡ như một chiếc đồng hồ cát để tin rằng mình đang có hạn chót, rằng mình đang dọn dẹp một tiệm cầm đồ trước khi bàn giao."
    "Nhưng không có đội thu hồi nào đang chờ trên cầu thang. Không có ngày thứ tám."
    "Chỉ có một tầng hầm đã bị khóa từ khoảnh khắc lõi ma lực vỡ tung, và một người thợ hiệu chuẩn từ chối buông tay khỏi chiếc bàn của mình."
    play sfx2 crystal
    "Tôi chạm vào lõi nứt đôi. Ánh sáng bên trong nó không còn chớp tắt rời rạc; nó hòa cùng nhịp rung của đồng hồ, tiếng gõ của la bàn, mùi khét của thẻ thành một hợp âm trầm đục."
    "Lời thông báo cuối cùng rằng thời gian của tôi ở Ga Trung Chuyển Số 0 đã cạn từ lâu — chỉ còn lại sự thật đang chờ được gọi tên."
    return


## -----------------------------------------------------------------------------
## Chương 12: Dư chấn của chính mình
## -----------------------------------------------------------------------------
label ch12:
    call chapter_card(12, "Dư chấn của chính mình", "Ngày 7 · Phút thứ năm mươi chín", d=7)
    scene bg counter collapse
    $ mood("echo")
    play music echoes fadein 4.0
    call chapter_card_out

    "Không có tiếng chuông nào báo hiệu khoảnh khắc mọi lớp vỏ tự vệ vỡ vụn. Chỉ có ánh đèn treo sụp xuống thành một dải xám tro, rồi bật ngược lên thành những vệt tím nhạt."
    "Bản vẽ kết cấu vẫn trải rộng trên bàn như một tấm vải liệm bằng giấy xanh. Dòng chữ vùi lấp loang ra, biến toàn bộ khu hầm thành một chấm đen khép kín ở âm bốn mươi hai mét."
    "Tôi đưa tay chạm vào gọng kính và nhận ra tròng phải đã nứt một đường chân chim từ lâu. Trước đây, tâm trí tôi tự lấp phần khuyết đó bằng thói quen nhìn."
    k "Còn lại cái gì…"
    "Giọng tôi không dội vào vòm gạch nữa. Nó mỏng, khô, tắt ngay ở mép bàn."

    "Bốn kỷ vật bắt đầu đổi hình."
    play sound drip
    "Cột thủy ngân của Mara tách thành hàng trăm hạt li ti, trôi ngược lên rồi hòa vào một vầng khói xám. Trong đó, tôi thấy lại đôi vai rộng của cô — không ở bến tàu ngầm, mà ở một hành lang ngập nước đục, tay bám chặt vào thành khoang hiệu chuẩn trước khi áp suất xé toạc khớp nối."
    play sound wings
    "Kim la bàn của Tarek bật tung lên, hóa thành những tia sáng xanh nhạt, vẽ lại quỹ đạo của một chuyến bay không có điểm hạ cánh. Tọa độ SEC-00 không trỏ tới lối thoát nào — nó chỉ là điểm rơi thẳng đứng của một tín hiệu dẫn đường bị chính tay tôi ghì lại ở phút cuối."
    play sound crystal
    "Giữa hai nửa lõi của Vespera hiện lên dấu khắc kép nối vòng tròn nhỏ. Không có sự phản bội nào. Chỉ có một van khóa phụ mà tôi đã tự tay ép quá ngưỡng để giữ cho vùng đệm không sụp ngay lập tức."
    play sound thud
    "Thẻ của Borin tan thành tro mịn, để lộ dãy số EXP-09 chồng lên một dòng chữ nhỏ tôi chưa bao giờ chịu đọc hết: CALIBRATOR_ON_SITE: KRAFT_M // STATUS: NON-RESPONSIVE."

    play sound page
    "Tôi mở ngăn kéo dưới cùng. Cuốn sổ không còn khóa chốt đồng. Ở trang cuối, mực xanh tự xếp thành một bản ghi chép duy nhất, không chừa chỗ cho sự chối cãi."
    $ paper("CA TRỰC CUỐI — GA TRUNG CHUYỂN SỐ 0", "Sự cố: Quá tải buồng hiệu chuẩn & sụp đổ cổng 00.", "Số người có mặt tại hiện trường: 05.", "Số người rời khỏi khu vực niêm phong: 00.", "Ghi chú kỹ thuật: Chủ thể Kraft_M từ chối ngắt mạch; khởi tạo vùng đệm dư chấn 7 ngày.")
    k "Không…"
    "Tôi lùi lại, lưng va vào mép kệ."
    k "Nếu tôi chết rồi… thì ai đang đứng trước quầy này?"
    $ paper_off()

    play sfx2 static
    scene cg truth_frame with flash_white
    $ mood("dark", ambient=False)
    "Máy chẩn đoán phát ra một tiếng tạch dài. Màn hình kính nhỏ sáng rực — không phải ánh xanh lam quen thuộc, mà một khung ảnh tĩnh phủ đầy nhiễu hạt."
    "Trong khung hình là bàn hiệu chuẩn của tôi. Chiếc ghế gỗ. Áo khoác bảo hộ sờn gấu."
    "Và ngay sau quầy, một người đàn ông đang gục xuống, tay trái ghì chặt cần gạt xả từ, tay phải đè lên mép sổ biên lai. Một mảnh thủy tinh ma lực găm ngang cổ áo. Máu đã khô thành màu đen sẫm."
    "Không có nhịp thở nào phồng lên dưới lớp áo ghi-lê kỹ thuật."
    "Tôi đưa tay chạm lên cổ mình. Không vết thương hở. Không hơi ấm. Chỉ một lớp bụi tro mịn bám lên đầu ngón tay — giống hệt lớp bụi phủ trên tờ lệnh niêm phong ngày thứ nhất."

    scene bg counter collapse with long_dissolve
    $ mood("echo", ambient=False)
    k "Tôi đã tự viết cái lệnh phá dỡ đó. Bảy ngày. Không phải vì Hiệp hội sắp giải tỏa Ga Số 0. Mà vì… tôi không chịu thừa nhận rằng ca trực đã kết thúc."

    "Mara không bước vào tiệm từ bến tàu ngầm. Tarek không bay lạc từ vành đai sương mù. Vespera không mang tang vật từ phiên điều trần. Borin không tới để xóa tên khỏi biên chế."
    "Họ đều là những mảnh dư chấn mắc kẹt quanh cùng một điểm gãy — đến đây để trả lại cho tôi những gì tôi đã giữ làm của riêng."
    "Một phút cuối không chịu sang trang. Một tọa độ không có lối thoát. Một vết nứt không chịu khép lại. Một biên chế không chịu bị xóa sổ."
    "Còn chiếc máy chẩn đoán báo đầy bộ nhớ? Nó không hề hỏng. Nó chỉ đơn giản là đã chứa đủ Kraft — hàng trăm bản sao của cùng một khoảnh khắc tôi cố giữ đồng đội ở lại sau cánh cửa khóa an toàn."
    $ diag("ECHO_CYCLE: 07/07", "SUBJECT_STATE: RESIDUAL_LOCK", "ACTION_REQUIRED: RELEASE_OR_ARCHIVE", tone="white")

    "Lần đầu tiên kể từ khi mở mắt ở tầng hầm này, tôi không còn giận cỗ máy, cũng không muốn trách những nét chữ trên sổ."
    "Sự thật không tàn nhẫn như tôi vẫn tưởng. Nó chỉ trần trụi đến mức không còn chừa một khe hở nào để tôi trốn thêm."
    k_think "Tôi đã chết ở phút thứ năm mươi chín của ca trực cuối."
    "Và toàn bộ tiệm cầm đồ này — từ tờ công văn, dãy lọ thủy tinh, cho tới giọng nói đang vang lên trong đầu tôi lúc này — chỉ là một khoảng lặng được kéo dài bằng lòng thương hại của một cỗ máy đã quá mệt mỏi."
    $ diag_off()
    $ ledger_add("final", "Chờ quyết định · RELEASE_OR_ARCHIVE")
    "Tôi đặt tay lên cuốn sổ, không đóng nó, cũng không xé trang cuối. Tiếng ống đồng rung lên một nhịp — trầm, sâu, như đang chờ tôi quyết định sẽ giữ lại thêm một vòng lặp nữa, hay chịu buông tay."
    return
