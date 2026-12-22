## =============================================================================
##  Chương 1 – 3
## =============================================================================

## -----------------------------------------------------------------------------
## Chương 1: Thông báo phá dỡ
## -----------------------------------------------------------------------------
label ch01:
    call chapter_card(1, "Thông báo phá dỡ", "Ngày 1 · Lệnh niêm phong có hiệu lực", d=1)
    scene bg counter
    $ mood("calm")
    call chapter_card_out

    "Tờ công văn nằm trên mặt bàn gỗ sồi đã ngả màu vì dầu máy."
    "Nhưng thứ khiến tôi bận tâm không phải con dấu đỏ sẫm của Hiệp hội, mà là cách mép giấy cong lên — như đang cố tránh hơi ẩm bốc lên từ sàn đá."

    $ paper("LỆNH NIÊM PHONG & GIẢI TỎA — KHU VỰC NGẦM SỐ 0", "Hiệu lực: 7 ngày.", "Mọi tài sản ký gửi phải được phân loại và bàn giao cho đội thu hồi trước khi hết hạn.")
    $ ledger_add("notice", "Đang hiệu lực · còn 7 ngày")

    "Tôi chạm đầu ngón trỏ vào dòng chữ ấy, cảm nhận lớp mực khô cứng dưới da."
    "Tay tôi không run. Ở tuổi này, nếu còn run vì mấy tờ giấy hành chính thì tôi đã chẳng trụ được dưới tầng hầm này suốt bao nhiêu năm hiệu chuẩn di vật."
    "Chỉ là khi nhìn vào cái mốc bảy ngày, tôi chợt nhận ra mình đã quên mất lần cuối bước lên cầu thang dẫn ra mặt đất là khi nào."
    "Không hẳn là quên. Chỉ là chẳng có lý do gì để đi."
    "Trên kia có tiếng còi tàu, tiếng rao hàng, tiếng gió lùa qua các khe bê tông. Dưới này chỉ có đèn treo, ống đồng, và những món đồ mà người ta không dám mang về nhà."
    $ paper_off()

    "Tôi là Kraft."
    "Nếu ai bắt tôi tự giới thiệu cho gọn, tôi sẽ nói mình là một kỹ thuật viên đã qua thời làm thực địa, giờ mở một tiệm cầm đồ nhỏ kẹp giữa tuyến dân cư cũ và hành lang dẫn vào các cổng Dungeon của Ga Trung Chuyển Số 0."
    "Nghe thì oai. Thực tế, phần lớn công việc của tôi là lau chùi lõi ma lực rỉ sét, ghi lại những lời nhắn dang dở của các đội thám hiểm, và trả lời những câu hỏi mà chính người hỏi cũng không muốn nghe đáp án."

    scene bg shelf with slow_dissolve
    "Tôi lật tròng phải của chiếc kính đọc dư chấn gọng đồng lên, liếc qua dãy kệ cao phía sau quầy."
    "Hàng trăm lọ thủy tinh chứa mẫu dư chấn xếp ngay ngắn như một nghĩa địa thu nhỏ của công nghệ."
    "Mỗi lọ một nhãn dán nét chữ mảnh: mã cổng, độ lệch pha, hoặc chỉ một chữ cái viết tắt. Có lọ đã đục ngầu từ lâu, nhưng vẫn giữ một vệt sáng rất khẽ mỗi khi hệ thống thông gió tầng trên rung lên."
    "Ở Furedia, người ta gọi thời đại này là sự giao thoa hoàn hảo giữa ma lực và công nghệ siêu việt. Nghe rất kêu trên các bản tin phát thanh."
    "Còn ở tầng hầm này, sự giao thoa ấy có mùi dầu bảo dưỡng cháy dở, mùi đồng oxy hóa, và những vết nứt nhỏ chạy dọc vòm gạch."
    "Cổng không gian phía kia hành lang không bao giờ im lặng hẳn. Nó thở bằng những nhịp áp suất thấp, dội qua lớp vữa cũ thành tiếng ù đều đều mà tai tôi đã quen từ trước khi có những nếp nhăn quanh mắt."

    scene bg counter with slow_dissolve
    "Tôi kéo cuốn sổ biên lai bìa da sẫm lại gần. Bìa sờn ở các góc, gáy nứt nhẹ theo thói quen gập mở suốt nhiều năm."
    "Cây bút đo từ tính nằm gác chéo trên trang đầu, đầu ngòi hơi ngả màu xanh chì."
    "Tôi chưa mở sổ ngay. Tôi thích khoảng lặng trước một ca kiểm kê — cái cảm giác mọi thứ vẫn còn nằm đúng chỗ, chưa bị gắn thêm một cái tên hay một khoản nợ nào mới."

    play sfx2 beep
    "Nhưng tiếng tạch rất khẽ từ máy chẩn đoán ma lực ở góc bàn khiến tôi phải ngẩng lên."
    $ diag("ERR_SYNC: 59m -> 00m", "BUFFER_OVERFLOW: DUPLICATE_ECHO")
    if persistent.loops:
        $ diag("ERR_SYNC: 59m -> 00m", "BUFFER_OVERFLOW: DUPLICATE_ECHO", "ECHO_COUNT: %d" % (34 + persistent.loops), sound=False)
        "Có một dòng thứ ba tôi không nhớ đã từng thấy. Hoặc là tôi nhớ, nhưng không muốn nhớ."

    k "Lại kẹt ở phút thứ năm mươi chín."

    "Tôi xoay nhẹ núm hiệu chỉnh bằng đồng. Không có tiếng rít của mạch quá tải, chẳng có mùi khét thường thấy khi thiết bị sắp hỏng."
    "Chỉ là con số dừng lại ở mốc cuối cùng, rồi tự động cuộn ngược về một đoạn dữ liệu cũ hơn."
    "Tôi gõ nhẹ vào mặt kính. Vết sẹo mảnh dọc má trái — di tích một mảnh thủy tinh ma lực vỡ ngược từ thời còn làm ở trạm trung chuyển — khẽ giật khi hơi lạnh từ khe thông gió tràn xuống."
    $ diag_off()

    "Tôi đứng dậy, bước chậm dọc dãy tủ phụ, kiểm tra từng khóa cài trên các hộp linh kiện."
    play sound clank
    "Hộp số 14. Hộp số 19. Hộp số 27. Tất cả nguyên vẹn. Không dấu cạy mở, không ai ghé qua từ ca trước."
    "Quay lại quầy, tôi mở cuốn sổ biên lai."

    play sound page
    "Trang trống cuối cùng vẫn trống, như tôi dự đoán."
    "Nhưng khi lật ngược lại một trang — rồi thêm một trang nữa — tôi khựng lại."
    "Mực xanh đậm trên giấy không phải loại tôi thường dùng để ghi mã cổng. Nó đậm hơn, đều hơn, có độ nghiêng sang phải rất đặc trưng mà chỉ người cầm bút đo từ tính suốt ba thập kỷ mới tạo ra được."

    $ paper("BIÊN LAI KÝ GỬI", "Ngày nhận: Ca trực cuối.", "Người gửi: Chưa xác nhận.", "Ghi chú: Không hoàn trả.")
    "Tôi nhíu mày, vuốt nhẹ lên mặt giấy. Không có mùi mực mới. Không có độ nhám của sợi giấy vừa bị tì mạnh."
    "Như thể dòng chữ ấy đã nằm đó từ lâu, chỉ chờ đến hôm nay — đúng ngày tờ lệnh niêm phong xuất hiện — mới chịu hiện ra trước mắt tôi."
    $ paper_off()

    k "Đồ cũ lúc nào cũng biết cách làm phiền."

    "Càng lật về phía trước, các biên lai càng ít thông tin: chỉ có số hiệu lõi, ký hiệu hệ nguyên tố, và những ô trống dành cho chữ ký chưa bao giờ được đặt xuống."
    "Vài trang có vết cháy xém li ti ở mép, như từng bị hơ qua luồng nhiệt ngắn của một cổng sụp đổ."
    "Tôi nhớ mang máng mình từng nhận những món đồ như thế. Nhưng khi cố gọi tên từng khuôn mặt gắn với từng mã số, trí nhớ lại trơn tuột như chạm vào mặt kính phủ dầu."

    "Phía trên trần, ngoài lớp lưới sắt chắn bụi, một vệt sáng vàng nhạt lướt qua."
    "Không phải đèn của nhân viên bảo trì — khu ngầm này đã hết lịch kiểm tra định kỳ từ lâu. Vệt sáng kéo dài chưa đầy hai giây rồi tắt hẳn, để lại một khoảng tối dày hơn trước."

    play sound clock_stall
    "Tôi nhìn lên chiếc đồng hồ treo tường đối diện quầy. Kim phút nằm im ở vạch năm mươi chín."
    "Kim giây không giật, cũng không đứng hẳn kiểu hết pin. Nó chỉ rung khẽ một nhịp rồi thôi — như đang chờ một tín hiệu xác nhận từ phía bên kia bức tường."

    "Nếu đây thực sự là bảy ngày cuối cùng của Ga Số 0, tôi nên bắt đầu phân loại những gì cần giữ và những gì phải giao cho đội thu hồi."
    "Có những kỷ vật không thể để vào thùng chung — chúng mang dư chấn quá nặng, đủ làm méo trường từ của cả một toa tàu nếu vận chuyển ẩu."
    "Nhưng trước khi đóng nắp chiếc hộp đầu tiên, tôi cần biết vì sao máy chẩn đoán lại báo tràn bộ nhớ bằng chính dữ liệu của tiệm."

    play sound clank
    "Tôi đóng sổ, đặt nó vào ngăn kéo dưới cùng — nơi luôn khóa bằng chốt đồng."
    "Bảy ngày. Nghe thì dài với một kẻ đang chờ dọn đi. Nhưng với người đã quen đếm thời gian bằng những phút chưa kịp sang trang, nó chẳng khác gì một nhịp thở kéo dài."
    "Bên ngoài cánh cửa sắt dẫn lên cầu thang, không có tiếng bước chân nào vọng xuống."
    "Chỉ có tiếng ống đồng rung lên thêm một lần, trầm và đều, như thể tầng hầm đang tự nhắc mình rằng nó vẫn còn chỗ đứng — ít nhất là cho tới khi tiếng chuông giờ không không thực sự vang lên."
    return


