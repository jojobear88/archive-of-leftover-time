## =============================================================================
##  Chương 13 – 15 và hai kết thúc
## =============================================================================

## -----------------------------------------------------------------------------
## Chương 13: Bốn tiếng vọng quanh bàn
## -----------------------------------------------------------------------------
label ch13:
    call chapter_card(13, "Bốn tiếng vọng quanh bàn", "Ngày 7 · Phút thứ năm mươi chín", d=7)
    scene bg counter collapse
    $ mood("echo")
    call chapter_card_out

    "Màn hình máy chẩn đoán tắt hẳn, chỉ còn một vệt sáng xám lạnh như sương đọng trên kính nứt. Nhưng căn phòng không rơi vào im lặng."
    "Nó dày lên bởi những lớp âm thanh mà trước đây tôi vẫn gọi là tiếng ồn nền: nước dội ngược trong khoang kín, gió rít qua cánh nẹp gãy, tinh thể nứt rạn dưới áp suất, đòn sắt va vào chốt khóa rỉ sét."
    "Bốn kỷ vật lơ lửng cách mặt gỗ chừng nửa tấc, quay chậm quanh cuốn sổ đang mở ở trang cuối cùng."
    "Rồi từng bóng dáng hiện ra — không qua cánh cửa sắt, mà từ chính những vệt sáng dư chấn bám quanh quầy."

    scene cg four_echoes with long_dissolve
    pause 3.0
    scene bg counter collapse with dissolve

    show mara at char_center, ghostly
    "Người đầu tiên là Mara. Áo khoác không còn nhỏ nước, nhưng đôi vây tai vẫn rung nhẹ theo nhịp thở. Giọt thủy ngân không còn đóng băng; nó dao động như một con lắc sắp đứt dây."
    em "Ông biết rồi à, Kraft?"
    k "Tôi biết. Chuyến tàu cuối cùng chưa từng rời bến. Tôi giữ nó ở phút năm mươi chín vì tôi nghĩ… nếu kim không qua vạch, cô sẽ không phải đón một bến tàu trống."
    em "Tôi đã đến trễ một phút. Nhưng không phải vì tôi chạy chậm. Mà vì đường ống ngầm đã vỡ từ trước khi còi báo động vang lên. Ông khóa van phụ làm gì, khi nước đã tràn vào khoang?"
    k "Để giữ áp suất cho cửa thoát. Ít nhất là tôi đã tự nhủ như thế."
    if promise.get("mara") == "fix":
        em "Ông từng hứa sẽ sửa nó cho tôi."
        k "Tôi biết. Đó là lời hứa dễ nhất tôi từng nói, và là lời dối khó nhất tôi từng phải giữ."
    hide mara with ghost_fade

    show tarek at char_center, ghostly
    "Bên cạnh cô, Tarek hiện lên từ những tia sáng xanh nhạt của la bàn. Đôi cánh khẽ rung; thanh nẹp kim loại không còn kêu cọt kẹt nữa."
    et "Tọa độ SEC-00 / VAULT-B. Tôi đã tưởng mình dẫn sai đường. Tôi đã tưởng mình là kẻ làm gãy đội hình."
    k "Không phải anh. Tín hiệu dẫn đường lệch pha vì tôi ép bộ khuếch đại quá tải ở tầng hầm. Tôi muốn kéo các anh về đúng trục Ga Số 0 trước khi cổng sập, nhưng tôi lại biến nó thành cái bẫy."
    et "Vậy là… chúng ta chưa từng đi lạc trên bầu trời. Chúng ta chỉ bị giữ lại ở đáy một cái hố."
    k "Đúng vậy."
    hide tarek with ghost_fade

    show vespera at char_center, ghostly
    "Ở phía đối diện quầy, Vespera hiện ra cùng những tia sáng tím rạn. Không còn tiếng gằn giọng sắc lẻm. Chỉ có sự im lặng nặng trĩu của một người đã nhìn thấy tận cùng của hiện trường."
    ev "Chữ ký bảo trì của ông. Tôi đã nghĩ ai đó trong đội phá hủy buồng ổn định để che giấu thất bại."
    k "Tôi đã ký vào nó. Khi áp suất vượt ngưỡng, lõi bắt đầu rạn. Tôi cố hàn lại bằng dòng dư chấn của chính mình để vùng đệm không nổ tung ngay. Kết quả là tôi cắt đôi nó — và cắt đôi luôn cả lý do để các anh bước tiếp."
    ev "Ông không phản bội chúng tôi. Ông chỉ… không chịu để chúng tôi đi một mình."
    hide vespera with ghost_fade

    show borin at char_center, ghostly
    "Cuối cùng, Borin bước ra từ làn khói mỏng của chiếc thẻ. Bờ vai vạm vỡ dường như nhỏ lại dưới ánh sáng tím xám, nhưng bàn tay chai sần vẫn vững chãi như lúc ghì đòn sắt trước cửa khóa."
    eb "Vân tay trên thẻ. Tôi đã nghĩ mình là thằng hèn vì lùi lại khi chốt cửa kẹt."
    k "Chốt cửa kẹt vì tôi khóa mạch từ phía trong. Tôi không muốn nghe tiếng kim loại xoắn lại thêm lần nào nữa. Tôi nghĩ nếu giữ được biên chế trong vùng đệm, ít nhất tôi không phải đọc tên từng người trong biên bản tử vong."
    eb "Thế mà chúng tôi vẫn ở đây. Trong cái tiệm cầm đồ không có khách này. Suốt bảy ngày."
    k "Không phải bảy ngày. Chỉ là một phút cuối cùng bị kéo giãn bằng sự cố chấp của tôi. Mỗi lần tôi từ chối ký vào trang cuối, cỗ máy lại khởi động một vòng lặp mới."
    hide borin with ghost_fade

    scene cg four_echoes with dissolve
    "Bốn dư chấn cùng im lặng. Tôi nhận ra sự khác biệt giữa họ và tôi: họ không còn giận vì những gì đã mất. Họ chỉ mệt."
    "Mệt vì phải lặp lại một câu hỏi không có lời đáp. Mệt vì phải đứng trong một căn phòng nơi không ai được phép già thêm hay bước qua ngưỡng cửa."
    em "Vậy ông định làm gì, Kraft? Tờ lệnh niêm phong kia… không có thật. Nhưng bộ nhớ cũng không thể gánh thêm một bản sao nào nữa."
    k "Nếu tôi trả lại dư chấn cho các anh, đồng hồ của cô sẽ không còn kẹt ở phút năm mươi chín. La bàn của Tarek sẽ ngừng chỉ xuống nền đá. Lõi của Vespera sẽ không còn phát ánh sáng giả. Và thẻ của Borin… sẽ không còn giữ dấu vân tay của tôi."
    et "Còn ông?"
    k "Tôi sẽ ở lại đúng chỗ tôi đã ngã xuống. Nhưng trước khi đóng sổ, tôi muốn nói một điều mà tôi đã không kịp nói ở ca trực cuối."

    "Tôi nhìn lần lượt qua từng người. Mara. Tarek. Vespera. Borin."
    menu:
        "“Cảm ơn vì đã đi cùng tôi tới tận phút cuối. Và xin lỗi… vì đã không cho các anh được rời đi đúng lúc.”":
            $ truth += 1
            k "Cảm ơn vì đã đi cùng tôi tới tận phút cuối. Và xin lỗi… vì đã không cho các anh được rời đi đúng lúc."
            "Mara khẽ gật đầu. Tarek thu đôi cánh lại, ánh nhìn hướng lên vòm gạch như đang tìm một khoảng trời trống. Vespera khép hai nửa lõi gần nhau hơn. Borin đặt bàn tay lớn lên mép quầy, rồi từ từ rút ra."
        "“Ở lại thêm một vòng nữa thôi. Chỉ một vòng nữa.”":
            $ truth -= 1
            k "Ở lại thêm một vòng nữa thôi. Chỉ một vòng nữa. Lần này tôi sẽ giữ van đúng lúc."
            eb "Ông đã nói câu đó ba mươi tư lần rồi, Kraft."
            "Không ai giận. Họ chỉ nhìn tôi như nhìn một người đã đứng gác quá lâu, rồi lặng lẽ cúi đầu."

    play sound chime
    scene bg counter collapse with long_dissolve
    $ mood("echo")
    "Bốn bóng dáng tan dần vào ánh sáng xám bạc, không tiếng hét, không oán hận. Chỉ còn bốn kỷ vật rơi nhẹ xuống tấm lót cao su, nằm im lìm như những dấu chấm hết đã chờ quá lâu để được đặt xuống."
    "Tôi đứng một mình giữa căn phòng đang dần mất trọng lượng, biết rằng ngưỡng cửa của phút thứ năm mươi chín đang mở ra ngay trước mắt."
    return


