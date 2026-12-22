## =============================================================================
##  Chương 4 – 6
## =============================================================================

## -----------------------------------------------------------------------------
## Chương 4: Tọa độ mù (Tarek)
## -----------------------------------------------------------------------------
label ch04:
    call chapter_card(4, "Tọa độ mù", "Ngày 3 · Còn bốn ngày", d=3)
    scene bg counter flicker
    $ mood("flicker")
    call chapter_card_out

    "Đến ngày thứ ba của tờ lệnh niêm phong, tầng hầm không còn giữ được vẻ tĩnh mịch vốn có."
    "Không phải vì tiếng ồn từ mặt đất — trên kia vẫn lặng như tờ — mà vì chính không gian quanh bàn hiệu chuẩn bắt đầu phát ra những âm thanh khó gọi tên."
    "Có lúc như gió lùa qua khe nứt của một vòm hầm cũ. Có lúc như kim loại co giãn chậm rãi khi nhiệt độ đổi đột ngột."
    "Bốn chữ ĐỪNG XÓA NÓ vẫn nằm nguyên trong sổ. Tôi đã thử lau bằng khăn khô, thử chà bằng đầu ngón tay. Mực không nhòe."
    "Khi tôi đưa đèn soi dư chấn lại gần, các nét chữ ánh lên sắc xanh lam mờ — đúng thứ ánh sáng máy chẩn đoán vẫn nhả ra mỗi lần báo tràn bộ nhớ."
    k "Nếu đây là ảo giác do mệt mỏi, thì ít nhất nó cũng chịu khó giữ đúng chính tả."

    play sfx2 wings
    "Tiếng động lần này không đến từ cánh cửa sắt. Nó vang lên từ phía trên — tiếng quệt khô rốc của lông vũ và kim loại cọ vào lưới thông gió, theo sau là một cú rơi bị ghìm lại rất khẽ."
    play sound door
    "Cánh cửa sắt mở ra muộn hơn vài giây. Một người đàn ông bước vào với dáng đi dè dặt, như đang dò từng viên gạch lát nền."

    show tarek at char_center, enter_soft
    "Một Wingman. Trạc đầu ba mươi, dáng gầy gọn. Gương mặt sắc như được gọt từ đá, chiếc mỏ cong và đôi mắt hổ phách luôn trong tư thế cảnh giác."
    "Thứ giữ mắt tôi lâu nhất là đôi cánh nâu sẫm sau lưng. Chúng không xòe kiêu hãnh như trên bích chương quảng cáo tuyến bay liên lục địa; rìa lông xơ xác, và ở khớp cánh trái có một thanh nẹp kim loại mảnh quấn băng vải sẫm màu."
    t "Ông là Kraft?"
    "Giọng khản nhẹ, âm sắc của người quen nói lớn giữa gió rít."
    k "Đúng. Còn cửa tiệm thì sắp đóng trong bốn ngày nữa. Nếu anh cần trạm sửa chữa hàng không, lên tầng trên."
    t "Tôi không bay được nữa từ lâu rồi."
    "Anh ta tiến lại gần quầy. Dây đai da chéo ngực giữ chiếc ống nhòm mini va nhẹ vào khóa đồng khi anh dừng lại."
    t "Người ta bảo dưới này có người đọc được dư chấn của đồ vật. Tôi chỉ muốn biết tại sao cái la bàn này không chịu chỉ hướng."

    play sound clank
    "Anh ta đặt một chiếc la bàn lên tấm lót cao su."
    "Vỏ đồng móp nhẹ một góc, như từng bị vật nặng đè trúng hoặc rơi từ độ cao lớn. Hai bên viền có đường khắc mô phỏng đôi cánh, nay đã gãy cụp một bên."
    "Khi tôi chạm vào mặt kính, kim chỉ không quay theo từ trường chung của tầng hầm, cũng chẳng rung loạn xạ như khi gặp nhiễu ma lực."
    "Nó chỉ hơi nghiêng đầu xuống, rồi khẽ giật từng nhịp ngắn — như một chiếc dùi gõ nhẹ vào mặt đáy."
    $ ledger_add("tarek", "Đang kiểm tra")

    k "Cái này không hỏng vì từ trường. Nó bị khóa hướng."
    t "Hướng nào?"
    "Anh ta nghiêng đầu — phản xạ lắng nghe rất đặc trưng của loài có cánh."
    t "Tên tôi là Tarek. Trinh sát không phận cũ. Lúc còn làm việc, thứ này chưa bao giờ sai quá nửa độ."
    k "Vậy thì bây giờ nó sai hoàn toàn. Kim không chỉ về cực bắc, cũng không chỉ về trạm phát tín hiệu gần nhất. Nó đang kéo thẳng xuống dưới."
    t "Dưới sàn? Hầm này còn tầng dưới nữa à?"
    k "Không có tầng nào được ghi trên bản đồ của Hiệp hội."

    play sound tick
    "Tôi mở nắp sau bằng tua-vít đồng. Tách. Trong khoang rỗng, sát mép vành, không cuộn dây nào bị đứt — chỉ có một hàng ký tự khắc chìm rất mảnh, phủ bụi xám bám chặt."
    "Tôi dùng chổi lông mềm quét sạch lớp bụi."
    scene cg tarek_compass with slow_dissolve
    "Khi ánh đèn hắt thẳng vào rãnh khắc, dạ dày tôi thắt lại một nhịp."
    "Đó không phải độ kinh hay vĩ độ của bầu trời Furedia. Đó là một chuỗi mã kết cấu nội bộ."
    "SEC-00 / VAULT-B / SHIFT-END."

    scene bg counter flicker with dissolve
    show tarek at char_center
    t "Ông thấy gì?"
    k "Tọa độ khắc ngầm. Nó trỏ thẳng vào khu vực này. Tầng hầm Ga Số 0."
    t "Vô lý. Chuyến trinh sát cuối của tôi là ở vành đai sương mù phía Tây. Lúc bị nhiễu động xé rách, tôi cố hạ cánh khẩn cấp về phía nam. Làm sao một cái la bàn lại lưu tọa độ của cái hố chuột này?"

    play sound powerup
    "Tôi không tranh luận. Tôi nối hai kẹp đồng của máy chẩn đoán vào rìa vỏ la bàn."
    $ diag("ERR_SYNC: 59m -> 00m", "BUFFER_OVERFLOW: DUPLICATE_ECHO", "VECTOR_LOCK: VERTICAL_DOWN", "DEPTH_MATCH: 00")
    "Cùng kiểu đồ thị méo mó đã xuất hiện với chiếc đồng hồ của Mara."
    k "Anh có nhận tiền cho chuyến đi đó không?"
    $ diag_off()

    "Tarek im lặng một lúc. Vết sẹo trên má tôi lại giật khẽ — báo hiệu câu trả lời sắp chạm vào thứ mà cả hai đều đang né tránh."
    t "Tôi không cần tiền. Có người bảo nếu bán cái la bàn này, tôi sẽ quên được cảm giác lúc buông tay khỏi đội hình."
    t "Nhưng… tôi không bán được. Nếu bán nó, tôi sẽ không còn biết mình đã rẽ sai ở chỗ nào."
    k "Anh đã ra lệnh rút lui hay ở lại?"
    "Tarek ngẩng lên, ánh nhìn sắc như lưỡi dao cùn."
    t "Ông hỏi thế là có ý gì? Trong sổ công tác của Hiệp hội, tôi là người báo tọa độ sai khiến toán tiền trạm mất liên lạc."
    t "Nhưng ai ở trên không lúc bão ma lực quét qua mới biết… tín hiệu dẫn đường từ mặt đất đã lệch pha từ trước khi tôi cất cánh."

    "Tín hiệu dẫn đường từ mặt đất."
    play sfx2 static
    "Tim tôi đập mạnh hơn một nhịp. Những năm tháng ở bàn hiệu chuẩn ùa về không theo trình tự — tiếng rè rè trên bộ đàm, bảng thông số nhấp nháy đỏ, và bàn tay run rẩy của chính tôi khi cố giữ một tần số không chịu ổn định."

    t "Tôi không muốn bán. Tôi chỉ muốn ông xác nhận rằng nó… vẫn còn chỉ đúng. Rằng tôi không phải kẻ đã đẩy họ vào chỗ chết."
    "Tôi nhìn chiếc la bàn, rồi liếc sang đồng hồ thủy ngân của Mara ở góc bàn."
    "Lạ thay, khi hai vật mang dư chấn lệch pha cùng tồn tại trong một căn phòng nhỏ, không khí không hề nhiễu loạn thêm. Chúng như đang tự sắp xếp theo một trật tự ngầm — những mảnh ghép của cùng một bản vẽ bị xé nát."

    k "Tôi không thể nói dối anh về hướng của kim chỉ, Tarek. Nhưng tôi có thể ghi nhận trạng thái hiện tại của nó. Sửa và trả lại, tách lõi để lưu trữ, hoặc giải phóng."
    t "Nếu tôi giải phóng nó?"
    k "Thì tọa độ khắc ngầm sẽ mất dư chấn. Anh sẽ không còn nghe tiếng kim gõ xuống sàn nữa. Nhưng cũng đồng nghĩa với việc chấp nhận rằng anh không thể quay lại sửa một đường bay đã kết thúc."

    "Tarek siết chặt nắm tay. Anh nhìn chiếc la bàn, rồi bất chợt liếc qua khe hở giữa hai kệ gỗ phía sau tôi."
    show tarek at char_center, unstable
    t "Ông có từng thấy một người Wingman nào… không bao giờ hạ cánh được không, Kraft?"
    "Câu hỏi treo lơ lửng giữa hai chúng tôi như một sợi dây mảnh sắp đứt."
    play sound page
    "Tôi mở trang mới của sổ biên lai. Ở góc dưới bên phải, một vệt mực xanh nhạt đã tạo thành hình một chiếc cánh gãy — nét vẽ quen đến mức tôi không cần nhìn kỹ cũng biết ai đã đồ lại nó."

    menu:
        "“Có. Nhưng đến lúc họ nhận ra mình đã chạm đất, họ chẳng còn nhớ mình từng có đôi cánh.”":
            $ truth += 1
            k "Có."
            "Tôi trả lời, không dám ngước lên."
            k "Nhưng thường thì đến lúc họ nhận ra mình đã chạm đất, họ chẳng còn nhớ mình từng có đôi cánh."
            "Tarek không tranh cãi. Anh chỉ gật đầu một cái rất ngắn, như một người vừa nghe xác nhận điều mình đã biết từ lâu."
        "“Không. Về đi, Tarek. Trời trên kia vẫn còn chỗ cho anh.”":
            k "Không. Về đi, Tarek. Trời trên kia vẫn còn chỗ cho anh."
            t "Ông nói câu đó như người chưa từng nhìn lên trần nhà của chính mình."
            "Anh ta nói khẽ, không giận. Và tôi nhận ra mình không có câu nào để đáp lại."

    play sound pen
    $ ledger_add("tarek", "Lưu giữ tạm · chưa xác nhận hướng", "Kim chỉ thẳng xuống. Nắp sau khắc SEC-00 / VAULT-B / SHIFT-END.")
    hide tarek with leave_soft
    play sfx2 door
    "Anh ta để lại chiếc la bàn trên quầy rồi quay người bước về phía cửa sắt."
    "Khi cánh cửa khép lại, tiếng rít nhỏ quen thuộc vang lên — và ngay sau đó, chiếc la bàn cánh gãy rung lên một nhịp cuối cùng."
    play sound tick
    "Kim chỉ dừng hẳn, hướng thẳng vào chiếc chốt đồng khóa ngăn kéo chứa cuốn sổ biên lai của tôi."
    return