## -----------------------------------------------------------------------------
## Chương 2: Tiếng thủy ngân (Mara)
## -----------------------------------------------------------------------------
label ch02:
    call chapter_card(2, "Tiếng thủy ngân", "Ngày 2 · Còn sáu ngày", d=2)
    scene bg counter
    $ mood("calm")
    call chapter_card_out

    "Cánh cửa sắt của tầng hầm có một thói quen khó chịu: nó không bao giờ kêu ở bản lề khi mở ra, mà chỉ rít lên rất nhỏ đúng khoảnh khắc người ta buông tay để nó tự khép lại."
    play sfx2 drip
    "Bởi vậy, tôi nghe thấy tiếng nước nhỏ xuống sàn đá trước cả khi nhận ra có khách bước vào."
    "Lách tách. Đều đặn, nặng, mang theo mùi mặn nhạt của đường ống ngầm lâu ngày không súc rửa."
    "Tôi không ngẩng lên ngay. Tôi thích quan sát bóng của người bước vào trước khi nhìn thẳng vào mặt họ — thói quen thời làm kỹ thuật viên, khi một chiếc bóng đổ sai góc có thể báo trước một lõi ma lực đang rò rỉ."
    "Chiếc bóng dừng trước quầy. Không cao, nhưng bờ vai rộng và thẳng, như một người đã quen giữ thăng bằng trên những bề mặt trơn trượt."

    m "Ông có nhận sửa đồ không chạy nữa không?"

    show mara at char_center, enter_soft
    "Tôi lật tròng kính đọc dư chấn lên, ngẩng đầu nhìn cô ta."
    "Một Seaman. Trạc cuối hai mươi hoặc đầu ba mươi, nhưng đôi mắt sáng lạnh và ít chớp khiến tôi khó đoán chính xác."
    "Làn da xám xanh đặc trưng của những người sống ở các tuyến vận tải ngầm thiếu nắng. Mái tóc xanh xám búi gọn, đôi vây tai mỏng khẽ phồng lên mỗi khi cô ta hít sâu."
    "Áo khoác xanh rêu nhiều túi hộp, quần cargo rút ống gọn gàng, găng tay hở ngón để thao tác van. Cổ tay đeo một vòng dây bện nút thủy thủ — loại nút chỉ được thắt khi người ta thực sự muốn giữ chặt thứ gì đó dưới áp suất nước lớn."

    k "Tôi chỉ nhận ký gửi, hiệu chuẩn hoặc tách lõi. Nếu cô muốn tiệm sửa đồ dân dụng, phải đi ngược lên hai tầng."
    m "Tôi không cần người sửa đồ dân dụng. Người ta bảo ở Ga Số 0 có một ông già vẫn giữ máy đọc dư chấn đời cũ."
    "Tôi không phản đối cách gọi đó. Chiếc máy ở góc bàn tôi cũ đến mức Hiệp hội đã thôi cấp linh kiện thay thế từ nhiều năm trước."
    k "Còn tùy xem cô mang thứ gì tới."

    "Không nói thêm, cô ta đặt cả hai bàn tay lên mặt bàn, rồi mở lòng bàn tay phải."

    scene cg mara_clock with slow_dissolve
    $ mood("calm", ambient=False)
    "Một chiếc đồng hồ thủy ngân nằm gọn trong đó."
    "Lớn hơn đồng hồ bỏ túi thông thường, vỏ hợp kim đồng xỉn màu, mặt kính dày và hơi cong để chịu áp suất. Không có kim cơ khí — chỉ một rãnh vòng tròn kín chứa thủy ngân lỏng, chia vạch bằng những chấm khắc mảnh."
    "Toàn bộ cột thủy ngân nằm bất động ngay sát vạch năm mươi chín phút. Không chảy, không tách hạt, dù chiếc đồng hồ đang nằm nghiêng."
    "Qua lớp thấu kính đồng, mặt đồng hồ không phát ra ánh xanh lạnh của một thiết bị thủy nguyên tố hỏng mạch. Thay vào đó, một vầng sương xám rất mỏng quẩn quanh rãnh thủy ngân, co giãn theo một nhịp kỳ lạ."
    $ ledger_add("mara", "Đang kiểm tra")

    scene bg counter with dissolve
    show mara at char_center
    k "Nó ngừng chạy bao lâu rồi?"
    m "Từ chuyến tàu ngầm cuối cùng trước khi tuyến này bị cắt. Tên tôi là Mara. Thợ lặn vận tải tuyến bến cũ."
    "Tôi gật đầu, không vội hỏi ai đã gửi nó cho cô. Trong nghề này, chẳng ai mang một chiếc đồng hồ dừng giờ xuống tầng hầm chỉ để xem nó còn chạy được không."

    menu:
        "Nói thật: nó không hỏng, nó đang giữ một đoạn dư chấn.":
            $ truth += 1
            $ promise["mara"] = "truth"
            k "Nó không bị hỏng cơ khí. Cũng không bị cạn áp suất. Nó đang giữ một thứ gì đó."
            m "Vậy sao nó không chịu qua vạch?"
        "Trấn an cô ta: để tôi xem có sửa được không.":
            $ promise["mara"] = "fix"
            k "Để tôi xem. Đồ thủy nguyên tố thường chỉ kẹt vì cặn. Lau rãnh, chỉnh lại áp là chạy."
            m "Tôi đã lau rồi. Ba lần. Nó vẫn không chịu qua vạch."

    play sound tick
    "Tôi cầm lấy chiếc đồng hồ. Vỏ đồng lạnh ngắt — cái lạnh thấm sâu vào đầu ngón tay chứ không chỉ là hơi ẩm từ người cô ta truyền sang."
    "Khi tôi nghiêng nhẹ cổ tay, một âm thanh rất khẽ vọng ra từ bên trong lớp kính dày."
    "Không phải tiếng bánh răng kẹt. Cũng chẳng phải tiếng kim loại va nhau."
    "Đó là một tiếng rì rì đều đặn, hơi ngắt quãng ở cuối mỗi nhịp — giống hệt tiếng thở dồn dập của một người đang cố nín lại dưới mặt nước."
    "Vết sẹo trên má tôi khẽ giật. Tôi đặt chiếc đồng hồ xuống tấm lót cao su, đẩy nó trượt về phía máy chẩn đoán."

    k "Nó đang giữ một đoạn dư chấn. Thứ gì đó đủ nặng để khóa cả dòng chảy của thủy ngân."
    m "Tôi cần ông sửa cho nó chạy lại. Tôi phải đúng giờ."
    k "Đúng giờ cho việc gì?"
    "Cô ta im lặng vài giây. Ánh đèn treo hắt xuống vệt nước rất mỏng quanh gấu áo khoác, phản chiếu một vệt vàng đục."
    m "Đón một người ở bến tàu ngầm."
    k "Tuyến bến cũ đã đóng cửa rồi, Mara. Cô biết điều đó rõ hơn tôi."
    m "Nó chỉ bị tạm ngưng."
    "Cô ta đáp ngay, nhanh đến mức nghe như đã lặp lại câu ấy hàng trăm lần với chính mình."
    m "Khi đồng hồ chạy tiếp, chuyến tàu đó sẽ cập bến. Ông chỉ cần mở khóa cái vạch năm mươi chín ra là được."

    "Tôi nhìn cô ta qua tròng kính đồng. Trong khoảnh khắc ngắn ngủi, tôi thấy một sự quen thuộc đến rợn người."
    "Không phải vì tôi nhớ tên Mara, mà vì cái cách cô ta bám víu vào một mốc thời gian chết."
    "Tôi đã thấy ánh mắt đó ở rất nhiều người bước vào tiệm. Và có lẽ… cả ở chính mình trong gương, mỗi lần quay lưng lại với tờ lệnh phá dỡ."

    play sound powerup
    "Tôi nhấn nút khởi động. Cỗ máy ù lên một tiếng trầm, rồi tạch đều. Những sợi dẫn bằng đồng vươn ra, chạm nhẹ vào vỏ đồng hồ thủy ngân."
    $ diag("ERR_SYNC: 59m -> 00m", "BUFFER_OVERFLOW: DUPLICATE_ECHO")
    "Các dải sóng dư chấn chạy ngang màn hình, đứt gãy rồi chồng lấn lên nhau. Và lần này, ngay dưới dòng cảnh báo quen thuộc, một dãy ký tự phụ lóe lên chưa đầy một giây."
    $ diag("ERR_SYNC: 59m -> 00m", "BUFFER_OVERFLOW: DUPLICATE_ECHO", "TIMESTAMP_MATCH: LAST_SHIFT", sound=False)
    play sfx2 glitch
    "Trùng khớp mốc thời gian: Ca trực cuối."
    k "Cái này không thể là trùng hợp được."
    $ diag_off()

    show mara at char_center, unstable
    m "Ông thấy gì?"
    "Mùi ẩm lạnh của tầng ngầm tỏa ra từ vai áo cô ta mạnh hơn một chút."
    "Trong đầu tôi, tiếng thở dồn dập bên trong chiếc đồng hồ dường như đang đồng bộ với tiếng ống đồng rung trên trần."
    play sound clock_stall
    "Tôi nhìn lên đồng hồ treo tường: kim phút vẫn đứng ở vạch năm mươi chín. Tôi nhìn xuống mặt kính trên tay: giọt thủy ngân kẹt ở đúng vị trí đó."
    "Hai cái đồng hồ, hai cơ chế khác nhau. Một treo trên tường Ga Số 0, một đến từ bến tàu ngầm của một Seaman xa lạ. Cùng dừng ở một phút."

    k "Để tôi hỏi cô một câu. Người cô cần đón ở bến tàu ngầm… cô có nhớ rõ họ mặc gì lần cuối cô thấy họ không?"
    "Đồng tử của Mara khẽ co lại. Đôi vây tai rung lên một nhịp gần như không thể nhận ra."
    m "Tôi… tôi không nhớ rõ màu áo. Chỉ nhớ là tôi đã đến trễ một phút."
    "Câu trả lời rơi xuống khoảng không tĩnh lặng của tầng hầm, nặng nề như một viên chì."
    "Trễ một phút."

    play sound page
    "Tôi rút cuốn sổ biên lai từ ngăn kéo dưới cùng. Khi mở trang trống kế tiếp, một cảm giác lạnh chạy dọc sống lưng: ở mép trên, những vệt mực xanh đậm không biết từ bao giờ đã tự hiện ra một dòng số hiệu mờ nhạt — giống hệt cái mã vừa thấy trên màn hình."

    k "Mara. Tôi có thể tách lõi dư chấn này ra để lưu giữ, hoặc giải phóng nó để thủy ngân chảy tiếp."
    k "Nhưng cô phải hiểu: nếu tôi giải phóng nó, cô sẽ không còn nghe thấy tiếng thở đó nữa. Cũng sẽ không còn mốc năm mươi chín phút nào để chờ đợi."
    "Cô ta nhìn chằm chằm vào chiếc đồng hồ, tay phải khẽ chạm vào vòng dây bện nút thủy thủ."
    m "Còn nếu ông lưu giữ nó?"
    k "Thì nó sẽ nằm ở đây, trên kệ kia. Mãi mãi ở đúng khoảnh khắc trước khi người đó rời đi. Không ai đi tiếp được, kể cả cô."

    "Mara đứng yên rất lâu. Trong sự im lặng ấy, tiếng nước nhỏ xuống sàn đá bỗng ngừng bặt."
    "Tôi không để ý rằng áo khoác cô ta thực ra chưa từng ướt đến mức nhỏ nước. Những giọt lúc nãy rơi từ đâu? Trên nền đá chỉ còn một vệt loang sẫm màu đang từ từ khô lại."
    m "Để lại đây đi. Tôi cần… thêm một ngày nữa để nghĩ xem mình có nên đón họ không."

    play sound pen
    "Tôi không ép. Cầm bút đo từ tính, tôi ghi: Mara. Vật gửi: Đồng hồ thủy ngân. Tình trạng: Chờ xác nhận."
    $ ledger_add("mara", "Chờ xác nhận", "Chủ đồ: “Tôi cần thêm một ngày nữa để nghĩ xem mình có nên đón họ không.”")
    "Khi xé tờ biên lai đưa qua quầy, đầu ngón tay tôi khẽ chạm vào ngón tay lạnh ngắt của cô ta. Cô gấp gọn tờ giấy làm tư, nhét vào túi áo."

    if promise.get("mara") == "fix":
        k "Tôi sẽ thử. Nhưng đừng hy vọng quá nhiều vào một chiếc đồng hồ."
        m "Tôi không hy vọng vào đồng hồ. Tôi hy vọng vào chuyến tàu."
    else:
        m "Ông là người đầu tiên không bảo tôi rằng nó chỉ bị kẹt cặn."

    hide mara with leave_soft
    k "Tiệm sắp đóng cửa trong sáu ngày nữa. Đừng quay lại quá muộn."
    play sfx2 door
    "Cô ta không quay đầu, chỉ khẽ giơ tay như một lời chào. Cánh cửa sắt nuốt bóng dáng cô vào hành lang tối, rồi khép lại bằng một tiếng rít rất nhỏ."
    "Tôi đứng nhìn cánh cửa một lúc lâu, chờ tiếng bước chân vang lên trên các bậc thang dẫn ra khỏi tầng hầm."
    "Nhưng tuyệt nhiên không có âm thanh nào cả."
    play sound drip
    "Chỉ có ánh đèn treo khẽ rung một nhịp. Và trong chiếc lọ thủy tinh trống tôi vừa đặt cạnh máy chẩn đoán, một giọt thủy ngân nhỏ không hiểu từ đâu đã đọng lại nơi đáy kính."
    return