## -----------------------------------------------------------------------------
## Chương 14: Ngưỡng cửa phút thứ năm mươi chín
## -----------------------------------------------------------------------------
label ch14:
    call chapter_card(14, "Ngưỡng cửa phút thứ năm mươi chín", "Ngày 7 · 23:59", d=7)
    scene bg counter flicker
    $ mood("flicker")
    stop music fadeout 4.0
    call chapter_card_out

    "Sự im lặng sau khi bốn bóng dáng tan biến không giống bất kỳ thứ im lặng nào tôi từng nghe."
    "Trước đây, dù tầng hầm vắng khách đến đâu, vẫn luôn có thứ gì đó đang chờ đợi: một lọ thủy tinh rung vì khí nén, một dòng cảnh báo xanh lam, một bước chân ngập ngừng ngoài cửa sắt. Giờ không còn ai chờ ai nữa."
    "Đồng hồ của Mara không còn vầng sương xám. Kim la bàn nằm xuôi theo một hướng chẳng còn trỏ về đâu. Lõi của Vespera tắt ngấm, đục như than nguội. Thẻ của Borin phẳng lặng như mảnh giấy vụn đã xong sứ mệnh."

    scene bg shelf flicker with slow_dissolve
    "Phía sau quầy, hàng trăm lọ thủy tinh lần lượt mờ đi — không vỡ, không rơi, mà như những nét bút chì bị tẩy sạch trên một bản vẽ cũ."
    "Bản dự phòng #04. Bản dự phòng #12. Bản dự phòng #19. Từng nhãn mất dần đường viền, hóa thành sương mỏng rồi tan vào bóng tối vòm gạch."
    "Tầng hầm đang thu dọn chính nó."
    $ ledger_add("backups", "Đã tự xóa", "Các lọ trống dần, như những nét bút chì bị tẩy.", quiet=True)

    scene bg counter flicker with slow_dissolve
    play sound powerup
    $ diag("CYCLE_07: READY_TO_CLOSE", "PENDING_SIGNATURE: KRAFT_M_CALIBRATOR", tone="white")
    "Máy chẩn đoán sáng lên lần nữa — không phải ánh xanh gay gắt của cảnh báo, mà một dải trắng ngà rất dịu."
    "Vết sẹo trên má khẽ giật — không nhói, không lạnh, chỉ như lời nhắc rằng phần khó nhất đã ở phía sau."
    "Tôi đã sống cả đời như một kỹ thuật viên hiệu chuẩn, tin rằng mọi sai lệch đều chỉnh được bằng một cái vặn núm đồng, mọi lỗi pha đều giữ tạm được trong bộ đệm cho tới khi có người tới sửa."
    "Nhưng có những thứ không phải thiết bị. Khi người ta đã cố giữ quá lâu, chính việc sửa chữa lại trở thành cách tàn nhẫn nhất để kéo dài một vết thương."
    $ diag_off()

    play sound page
    "Tôi kéo cuốn sổ vào giữa tầm mắt. Trang cuối không còn dòng ĐỪNG XÓA NÓ. Chỉ còn một dòng kẻ ngang mờ nhạt, và phía trên là một câu ngắn bằng nét mực xanh quen thuộc."
    $ paper("XÁC NHẬN KẾT THÚC CA TRỰC CUỐI — GA TRUNG CHUYỂN SỐ 0", "Người ký: _______________")
    "Tôi nhấc bút đo từ tính lên. Ngòi mát lạnh giữa hai đầu ngón tay."
    "Trước khi đặt xuống, tôi khựng lại — thói quen rất cũ của người làm nghề lưu trữ: trước khi đóng dấu hoàn tất, phải kiểm tra xem còn món đồ nào bị bỏ quên trên quầy hay không."
    $ paper_off()

    "Không còn tờ công văn phá dỡ — nó đã tan thành bụi xám từ khi tôi bước qua ngưỡng cửa sự thật. Không còn bản vẽ bị gạch chéo."
    "Chỉ còn bốn kỷ vật im lìm, chiếc đồng hồ treo tường vẫn đứng ở vạch năm mươi chín, và cánh cửa sắt khép hờ dẫn ra khoảng không xám tro."
    "Bất chợt, một âm thanh rất khẽ dội lại từ sâu trong ký ức. Không phải còi báo động. Là ánh đèn pin magitech chập chờn, và giọng nói trẻ trung của hai đứa nhóc đi ngang qua khe cửa."
    jinpei "Đi tiếp đi, Kosu, ca trực của chúng ta còn dài."
    "Tôi khẽ mỉm cười. Một nụ cười khô, mỏng, nhưng lần đầu tiên không mang theo sự cay đắng hay trốn tránh."
    "Ca trực của những người đang sống vẫn còn dài. Còn ca trực của tôi — của Kraft, kỹ thuật viên hiệu chuẩn Ga Số 0 — đã hoàn thành từ rất lâu rồi."

    $ hud_on = False
    menu:
        "Đặt ngòi bút xuống dòng kẻ. Ký tên.":
            $ final_choice = "sign"
        "Gập sổ lại. Chưa phải lúc — giữ họ thêm một vòng nữa.":
            $ final_choice = "loop"
            return

    play sound pen
    scene cg signing with long_dissolve
    $ mood("warm")
    "Ngay khoảnh khắc ngòi bút chạm vào sợi giấy, chiếc đồng hồ treo tường phát ra một tiếng tách rất nhỏ — rõ ràng, dứt khoát, không còn bị bóp nghẹt bởi tiếng ù của ống đồng."
    "Kim phút chưa nhảy sang số không, nhưng nó đã ngừng rung. Toàn bộ áp lực đè lên lồng ngực tôi — và lên nóc tầng hầm âm bốn mươi hai mét này — như được tháo lỏng một nấc."
    "Tôi nắn nót từng chữ cái, giữ đúng độ nghiêng sang phải đặc trưng — như cách tôi đã ký lên hàng trăm biên bản kiểm tra an toàn trước khi cánh cổng số không sụp đổ."
    "K… r… a…"
    "Mực xanh đậm chảy đều trên thớ giấy khô, không nhòe, không đứt quãng. Tôi không viết thêm lời bào chữa nào. Không thêm ghi chú kỹ thuật nào về việc phải giữ lại bản dự phòng."
    return