## -----------------------------------------------------------------------------
## Chương 5: Nửa mảnh linh hồn (Vespera)
## -----------------------------------------------------------------------------
label ch05:
    call chapter_card(5, "Nửa mảnh linh hồn", "Ngày 4 · Còn ba ngày", d=4)
    scene bg counter flicker
    $ mood("flicker")
    call chapter_card_out

    "Đến ngày thứ tư, cái lạnh dưới tầng hầm bắt đầu có mùi khác."
    "Không còn là mùi rêu ẩm hôm Mara bước vào, cũng chẳng phải luồng gió khô mang bụi đá như lúc Tarek đứng trước quầy."
    "Lần này là mùi ozon cháy dở — hăng, sắc và hơi ngọt, của một lõi ma lực vừa bị bẻ gãy quá nhanh."
    "Trên mặt bàn, đồng hồ của Mara và la bàn của Tarek nằm cách nhau đúng một gang tay. Ánh mờ từ rãnh thủy ngân và nhịp giật của kim la bàn đang khép thành hai đầu một đường thẳng vô hình, trỏ về chiếc chốt đồng của ngăn kéo dưới cùng."

    play sound door
    "Cánh cửa sắt không rít ngay khi mở. Nó khựng lại một nhịp, như bị thứ gì nặng hơn không khí đè lên bản lề, rồi mới bật ra một khe hẹp."
    "Tiếng gót giày dứt khoát vang trên nền đá. Không rụt rè, không dò dẫm."
    "Ngay khi người đó đi qua ngưỡng cửa, ánh đèn trên quầy sẫm lại, viền sáng quanh các lọ thủy tinh chuyển sang sắc tím bầm khó chịu."

    show vespera at char_center, enter_soft
    "Một Demonic Human. Trạc giữa hai mươi, dáng mảnh nhưng sắc sảo, từng đường nét như được mài bằng dao."
    "Làn da nhợt sáng tương phản với quầng tối mờ dưới mắt. Mái tóc đen tuyền thẳng dài. Cặp sừng cong màu than có vết khắc rạn mảnh, chiếc đuôi mảnh khẽ quẫy như một thói quen tự vệ."
    "Áo choàng đỏ bầm rách gấu khoác trên bộ đồ đen viền chỉ bạc, những chiếc nhẫn dẫn điện trên ngón tay. Đôi mắt đỏ sẫm khóa chặt vào tôi ngay từ giây đầu tiên."

    v "Kraft. Tôi không có thời gian nghe ông giảng về quy định lưu giữ."
    k "Vậy thì cô đi nhầm chỗ rồi. Còn ba ngày nữa tiệm đóng cửa. Tôi không nhận hàn gắn đồ dân dụng, càng không nhận che giấu tang vật."

    play sfx2 crystal
    "Vespera bước tới, đặt mạnh hai chiếc kẹp ống nghiệm lên mép quầy rồi mở lòng bàn tay."
    scene cg vespera_core with flash_violet
    "Trên tấm lót cao su là một lõi ma lực nứt đôi — khối tinh thể tím sẫm tách làm hai nửa không khớp hoàn toàn, cạnh vỡ nham nhở như vừa chịu một cú va đập từ bên trong."
    "Những tia sáng tím mảnh lóe dọc vết nứt, kéo theo tiếng rít rất nhỏ của không khí bị ion hóa."
    $ ledger_add("vespera", "Đang kiểm tra")

    scene bg counter flicker with dissolve
    show vespera at char_center
    v "Đây không phải tang vật. Tên tôi là Vespera. Người thu hồi di vật. Tôi cần ông hàn lại nó trước khi phiên điều trần của Hiệp hội đóng hồ sơ."
    "Qua lớp đồng cũ, lõi tinh thể không chỉ vỡ. Bên trong mặt cắt nửa bên trái, những đường dẫn năng lượng đang co giật như bị ép ngắt mạch."
    k "Hàn lại một lõi nứt đôi không làm nó hoạt động như cũ. Đặc biệt khi vết nứt đi thẳng qua buồng ổn định."
    v "Tôi không cần nó ổn định. Tôi cần nó khớp lại. Để chứng minh rằng đội chúng tôi không ai phản bội ai ở tầng hầm này."

    "Tim tôi khựng lại một nhịp. Vết sẹo trên má nhói lên, kéo theo một thoáng choáng váng như vừa bước hụt một bậc thang."
    "Tôi xoay kẹp cách điện, đưa mặt cắt nửa bên phải lại gần ngọn đèn phụ."
    "Dưới ánh sáng tập trung, một dãy ký hiệu siêu nhỏ hiện ra sâu trong lớp thủy tinh tím. Không phải mã đội thu hồi. Không phải dấu triện xưởng chế tạo vùng biên."
    "Đó là một chữ ký bảo trì — nét gạch chéo kép nối với vòng tròn nhỏ ở cuối. Nét khắc mà tôi đã tự tay đóng lên hàng trăm lõi ma lực suốt những năm làm kỹ thuật viên ở Ga Số 0."

    k "Cô lấy cái này ở đâu?"
    v "Trong đống đổ nát của ca trực cuối. Khi cổng không gian sập, nửa bên kia văng khỏi giá đỡ."
    v "Người ta nói kẻ chịu trách nhiệm hiệu chuẩn hôm đó đã bỏ mặc các kênh khóa an toàn để giữ lại một bản sao dữ liệu."

    play sfx2 error
    $ diag("ERR_SYNC: 59m -> 00m", "BUFFER_OVERFLOW: DUPLICATE_ECHO", "CORE_SIGNATURE: KRAFT_M_CALIBRATOR", "INTEGRITY: 50%", tone="red", sound=False)
    "Trên màn hình máy chẩn đoán, các dải sóng dư chấn lao vào nhau, chồng lên cảnh báo cũ vốn đã nằm lì ở đó từ ngày đầu."

    menu:
        "“Tôi không nhớ mình đã từng ký gửi lõi của đội cô.”":
            k "Chữ ký này… Tôi không nhớ mình đã từng ký gửi lõi của đội cô."
            v "Tất nhiên là ông không nhớ."
            "Cô ta cười nhạt, một nụ cười khô khốc không chạm tới đáy mắt."
        "“Nếu đó là chữ ký của tôi, tôi sẽ không chối.”":
            $ truth += 1
            k "Đó là chữ ký của tôi. Tôi sẽ không chối. Nhưng tôi không nhớ mình đã đặt nó xuống khi nào."
            v "Ít ra ông còn đủ can đảm nói nửa câu đầu."
            "Cô ta cười nhạt. Nhưng lần đầu tiên, đôi mắt đỏ sẫm ấy chớp một cái."

    v "Bởi vì nếu ông thừa nhận mình đã chỉnh sai tần số cổng hôm đó, ông sẽ phải trả lời tại sao chỉ có một mình ông còn sống sót để mở tiệm ở dưới này."
    $ diag_off()

    "Câu nói rơi xuống căn phòng như một lưỡi dao đặt lên cổ."
    "Tôi muốn phản bác — chỉ vào tờ lệnh niêm phong, vào dãy lọ thủy tinh, vào cuốn sổ đang nằm im trong ngăn kéo. Nhưng cổ họng khô khốc đến mức không thốt nổi một lời biện hộ trọn vẹn."
    scene black_soft with flash_violet
    play sfx2 alarm
    "Những mảnh ký ức lại ùa về: tiếng kim loại gào thét, luồng ánh sáng tím xé toạc hành lang, và một tiếng gọi tên tôi bị nuốt chửng bởi tiếng sập của vách đá."
    radio "Kraft! Khóa van phụ đi, đừng cố đồng bộ nữa!"
    stop sfx2 fadeout 1.0
    scene bg counter flicker with dissolve
    show vespera at char_center

    k "Ai là người cầm nửa còn lại?"
    v "Không ai cả."
    "Giọng cô ta chùng xuống chỉ trong tích tắc."
    v "Khi chúng tôi tìm thấy nó, người giữ lõi đã không còn nguyên vẹn để bàn giao. Chỉ có mảnh vỡ này còn giữ được… lời khai cuối cùng của anh ta."

    "Cô ta vươn tay định kéo lõi về phía mình. Tôi khẽ đặt lòng bàn tay lên mép tấm lót, ngăn lại."
    k "Nếu tôi hàn nó lại, dư chấn bên trong sẽ kích hoạt toàn bộ chuỗi ghi âm lỗi. Cô có thể nhìn thấy thứ cô không muốn nhìn."
    v "Tôi đã nhìn đủ rồi. Tôi chỉ muốn biết ai là kẻ đã cắt đứt đường lui."

    play sound page
    "Tôi rút cuốn sổ ra. Trang mới nhất vốn để trống giờ có thêm một dòng mực xanh đậm — không phải do tôi viết, cũng không phải nét chữ của Vespera."
    "Nó lặp lại đúng mã số của lõi tinh thể nứt đôi, kèm một ghi chú ngắn ngủn: Đã đối chiếu. Người ký nhận vắng mặt."
    k "Cô có tin rằng đồng đội của cô không phản bội không?"
    v "Tôi tin vào những gì tôi thấy. Và tôi thấy dấu tay của ông nằm ngay trên vết cắt."

    play sfx2 crystal
    "Khi chiếc kẹp đồng chạm vào rãnh nứt, một tia sáng tím lóe lên, hắt bóng hai chúng tôi kéo dài lên vòm gạch ẩm."
    "Trên mặt bàn, đồng hồ của Mara vẫn đứng ở phút năm mươi chín, la bàn của Tarek vẫn chỉ thẳng xuống sàn, còn lõi tinh thể khẽ rung như một nhịp tim đang cố tìm lại nửa kia của chính mình."
    k "Để nó lại đây. Tôi sẽ kiểm tra xem có tách được phần dư chấn mà không làm vỡ nốt nửa còn lại hay không. Nhưng cô phải quay lại trước ngày thứ bảy."
    $ ledger_add("vespera", "Lưu giữ · chờ tách dư chấn", "“Tôi thấy dấu tay của ông nằm ngay trên vết cắt.”")

    hide vespera with leave_soft
    play sfx2 door
    "Vespera gật đầu, chiếc đuôi mảnh siết nhẹ trước khi cô quay lưng bước ra. Tiếng gót giày xa dần, rồi cánh cửa khép lại bằng tiếng rít quen thuộc."
    "Tôi đứng một mình giữa tiếng ù đều của ống đồng. Khi chạm vào lõi ma lực, hơi ấm từ mặt cắt không hề tỏa ra."
    "Nó lạnh buốt — giống hệt cảm giác của chính bàn tay tôi khi chạm vào tờ lệnh phá dỡ ở đầu ca trực."
    return