## -----------------------------------------------------------------------------
## Chương 3: Hóa đơn không người ký
## -----------------------------------------------------------------------------
label ch03:
    call chapter_card(3, "Hóa đơn không người ký", "Ngày 2 · Đêm", d=2)
    scene bg counter flicker
    $ mood("flicker")
    call chapter_card_out

    "Sau khi Mara khuất sau cánh cửa sắt, tầng hầm trở lại với thứ im lặng đặc quánh chỉ có tiếng ống đồng rung ở tần số thấp."
    "Tôi không đặt chiếc đồng hồ thủy ngân lên kệ ngay. Tôi đẩy nó về góc xa của bàn hiệu chuẩn, nơi ánh đèn hắt tới yếu nhất, rồi kéo cuốn sổ biên lai ra giữa tầm mắt."
    "Vệt nước Mara để lại vẫn chưa khô hẳn, nhưng nó không lan ra như nước ngầm rò từ vách. Nó co cụm thành một đường viền mờ, mỏng như sương đọng trên cửa kính tàu điện vào đêm muộn."
    "Tôi xoa hai đầu ngón tay. Chỉ có cảm giác rít của bụi gạch khô. Không có độ trơn của bùn hay dầu thủy lực."
    k "Lại thêm một ca tự lừa mình."

    "Trong nghề hiệu chuẩn di vật ở Furedia, người ta có hàng trăm cách trốn tránh thực tại."
    "Có kẻ dùng bộ khuếch đại ma lực để giữ một ngọn lửa không bao giờ tắt trong lồng kính. Có kẻ cất mảnh áo cháy xém của đồng đội trong hộp chân không."
    "Và có những người như Mara, mang theo một cột thủy ngân đứng yên để tin rằng chuyến tàu cuối chưa từng rời bến."
    "Tôi không có quyền phán xét họ. Một tiệm cầm đồ dưới hầm không phải tòa án, cũng chẳng phải nhà thờ."

    play sound page
    "Thế nhưng, khi lật tới những trang giữa cuốn sổ, tôi bắt đầu thấy cái lạnh không còn xuất phát từ sàn đá nữa."
    "Trang ba mươi tám. Rồi trang ba mươi chín."
    $ paper("BIÊN LAI · TRANG 39", "Vật gửi: Biên chế #09 — Đã tiếp nhận toàn bộ dư chấn.")
    "Dưới mục Vật gửi, không có đồng hồ thủy ngân hay lõi ma lực nào. Chỉ một dòng ngắn gọn."
    "Qua thấu kính đồng, những nét mực không còn nằm phẳng trên sợi giấy. Chúng nổi lên như những đường gân đồng mảnh, hơi rung theo nhịp thở của tôi."
    k "Đội nào?"
    "Tôi hỏi khẽ, dù biết rõ chẳng ai trong căn phòng này đủ tư cách trả lời."
    $ paper_off()

    "Tôi lật tiếp về phía sau, qua phần biên lai của Mara vừa xé lúc nãy — và khựng lại."
    "Tờ giấy tôi vừa xé vẫn nằm nguyên trong sổ, chưa hề bị tách khỏi gáy. Không vết răng cưa. Không khoảng hở."
    "Chỉ có một đường gấp mờ theo chiều dọc, như thể ai đó đã xé nó ra ở một dòng thời gian khác, rồi khâu lại bằng chính sự chần chừ của tôi."

    "Đầu ngòi bút đo từ tính khẽ rung, phát ra tiếng lách tách nhỏ như kim giây cố vượt vạch năm mươi chín. Tôi thử chạm ngòi vào ô Người gửi."
    $ diag("LEDGER_AUDIT: 34 ENTRIES FOUND", "AUTHOR_MATCH: KRAFT_M_CALIBRATOR", "RECIPIENT_STATUS: UNRESOLVED")
    "Không dòng điện cảm ứng nào chạy qua. Nhưng chiếc máy chẩn đoán ở góc phải bỗng sáng lên một vệt xanh lam nhạt."
    "Tôi thở dài, chống hai khuỷu tay lên mặt bàn."
    "Ở Furedia, người ta dạy học viên rằng mọi biên lai đều phải có hai chữ ký: người giao và người nhận. Thiếu một, giao dịch coi như vô hiệu."
    "Trong cuốn sổ này, có hơn ba chục tờ chỉ có một nét chữ duy nhất — đều, hơi nghiêng sang phải, ngắt bút dứt khoát ở cuối mỗi nét ngang."
    "Tôi biết rõ nét chữ đó. Nó là của tôi."
    "Khi đặt tờ biên lai cũ cạnh dòng chữ tôi vừa viết nháp ở mép tờ công văn, độ dày nét mực, góc nghiêng, cả cách đầu ngòi xòe ra khi gặp thớ giấy cứng — trùng khớp đến mức đáng sợ."
    $ diag_off()
    k_think "Mình từng ký gửi cái gì cho chính mình à?"

    scene bg shelf flicker with slow_dissolve
    "Tôi bước về phía dãy kệ cao. Áo khoác bảo hộ cọ vào cạnh tủ, kéo theo một làn bụi mịn lơ lửng trong quầng đèn."
    "Ngón tay tôi rà dọc các nhãn dán: Cổng 04-B. Tuyến ngầm phía Tây. Vành đai áp suất. Mẫu số 0."
    "Ở ô thấp nhất, sau chiếc hộp gỗ chứa đầu nối đồng đã rỉ xanh, có một tờ hóa đơn kẹp chặt bằng kẹp sắt đen."
    $ paper("HÓA ĐƠN THANH TOÁN CA TRỰC CUỐI", "Không người ký nhận.", "Phí lưu giữ: 7 ngày.")
    $ ledger_add("invoice", "Không người ký nhận")
    "Bảy ngày. Lại là con số đó."
    "Mép giấy cong lên, giòn và khô đến mức chỉ cần bóp mạnh là vỡ vụn."

    $ paper_off()
    scene black_soft with flash_white
    play sfx2 alarm
    "Một mảnh ký ức rời rạc bật lên trong đầu tôi — không rõ hình, chỉ có tiếng còi báo động kéo dài trong hành lang bê tông ngập khói, tiếng kim loại xoắn lại dưới áp suất vượt ngưỡng."
    "Và một bàn tay vỗ mạnh vào vai tôi trước khi cánh cửa khóa an toàn sập xuống."
    radio "Rút đi, Kraft! Đừng ở lại hiệu chuẩn thêm nữa!"
    stop sfx2 fadeout 1.0

    scene bg shelf flicker with dissolve
    play sound clank
    "Tôi giật mình lùi nửa bước, lưng va vào mép kệ. Những lọ thủy tinh phía trên va vào nhau leng keng."
    "Không khí đặc hơn ban nãy — có mùi khét rất nhẹ của dây dẫn cháy âm ỉ, dù nhìn quanh chẳng có tia lửa nào."
    k "Chỉ là dư chấn tích tụ. Lệnh phá dỡ làm mình căng thẳng quá thôi."

    scene bg counter flicker with slow_dissolve
    "Tôi đặt tờ hóa đơn không người ký cạnh chiếc đồng hồ thủy ngân của Mara."
    play sound tick
    "Ngay khi hai vật nằm gần nhau, cột thủy ngân bên trong mặt kính dày rung lên một nhịp ngắn, như vừa nhận ra một tần số đồng điệu."
    "Trên màn hình máy chẩn đoán, các đường sóng đứt gãy xếp lại thành một đồ thị hình sin méo mó, rồi dừng ở một tọa độ quen thuộc: ngay dưới sàn đá của Ga Trung Chuyển Số 0."

    "Nếu phải bàn giao kho lưu trữ này sau bảy ngày, ít nhất tôi cũng cần hiểu tại sao cuốn sổ lại ghi nhận những giao dịch chưa từng diễn ra."
    "Tôi rút bút đo từ tính, định gạch bỏ dòng Chưa xác nhận ở trang cuối cùng."
    play sfx2 glitch
    scene cg ledger with flash_white
    "Ngay khi đầu ngòi chạm mặt giấy, mực xanh tự trôi ra theo một quỹ đạo khác — không phải nét gạch ngang, mà là những chữ cái rõ ràng, sắc lạnh như được khắc bằng dao."
    "ĐỪNG XÓA NÓ."

    menu:
        "Đọc tiếp những trang phía sau.":
            $ truth += 1
            play sound page
            "Tôi bắt mình lật thêm một trang. Chỉ một trang."
            "Mục Vật còn sót lại sau sự cố. Dòng chữ đã bị nhòe một nửa, nhưng phần còn lại đủ rõ để tôi nhận ra chữ cái đầu tiên của tên mình."
            "Tôi gập sổ lại nhanh hơn tôi muốn thừa nhận."
        "Buông bút. Không đọc thêm gì nữa.":
            "Tôi buông tay. Cây bút lăn trên mặt bàn rồi rơi vào khe rãnh giữa tấm lót cao su và mép đồng."
            "Tôi không dám lật thêm trang nào. Nếu đọc tiếp, rất có thể tôi sẽ thấy tên chính mình ở mục Vật còn sót lại sau sự cố — cùng ngày giờ mà tôi vẫn tin mình chưa từng bước tới."

    scene bg counter flicker with slow_dissolve
    "Bên ngoài cánh cửa sắt, tiếng ống đồng lại vang lên một nhịp trầm. Không ai gõ cửa. Không bước chân nào đi ngang hành lang."
    "Chỉ có cuốn sổ bìa da sẫm nằm im dưới ánh đèn vàng, mở sẵn ở một trang trắng tinh nhưng đã phảng phất mùi mực khô của ngày thứ bảy."
    return