## -----------------------------------------------------------------------------
## Chương 15: Những giờ thừa được trả lại (kết thúc chính)
## -----------------------------------------------------------------------------
label ch15:
    call chapter_card(15, "Những giờ thừa được trả lại", "00:00", d=7)
    scene bg counter warm
    $ mood("warm")
    $ renpy.music.stop(channel="ambient", fadeout=4.0)
    play music release fadein 5.0
    call chapter_card_out
    $ hud_on = False

    "Nét mực cuối cùng của chữ t kéo dài thêm nửa milimet rồi dừng lại."
    "Kraft."
    "Chỉ có vậy. Không cấp bậc, không mã hiệu kỹ thuật viên, không dấu niêm phong của Hiệp hội."
    "Một luồng rung rất khẽ — như tiếng thở dài của một tòa nhà đã đứng vững quá lâu so với tuổi thọ của nó — chạy dọc bàn gỗ sồi."
    $ diag("SIGNATURE_VERIFIED: KRAFT_M", "BUFFER_RELEASED: 00/07", "STATUS: ARCHIVE_CLOSED", tone="white", sound=False)
    play sound chime
    $ ledger_add("final", "Đã ký · ARCHIVE_CLOSED", "Người ký: Kraft.")
    "Màn hình kính nứt chỉ còn một ánh trắng ngà mỏng manh, rồi từ từ hạ độ sáng như ngọn đèn dầu cạn bấc."
    $ diag_off()

    "Bốn kỷ vật không biến mất theo kiểu bị xóa sổ."
    "Giọt thủy ngân nhỏ xíu nằm yên ở đáy rãnh, không còn bị ép kẹt ở vạch năm mươi chín — như cuối cùng cũng được phép chấp nhận rằng chuyến tàu đã rời bến từ lâu."
    $ ledger_add("mara", "Đã giải phóng", "Giọt thủy ngân nằm yên ở đáy rãnh.", quiet=True)
    "Kim la bàn nằm ngang, nhẹ bẫng như vừa trút được trọng lực của một tín hiệu sai."
    $ ledger_add("tarek", "Đã giải phóng", "Kim nằm ngang. Không còn chỉ xuống.", quiet=True)
    "Hai nửa lõi ma lực khép lại vừa đủ để giữ một vệt ấm rất nhạt, giống màu tro còn âm ỉ dưới lớp than cũ."
    $ ledger_add("vespera", "Đã giải phóng", "Hai nửa khép lại, giữ một vệt ấm.", quiet=True)
    "Chiếc thẻ không còn mùi khét. Chỉ còn màu xám tro phẳng lặng của một biên chế đã được đặt xuống đúng chỗ."
    $ ledger_add("borin", "Đã giải phóng", "Không còn mùi khét. Biên chế đã được đặt xuống.", quiet=True)

    if truth >= 4:
        "Trong khoảnh khắc ấy, tôi nghe thấy — rất xa, rất khẽ — bốn giọng nói không còn vướng tiếng còi báo động."
        em "Lần này tôi đến đúng giờ."
        et "Trời trống thật, Kraft. Rộng hơn tôi nhớ."
        ev "Khớp rồi."
        eb "Cửa mở rồi. Đi thôi."
        "Tôi không trả lời. Tôi chỉ gật đầu với khoảng không trước quầy, như với những vị khách cuối cùng của ca trực."

    scene bg shelf with slow_dissolve
    "Những lọ thủy tinh từng chứa hàng trăm bản sao của cùng một ca trực giờ đã trống rỗng, hoặc chỉ còn những vệt mờ như hơi thở đọng trên kính vào sáng sớm."
    "Không oán giận nào đọng lại trên các ô gỗ. Ngay cả hệ thống ống đồng trên trần — thứ âm thanh làm nền cho cả cuộc đời mắc kẹt của tôi — cũng chỉ còn ngân một nốt rất khẽ, rồi chìm hẳn vào độ tĩnh của đá."

    scene bg counter warm with slow_dissolve
    "Tôi đứng dậy, kéo nhẹ vạt áo khoác. Sợi vải không còn nặng như ngày thứ nhất. Vết sẹo trên má rung một nhịp cuối, rồi dịu hẳn."
    "Qua tròng kính nứt chân chim, tầng hầm không còn giống một nhà tù. Nó chỉ là một căn phòng nhỏ nằm sâu dưới lòng Furedia — nơi từng có những người đã làm việc hết mình cho tới giây cuối cùng."
    play sound page
    "Tôi gập cuốn sổ lại. Không khóa vào ngăn kéo. Tôi đặt nó ngay ngắn giữa bàn, cạnh bốn kỷ vật đã tắt dư chấn."
    "Để nếu một ngày nào đó — trong một tầng không gian khác, một dòng thời gian khác — ai đó mở được cánh cửa bị vùi lấp này, họ sẽ thấy mọi thứ đã được sắp xếp gọn gàng."

    scene bg door warm with slow_dissolve
    "Tôi bước về phía cánh cửa sắt. Không tiếng rít ở bản lề. Không lực kéo ngược nào giật lấy gấu áo."
    "Bề mặt kim loại không còn buốt giá. Nó chỉ mát, như đá lát nền vào đầu thu."
    "Tôi không mở hẳn — tôi biết phía bên kia là đất đá đã khép lại từ lâu. Tôi chỉ hé một khe nhỏ, đủ nhìn thấy dải xám tro tĩnh lặng của hành lang, rồi quay lại nhìn quầy gỗ thêm một lần cuối."

    scene cg ending with long_dissolve
    "Đèn treo phía trên bàn hiệu chuẩn chớp nhẹ một nhịp."
    "Rồi tắt."
    "Không có bóng tối tuyệt đối. Chỉ có một vệt sáng vàng nhạt, ấm và rất mỏng, còn sót lại trên mép cuốn sổ — như lời chào tạm biệt của một ca trực chưa từng có hồi kết trọn vẹn."
    play sound footsteps
    "Trong khoảng lặng cuối cùng, tôi nghe thấy — hoặc tưởng rằng mình nghe thấy — tiếng bước chân xa xôi ở một mặt bằng rất cao phía trên đầu. Nhẹ, đều, không còi báo động, không tiếng vỡ."
    "Những giờ thừa của chúng tôi đã được trả lại cho thế giới."
    "Còn tôi, cuối cùng cũng có thể khép mắt ở phút thứ năm mươi chín mà không cần phải giữ cho chiếc đồng hồ chạy thêm nữa."

    $ persistent.endings.add("true")
    window hide
    show screen ending_card("KẾT THÚC", "Những giờ thừa được trả lại", "SIGNATURE_VERIFIED · ARCHIVE_CLOSED")
    with long_dissolve
    pause
    hide screen ending_card
    return