## -----------------------------------------------------------------------------
## Chương 6: Lời từ chối của máy móc
## -----------------------------------------------------------------------------
label ch06:
    call chapter_card(6, "Lời từ chối của máy móc", "Ngày 4 · Đêm", d=4)
    scene bg counter flicker
    $ mood("flicker")
    call chapter_card_out

    "Sau khi Vespera rời đi, mùi ozon không chịu tan hết. Nó bám vào vải canvas của áo khoác, len vào kẽ mũi, trộn với hơi ẩm thành một vị chát như vừa cắn phải đầu dây đồng trần."
    "Trên mặt bàn, ba kỷ vật nằm thành một tam giác lệch: đồng hồ của Mara ở góc trái, la bàn của Tarek ở mép trong, lõi nứt đôi của Vespera ngay trước tầm mắt."
    "Ở giữa chúng, cuốn sổ vẫn mở dở ở trang có dòng ghi chú: Đã đối chiếu. Người ký nhận vắng mặt."
    k "Nếu ba thứ này là ngẫu nhiên, thì luật xác suất của Furedia chắc đã sập tiệm từ lâu."

    "Tôi không có thói quen đổ lỗi cho máy móc. Ba thập kỷ làm kỹ thuật viên hiệu chuẩn dạy tôi một quy tắc tối giản: thiết bị hiếm khi nói dối; chỉ kẻ đọc thông số mới tự bịa ra lời bào chữa."
    play sound powerup
    "Thế nhưng ngay khi tôi xoay núm đồng để khởi động chu trình ghi nhận dư chấn của lõi nứt đôi, chiếc máy chẩn đoán phát ra một tiếng tạch khô khốc — rồi im bặt."
    play sfx2 error
    $ diag("WRITE_DENIED: MEMORY_FULL", "BUFFER_OVERFLOW: DUPLICATE_ECHO", "LOCK_SOURCE: KRAFT_M_CALIBRATOR", tone="red", sound=False)
    "Không tiếng quạt gió. Không đèn báo nguồn phụ. Chỉ có màn hình kính nhỏ nhấp nháy, đều đặn như nhịp tim của một người đang hấp hối."
    k "Đầy bộ nhớ?"

    "Tôi mở bảng điều khiển phụ bằng tua-vít đồng, rút thanh lưu trữ từ tính ra kiểm tra. Dung lượng trống vẫn còn hơn phân nửa. Các rãnh đồng sạch sẽ, không vết oxy hóa."
    play sound beep
    "Khi tôi cắm lại và ép lệnh ghi cưỡng bức, cỗ máy chỉ đẩy thanh lưu trữ bật ra đúng nửa chừng, kèm một tiếng bíp ngắn, sắc như dao cắt ngang dây cước."
    $ diag("ERR_SYNC: 59m -> 00m", "CANNOT_APPEND_NEW_RECORD", "EXISTING_SNAPSHOT_ACTIVE: SHIFT_FINAL", tone="red")
    k "Bản sao…"
    "Cụm từ đã ám ảnh tôi từ ngày đầu tiên."

    $ diag_off()
    scene cg diag_full with slow_dissolve
    "Nếu bộ nhớ báo đầy vì một bản sao, thì bản sao đó phải nằm ở đâu đó trong các phân vùng ẩn — hoặc trong chính những tệp nhật ký tôi chưa từng dọn sau ca trực cuối."
    "Tôi nối cáp đồng thẳng từ máy chính sang cổng đọc dữ liệu sâu. Các dải sóng ban đầu rời rạc, méo mó như vết nứt trên mặt kính; chỉ vài giây sau, chúng tự xếp chồng lên nhau theo từng lớp."
    "Không có tên Mara. Không có tọa độ của Tarek. Không có mã đội thu hồi mà Vespera nhắc tới."
    "Từng khối dữ liệu đều mang cùng một nhãn định danh."
    "KRAFT_M // ECHO_01. KRAFT_M // ECHO_02. KRAFT_M // ECHO_03… kéo dài tới con số không thể cuộn thêm."
    "Vết sẹo trên má giật lên đau nhói. Tôi buông núm hiệu chỉnh, lùi ghế lại nửa bước như vừa chạm phải dòng điện rò."
    k "Không thể nào. Tôi là người vận hành máy này. Nếu có ai lưu bản sao ca trực cuối, thì phải có nhật ký bàn giao."

    scene bg counter flicker with dissolve
    "Tôi rút xấp công văn cũ của Hiệp hội ra đối chiếu. Tờ lệnh niêm phong bảy ngày vẫn nằm trên cùng."
    play sfx2 glitch
    "Khi tôi đặt nó cạnh màn hình máy chẩn đoán, dòng chữ Hiệu lực: 7 ngày nhòe đi trong tích tắc, để lộ một lớp chữ chìm màu xanh lam trùng khớp với thông báo lỗi."
    $ diag("DUPLICATE_ECHO_DETECTED: 100%", "REASON: SUBJECT_REFUSES_TERMINATION", sound=False)
    "Tôi bật cười — một tiếng cười khô, không chút nhẹ nhõm."
    k "Chủ thể từ chối kết thúc à? Cỗ máy này học thói mỉa mai từ bao giờ thế?"
    $ ledger_add("notice", "Nghi vấn · lớp chữ chìm xanh lam", "Dưới dòng “Hiệu lực: 7 ngày” là một thông báo lỗi: SUBJECT_REFUSES_TERMINATION.")
    $ diag_off()

    "Tôi thử chạy lệnh xóa bộ đệm. Theo quy trình bảo trì, chỉ cần giữ chốt xả từ trong năm giây, toàn bộ dư chấn tạm thời sẽ được đưa về trạng thái trung hòa."
    "Tôi ấn giữ chốt đồng. Ngón tay tê buốt vì lực phản hồi ngược, nhưng đèn xả không sáng."
    play sound clock_stall
    "Thay vào đó, đồng hồ thủy ngân của Mara rung lên, cột thủy ngân nhích nửa milimet rồi lại kẹt cứng ở năm mươi chín."
    play sfx2 crystal
    "Cùng lúc, kim la bàn gõ thêm một cái vào đáy kính, còn vết nứt trên lõi của Vespera lóe lên một tia tím nhạt như đang trả lời."
    "Ba món đồ. Ba mảnh lệch pha. Ở trung tâm của chúng, chiếc máy chẩn đoán đang cố nói với tôi rằng căn phòng này không còn chỗ cho một biên lai mới nào nữa."
    "Mọi chỗ trống đã bị lấp đầy bởi những lần tôi cố giữ lại cùng một khoảnh khắc."

    scene bg shelf flicker with slow_dissolve
    "Tôi đi vòng ra sau quầy, rà tay dọc dãy kệ gỗ. Khi lật tròng kính đọc dư chấn xuống để soi một chiếc lọ ở góc khuất, tôi sững người."
    "Nhãn dán không ghi mã cổng hay tên nguyên tố. Chỉ một dòng viết tay nhỏ xíu, mực đã phai nhưng đủ rõ để nhận ra độ nghiêng quen thuộc của tôi."
    "Bản dự phòng #12 — Không ghi đè."
    play sound clank
    "Tôi vội kiểm tra hai lọ bên cạnh. Cũng vậy. Bản dự phòng #04. Bản dự phòng #19."
    "Hàng chục lọ thủy tinh mà tôi vẫn tin là mẫu vật thu thập qua nhiều năm thực ra chỉ chứa những đoạn dư chấn lặp lại của cùng một ca trực."
    "Cùng một tiếng còi báo động. Cùng một luồng áp suất vỡ tung. Cùng một cái tên bị kẹt giữa hai ngưỡng cửa."
    $ ledger_add("backups", "Không ghi đè", "Các nhãn đều do chính tay Kraft viết.")
    k_think "Mình đã… tự khóa mình ở đây."
    "Âm thanh ấy dội lại từ vòm gạch nghe xa lạ như tiếng của một người khác."

    scene bg counter flicker with slow_dissolve
    "Tôi quay lại bàn, mở sổ. Trang cuối vẫn nằm im ở dòng ĐỪNG XÓA NÓ."
    "Lần này tôi không cố gạch bỏ hay viết thêm gì. Tôi chỉ đặt lòng bàn tay lên mép giấy, cảm nhận độ nhám khô khốc của sợi cellulose và hơi lạnh thấm ngược từ mặt bàn gỗ sồi."
    "Tiếng ống đồng trên trần không còn ù đều như đầu ca trực. Nó là một nhịp trầm nặng, kéo dài như tiếng thở dài của một cỗ máy đã kiệt sức vì phải gánh quá nhiều bản sao của cùng một quá khứ."
    play sound powerdown
    $ diag("-", sound=False)
    "Máy chẩn đoán nhấp nháy lần cuối rồi tắt phần hiển thị phụ, chỉ chừa lại một dấu gạch ngang nhạt nhòa trên nền kính tối."
    "Nếu cỗ máy từ chối lưu thêm bất kỳ file nào, thì vị khách tiếp theo bước qua cánh cửa sắt kia — dù là ai, mang tới thứ gì — cũng sẽ không còn được ghi tên vào sổ của tôi nữa."
    $ diag_off()
    return