## -----------------------------------------------------------------------------
## Kết thúc phụ: Ca trực thứ tám
## -----------------------------------------------------------------------------
label ending_loop:
    $ hud_on = False
    play sound clank
    scene bg counter collapse with dissolve
    $ mood("collapse")
    "Tôi gập cuốn sổ lại. Tiếng bìa da chạm nhau khô khốc như một cánh cửa sắt đóng sập."
    "Chưa phải lúc. Chỉ cần thêm một vòng nữa. Lần này tôi sẽ giữ van đúng lúc, sẽ chỉnh tín hiệu đúng pha, sẽ mở chốt cửa trước khi nhiệt độ dâng lên."
    play sfx2 glitch
    $ diag("SIGNATURE: NONE", "ECHO_COUNT: %d" % (35 + persistent.loops), "REINITIALIZING BUFFER: 7 DAYS", tone="red")
    "Máy chẩn đoán nhả ra một tiếng tạch dài. Các lọ thủy tinh trên kệ sáng lên lần nữa — từng chiếc một, như những ngọn nến được thắp lại trong một nhà nguyện không có ai cầu nguyện."
    $ diag_off()
    play sound clock_stall
    "Kim phút trên tường rung một nhịp, rồi đứng yên. Năm mươi chín."
    scene black_soft with long_dissolve
    $ mood("dark")
    pause 1.0
    scene bg counter with long_dissolve
    $ mood("calm")
    "Tờ công văn nằm trên mặt bàn gỗ sồi đã ngả màu vì dầu máy."
    "Mép giấy cong lên như đang cố tránh hơi ẩm từ sàn đá."
    "Hiệu lực: 7 ngày."
    "Tôi không nhớ lần cuối cùng mình bước lên cầu thang dẫn ra mặt đất là khi nào."

    $ persistent.endings.add("loop")
    $ persistent.loops += 1
    window hide
    show screen ending_card("KẾT THÚC", "Ca trực thứ tám", "ECHO_COUNT +%d · BUFFER_LOCKED" % persistent.loops)
    with long_dissolve
    pause
    hide screen ending_card
    return


## Thẻ kết thúc
style card_num:
    font phut59_font("ui")
    size 26
    color "#9a917e"
    kerning 3.0
    xalign 0.5

screen ending_card(kicker, title, code):
    zorder 150
    add Solid("#07080ae6")
    add "images/fx/vignette.png"
    vbox at card_in:
        xalign 0.5 yalign 0.46
        spacing 14
        text kicker style "card_kicker"
        add Solid("#b08d57", xysize=(520, 2)) xalign 0.5
        text title style "card_title"
        text code style "card_sub" substitute False
        null height 30
        text "— nhấp để trở về sảnh chính —" style "card_num" size 20
