## =============================================================================
##  Chương 7 – 9
## =============================================================================

## -----------------------------------------------------------------------------
## Chương 7: Dấu vân tay trên thẻ (Borin)
## -----------------------------------------------------------------------------
label ch07:
    call chapter_card(7, "Dấu vân tay trên thẻ", "Ngày 5 · Còn ba ngày", d=5)
    scene bg counter collapse
    $ mood("collapse")
    call chapter_card_out

    "Dấu gạch ngang trên màn hình máy chẩn đoán vẫn nằm đó như một vết sẹo khô, không chịu tắt hẳn cũng chẳng chịu biến mất."
    "Tôi đã ngồi nhìn nó gần hai tiếng — hoặc chỉ vài phút. Dưới tầng hầm này, thời gian vốn đã mất khả năng tự đo lường."
    "Ba kỷ vật trên bàn im lìm nhưng không vô tri: đồng hồ của Mara giữ một nhịp lạnh ngắt ở phút năm mươi chín, la bàn của Tarek ghì kim chỉ thẳng xuống nền đá, lõi của Vespera thỉnh thoảng nhấp nháy một tia tím yếu ớt như hơi thở thoi thóp."

    play sound heavy_steps
    "Cánh cửa sắt không mở ra bằng tiếng rít nhỏ như mọi khi. Nó rung lên một nhịp trầm, nặng nề như bị ai đó đẩy bằng cả bả vai, rồi mới bật ra đủ rộng để một khối bóng khổng lồ lách qua."
    b "Chỗ này… còn mở cửa à?"

    show borin at char_center, enter_soft
    "Giọng trầm đục, khàn như đá mài va vào nhau. Một Beastman dòng thú lớn — khung người vạm vỡ đến mức đứng trước quầy của tôi trông chẳng khác nào một bức tường di động."
    "Trạc bốn mươi, lớp lông nâu sẫm dựng cứng quanh gáy, cặp nanh trắng ngà chìa ra khỏi khóe miệng. Áo ba lỗ dày màu than, tạp dề da thuộc nặng có vệt cháy xém ở vạt dưới."
    "Hai cẳng tay quấn băng và giáp tay kim loại trầy xước, bàn tay chai sần đeo găng da nửa ngón đặt sẵn lên mép bàn."

    k "Còn ba ngày nữa. Nếu anh đến để đặt rèn lại chốt cửa hầm, tôi không làm nghề đó nữa."
    b "Tôi không cần rèn cửa."
    "Ánh mắt anh ta chậm rãi quét qua dãy lọ thủy tinh, rồi dừng lại ở ba kỷ vật trên bàn. Sắc mặt tối sầm xuống, như vừa nhận ra một khuôn mặt cũ trong đám đông."
    b "Tên tôi là Borin. Cựu thợ rèn… và từng là người gác cổng tuyến này."
    k "Anh mang gì tới?"

    "Borin đặt bàn tay to bè lên tấm lót cao su, rồi mở ra. Một chiếc thẻ thám hiểm cháy xém."
    "Nhựa composite cong vênh, mép thẻ sùi bọt đen và giòn như vỏ cây bị thiêu. Dãy số hiệu ở góc trên còn đọc được một phần, nhưng ảnh nhận diện chỉ còn lại hai vệt sáng trắng xám."
    "Mùi khét của hợp kim nung quá nhiệt bốc lên — thứ mùi quen đến mức cổ họng tôi thắt lại."
    $ ledger_add("borin", "Yêu cầu xóa dữ liệu")

    b "Tôi muốn xóa dữ liệu trên thẻ. Xóa sạch. Không để lại mã đội, không để lại nhật ký ra vào."
    k "Thẻ đã hỏng cấu trúc rồi. Nếu tôi cố tẩy từ tính, nó sẽ vỡ vụn ngay trên bàn."
    show borin at char_center, shake_small
    b "Vậy thì dùng máy đọc dư chấn của ông đi. Tách cái phần dư chấn cũ ra, ném vào lò trung hòa, làm gì cũng được. Chỉ cần đừng để ai truy ra lỗi của ca trực đó nữa."

    "Tôi nheo mắt nhìn dãy số hiệu còn sót lại trên thẻ."
    $ paper("THẺ THÁM HIỂM · SỐ HIỆU", "EXP-09 // GATE-00 // SEC-B")
    "Tim tôi như rơi hụt một nhịp. Tôi từng thấy dãy số đó — trong những trang biên lai không người ký, trong những bản dự phòng mà máy chẩn đoán từ chối ghi đè."
    $ paper_off()
    k "Đội số chín. Anh từng ở trong biên chế đó?"
    b "Tôi là người giữ chốt cổng phía ngoài. Lúc áp suất vượt ngưỡng, cửa khóa tự động kẹt đúng nửa vòng. Tôi đã cố bẩy nó ra bằng đòn sắt…"
    b "Nhưng đến lúc nhiệt độ dâng lên, tôi chẳng thể giữ nổi chốt nữa. Tôi phải lùi lại."
    "Anh ta thở ra một hơi dài đầy tro bụi."
    b "Nếu không lùi, có lẽ tôi đã không còn đứng ở đây. Nhưng vì tôi lùi, người ta nói tôi đã bỏ mặc những người ở bên trong."
    k "Và anh mang thẻ này tới để xóa tên mình khỏi biên chế?"
    b "Không chỉ tên tôi. Tôi muốn xóa cả số hiệu đội. Để không ai phải nhớ rằng có một toán thám hiểm đã biến mất ngay trước ngưỡng cửa Ga Số 0 mà không nhận được lệnh rút lui đúng lúc."

    "Tôi vươn tay định nối kẹp đồng vào rìa thẻ, rồi khựng lại. Màn hình vẫn chỉ có một dấu gạch ngang mờ nhạt. Cỗ máy đã khóa mọi cánh cửa ghi nhận từ trước khi Borin bước vào."
    k "Máy không nhận file mới. Bộ nhớ đã đầy."
    b "Ông đang giấu cái gì à, Kraft? Tiệm này còn máy dự phòng nào khác không?"
    k "Không có."
    b "Vậy thì đọc bằng mắt đi. Ông là người ký duyệt hiệu chuẩn cho đội số chín hôm đó. Chẳng lẽ ông không nhận ra dấu vân tay của chính mình trên đó sao?"

    "Câu nói đánh thẳng vào chỗ tôi muốn trốn tránh nhất. Tôi đưa chiếc thẻ lên sát tròng kính đọc dư chấn."
    scene cg borin_print with slow_dissolve
    "Dưới lớp nhựa biến dạng, ở góc dưới bên phải — nơi lẽ ra chỉ có keo ép nhiệt — hiện ra một vệt mờ xanh lam."
    "Không phải vân tay của Borin. Cũng không phải của Mara hay Tarek."
    "Đường vân mảnh, hơi lệch ở đốt ngón trỏ phải, kèm vết mực bảo trì mờ nhòe của một kỹ thuật viên đã làm việc quá lâu trong môi trường từ trường cao."
    "Vân tay của tôi."

    scene black_soft with flash_violet
    play sfx2 alarm
    "Mảnh ký ức nứt vỡ hôm trước bỗng nối thêm một đoạn: tiếng kim loại xoắn lại sau cánh cửa khóa an toàn, ánh tím của lõi ma lực bùng lên rồi tắt ngóm."
    "Và bàn tay tôi đè mạnh lên bảng điều khiển phụ để giữ cho cổng không sập hẳn trước khi đồng đội kịp thoát ra — hoặc ít nhất, đó là điều tôi vẫn tự kể cho mình nghe."
    stop sfx2 fadeout 1.0

    scene bg counter collapse with dissolve
    show borin at char_center
    b "Sao? Ông xóa được không?"

    menu:
        "Thừa nhận: đó là vân tay của tôi.":
            $ truth += 1
            k "Đó là vân tay của tôi, Borin. Tôi… không thể xóa nó. Ngay cả khi tôi muốn."
            b "Ít ra ông không bảo tôi rằng máy hỏng."
        "Né tránh: máy hỏng rồi, không kiểm chứng được.":
            k "Máy hỏng rồi. Không có gì để kiểm chứng. Tôi… không thể xóa nó."
            b "Lúc nào cũng là máy hỏng. Hôm đó cũng thế."
            "Anh ta không gắt lên. Cái nhìn của anh ta mới là thứ làm tôi đau."

    b "Tại sao? Ông sợ Hiệp hội điều tra à? Hay ông sợ chính mình?"
    play sound page
    "Tôi không trả lời. Tôi kéo cuốn sổ ra đặt cạnh chiếc thẻ. Trang sổ mở đúng chỗ có dòng ĐỪNG XÓA NÓ. Dưới ánh đèn, những nét mực như đang co giãn theo nhịp thở của Borin."
    k "Nếu tôi giải phóng dư chấn trên thẻ, anh sẽ mất đi bằng chứng về việc mình từng có mặt ở đó."
    k "Không ai kết tội anh bỏ mặc đồng đội nữa… nhưng cũng chẳng ai xác nhận rằng anh đã từng cố cứu họ."
    b "Còn nếu tôi giữ lại?"
    k "Thì anh sẽ tiếp tục mang câu hỏi đó cho đến hết đời. Và ở tầng hầm này, có những câu hỏi không bao giờ có đáp án."

    "Borin đứng im rất lâu. Tiếng ống đồng trên trần rung lên một nhịp dài, trầm như tiếng chuông báo giờ kết thúc ca trực."
    "Anh nhìn chiếc thẻ, rồi nhìn sang đồng hồ, la bàn, và lõi tinh thể. Trong khoảnh khắc ngắn ngủi, ánh mắt vị cựu thợ rèn chùng xuống — không còn giận dữ, chỉ còn sự mệt mỏi rã rời của một người đã đứng gác quá lâu trước một cánh cửa không còn ai đi qua."
    b "Để nó ở đây. Nếu ông không xóa được… thì cứ giữ nó cùng mấy thứ kia đi. Dù sao thì… tôi cũng chẳng còn chỗ nào khác để mang về."
    $ ledger_add("borin", "Lưu giữ · không thể xóa", "Vân tay trên thẻ khớp với ngón trỏ phải của Kraft.")

    hide borin with leave_soft
    play sound door
    "Anh quay người bước về phía cửa. Khi tay anh chạm vào chốt khóa, tôi chợt nhận ra một điều khiến sống lưng lạnh buốt."
    "Từ lúc bước vào cho tới lúc rời đi, Borin chưa từng ngước lên nhìn chiếc đồng hồ treo tường đối diện quầy — nơi kim phút vẫn nằm im ở vạch năm mươi chín."
    "Như thể anh đã biết từ trước rằng mình không còn thuộc về nhịp đếm của mặt đất."
    "Ở góc tối nhất căn phòng, vệt sáng mờ từ khe thông gió bắt đầu chập chờn — như sắp có một thứ gì đó từ thế giới bên ngoài chạm vào ngưỡng cửa."
    return


## -----------------------------------------------------------------------------
## Chương 8: Ánh đèn bên kia khe cửa (cameo — hai mốc thời gian khác nhau)
## Kosu & Jinpei chỉ đi ngang qua; họ không chạm vào cốt truyện của Kraft.
## -----------------------------------------------------------------------------
label ch08:
    call chapter_card(8, "Ánh đèn bên kia khe cửa", "Ngày 5 · Đêm", d=5)
    scene bg counter flicker
    $ mood("flicker")
    call chapter_card_out

    "Đến đêm ngày thứ năm, ánh đèn treo phía trên quầy không còn giữ được độ ổn định vốn có."
    "Nó không tắt hẳn, nhưng co giãn theo từng nhịp ngắn như một lá phổi thiếu khí, kéo theo những vệt sáng xanh lam rỉ ra từ mép khung thông gió."
    "Trên bàn, bốn kỷ vật nằm thành một cụm lệch tâm. Thẻ thám hiểm của Borin nằm sấp như một mảnh vỏ bị thiêu rụi. Tôi không chạm vào chúng."
    "Vết sẹo trên má giật nhẹ — không phải kiểu nhói buốt báo dư chấn, mà một cảm giác râm ran rất lạ, như đứng gần đường dây cao thế ở phía bên kia bức tường."

    play sound clank
    "Rồi tiếng động xuất hiện."
    "Không phải bước chân nặng nề của Borin, không phải tiếng nước của Mara hay tiếng lông vũ của Tarek. Đó là tiếng kim loại va nhau rất khẽ, tiếp theo là một chùm sáng trắng lạnh quét ngang khe hở giữa cánh cửa sắt và khung đá."

    scene cg cameo_gap with slow_dissolve
    $ mood("calm", ambient=False)
    "Chùm sáng chập chờn. Lúc thu hẹp thành một vệt mảnh như lưỡi dao, lúc loe rộng ra rồi đứt quãng thành từng chấm nhấp nháy."
    "Tôi lật tròng kính đọc dư chấn xuống, nghiêng người nhìn qua khe cửa hẹp."
    "Bên ngoài hành lang — hoặc ở một lớp không gian nào đó nằm ngay sát rìa hành lang — có hai bóng dáng trẻ tuổi đang dừng lại. Cả hai đều là Beastman, nhưng khác hẳn khung người chai sần đầy tro bụi của Borin."
    "Người đứng trước có dáng nhanh nhẹn, lớp lông cam vằn sẫm bắt sáng rõ dưới vệt đèn pin. Mái tóc trắng dựng ngược, chiếc kính bảo hộ đẩy lên trán, áo khoác vải xanh xắn tay và găng nhẹ ôm sát cổ tay."
    "Trông cậu ta giống một thằng nhóc mới ra ràng còn dư năng lượng hơn là một kẻ đã quen đếm xác trong hầm ngục."
    "Người đứng sau trầm tĩnh hơn nhiều. Thân hình chắc khỏe, lớp lông gấu màu rêu đậm, đôi tai tròn dày nằm im dưới ánh sáng trắng lạnh. Chiếc áo khoác dài màu ngà khẽ cọ vào vách đá khi cậu ta xoay người."

    kosu_u "Ê, bên này có lối đi tiếp không? Đèn khu vực này hỏng sạch rồi."
    "Thằng nhóc lông cam vằn rọi thẳng chiếc đèn pin magitech chập chờn vào khe cửa sắt của tôi."
    jinpei_u "Cứ bám theo vạch sơn cũ đi. Chỗ này nhìn giống khu trung chuyển bị bỏ hoang từ lâu. Đừng tách đội."
    kosu_u "Đừng có lúc nào cũng càm ràm như ông cụ thế, Jinpei."
    "Thằng nhóc cười khẽ, rồi lại ghé mắt sát hơn vào khe cửa."
    kosu_u "Khoan đã… hình như có ánh đèn vàng ở bên trong."

    "Tim tôi khựng lại một nhịp."
    $ diag("-", sound=False)
    "Tôi gõ nhẹ vào mặt kính máy chẩn đoán. Màn hình vẫn chỉ có một dấu gạch ngang. Không sóng dư chấn. Không cảnh báo xâm nhập. Không cảm biến nào ghi nhận sự hiện diện của hai người đó."
    $ diag_off()

    jinpei "Kosu, lùi lại một chút. Trần chỗ này nứt nhiều lắm. Đừng chọc vào mấy cánh cửa niêm phong."
    kosu "Ừ, ừ, biết rồi. Này, ở trong có ai không?"

    "Tôi mở miệng định gọi họ — không phải để hỏi đường hay cảnh báo về lệnh phá dỡ, chỉ vì một phản xạ rất cũ của người từng đứng ở trạm trung chuyển."
    play sfx2 static
    "Nhưng ngay khi âm thanh bật ra khỏi cổ họng, nó bị nuốt chửng bởi tiếng ù trầm của ống đồng trên trần. Giọng tôi không hề chạm tới khe cửa."
    "Qua lớp thấu kính, tôi thấy họ khựng lại chưa đầy hai giây. Cậu bé lông gấu nheo mắt nhìn vào khoảng tối sau khe cửa, rồi lắc đầu rất nhẹ."
    jinpei "Không có ai đâu. Chỉ là phản chiếu từ mấy đường ống cũ thôi. Đi tiếp đi, Kosu, ca trực của chúng ta còn dài."
    kosu "Chán thật."

    play sound footsteps
    "Chùm sáng trắng lạnh giật thêm hai cái rồi tắt hẳn, nhường chỗ cho tiếng bước chân xa dần — tiếng bước chân nghe như đang đi trên một nền đá khác, khô hơn, vang hơn, không mang theo độ ẩm nặng nề của Ga Số 0."

    scene bg door flicker with long_dissolve
    $ mood("flicker")
    "Tôi bước lại gần cánh cửa sắt nhưng không mở chốt. Qua khe hở, hành lang bên ngoài chỉ còn lại màu xám tro đặc quánh."
    "Không dấu chân mới. Không mùi thuốc khử trùng hay dầu bôi trơn của thiết bị thế hệ mới. Chỉ có vệt sáng dư âm của chiếc đèn pin vẫn còn đọng lại trên đáy mắt tôi, lạnh buốt như vừa nhìn thẳng vào tuyết."

    scene bg counter flicker with slow_dissolve
    "Bốn kỷ vật trên bàn không hề xáo trộn. Không ai trong số họ liên quan gì đến hai người vừa đi ngang qua."
    "Và hai người kia cũng chẳng hề biết rằng ngay sau lớp sắt rỉ sét này, có một tiệm cầm đồ đang đếm những ngày cuối cùng."
    "Một cảm giác kỳ lạ vẫn đọng lại nơi lồng ngực. Không phải ghen tị — người ở tuổi tôi không còn đủ sức ghen tị với tuổi trẻ của ai nữa — mà là sự nhận ra lạnh lẽo về khoảng cách."
    "Họ bước đi dưới ánh đèn pin của một thời đại khác, mang theo những bước chân còn đủ trọng lượng để rời khỏi hành lang."
    "Còn tôi vẫn đứng đây, giữa những ống đồng rung ở tần số cũ, nghe tiếng cửa sắt khép lại trong một căn phòng không có lối ra."
    "Còn hai ngày nữa trước khi mốc bảy ngày khép lại. Và tôi biết, dù có bao nhiêu người đi ngang qua khe cửa đi nữa, cánh cửa này cũng sẽ không bao giờ mở rộng ra để đón họ bước vào."
    return


## -----------------------------------------------------------------------------
## Chương 9: Cuộc đối chất im lặng
## -----------------------------------------------------------------------------
label ch09:
    call chapter_card(9, "Cuộc đối chất im lặng", "Ngày 6 · Còn hai ngày", d=6)
    scene bg counter collapse
    $ mood("collapse")
    call chapter_card_out

    "Suốt nhiều năm làm việc ở đây, tôi chưa bao giờ nghĩ cánh cửa sắt kia lại là một ranh giới."
    "Với tôi, nó chỉ là một tấm thép dày có bản lề rỉ, ngăn mùi dầu bảo dưỡng ám lên các tầng trên. Tôi vẫn nghĩ mình ở lại vì thói quen, vì công việc, vì lười leo hai tầng cầu thang dốc."
    "Cho tới sáng ngày thứ sáu."
    "Bụi mịn không rơi xuống sàn nữa mà lơ lửng ngang tầm mắt, bắt lấy ánh xanh lam rỉ ra từ mép lưới thông gió, xoay chậm quanh bàn hiệu chuẩn."
    "Bốn kỷ vật vẫn nằm nguyên chỗ. Nhưng cái cách cả bốn cùng hướng về một điểm — đúng chỗ cuốn sổ đang nằm — khiến tôi ngột ngạt đến khó thở."
    k "Thử ra ngoài xem sao."
    "Giọng tôi khàn đục đến mức chính tôi cũng giật mình."

    scene bg door collapse with slow_dissolve
    "Tôi không mang hộp dụng cụ, không mang đèn soi hay tua-vít. Tôi chỉ kéo vạt áo khoác bảo hộ lại gần người rồi bước vòng ra khỏi quầy."
    "Bốn bước. Năm bước. Nền đá dưới đế giày phát ra tiếng lộp cộp khô khốc, vang rõ hơn hẳn mọi khi."
    "Tôi đặt tay phải lên tay nắm. Nó lạnh — một cái lạnh sắc, buốt thẳng vào khớp ngón như chạm vào mặt kính đồng hồ thủy ngân lúc mới nhận từ tay Mara."
    play sound door
    "Tôi hít sâu, xoay mạnh chốt khóa rồi kéo cánh cửa mở vào trong. Tiếng rít kéo dài và rền hơn bình thường."
    "Hành lang phía ngoài hiện ra: tường bê tông ám ẩm, đường ống đồng chạy dọc trần, bóng tối xám tro đặc quánh. Cầu thang sắt dẫn lên mặt đất cách đó chưa đầy hai mươi bước, chìm nửa thân trong bóng mờ."

    menu:
        "Đặt một chân qua ngưỡng cửa.":
            pass
        "Đứng lại, nhìn ngưỡng cửa qua tròng kính dư chấn trước đã.":
            $ truth += 1
            "Tôi lật tròng kính xuống. Ở ngay sát khung cửa, không khí hơi vặn xoắn như mặt nước bị ném đá."
            "Tôi tự nhủ đó là hơi nóng từ ống dẫn. Tôi biết mình đang tự nhủ."

    "Tôi nhấc chân phải, đặt mũi giày qua khỏi ngưỡng cửa sắt."
    play sound pullback
    show bg door collapse at shake_small
    "Ngay khoảnh khắc đế giày chạm nền hành lang, một lực kéo vô hình giật ngược cả cơ thể tôi về phía sau."
    "Tôi loạng choạng, phải bám cả hai tay vào khung thép mới không ngã ngửa. Vết sẹo trên má nhói buốt, tai ù đặc như hàng chục ống đồng cùng cộng hưởng ở tần số vỡ."
    "Không dây xích. Không rào chắn năng lượng. Không thiết bị khóa từ nào được lắp ở ngưỡng cửa này."
    k "Cái quái gì…"

    "Lần này tôi không chỉ đặt mũi giày. Tôi dồn toàn bộ trọng lượng về phía trước, cúi người lao qua khe cửa như hồi trẻ vẫn chạy tránh luồng áp suất dội ngược trong các hành lang Dungeon."
    play sfx2 pages_storm
    scene cg threshold with flash_white
    $ mood("collapse", ambient=False)
    "Ngay khi vai tôi vượt qua mặt phẳng khung cửa, không khí đông đặc lại. Một âm thanh lách tách khô khốc vang lên sát bên tai — tiếng giấy biên lai bị lật ngược hàng loạt."
    "Từ sâu trong ngăn kéo bàn hiệu chuẩn, cuốn sổ bìa da sẫm tự mở ra. Không có gió. Chẳng ai chạm vào nó."
    "Hàng chục tờ giấy bay ngược lên không trung, kéo theo những vệt mực xanh mảnh như sợi chỉ, uốn lượn rồi đan thành một đường thẳng mờ nhạt — nối thẳng vào gấu áo khoác của tôi."
    play sound thud
    "Tôi bị kéo ngược vào trong ngưỡng cửa, lưng đập mạnh vào cạnh bàn gỗ sồi."

    scene bg counter collapse with hpunch
    "Hơi thở đứt quãng, lồng ngực đau tức như vừa bị một tảng đá đè lên. Tôi chống tay gượng dậy, và ánh mắt rơi thẳng vào trang sổ đang mở rộng ngay trước mũi."
    $ paper("BIÊN CHẾ #09", "Vật gửi: Chưa xác nhận.", "KRAFT_M — Người ký nhận vắng mặt.", "Thời hạn lưu giữ: 7 ngày.", "Trạng thái: Không thể rời khỏi vùng đệm.")
    k "Vùng đệm? Đây là tiệm cầm đồ của tôi. Tôi có giấy phép. Tôi có lệnh niêm phong của Hiệp hội…"
    "Chính lúc nói ra câu đó, tôi khựng lại."
    $ paper_off()

    play sfx2 glitch
    "Tôi quay đầu nhìn tờ công văn phá dỡ ở góc bàn. Con dấu đỏ sẫm không còn sắc nét; các cạnh chữ mờ dần, để lộ bên dưới một nền chữ xám tro giống hệt nền cảnh báo tràn bộ nhớ."
    "Tờ lệnh niêm phong không hề được gửi tới từ mặt đất. Nó chỉ là một cái cớ — một khung thời gian giả định để tôi tự cho phép mình tiếp tục đếm ngược từ bảy về không."
    $ ledger_add("notice", "Không có thật?", "Không được gửi xuống từ mặt đất. Một khung thời gian tự đặt ra.")

    scene bg door collapse with dissolve
    "Tôi nhìn ngược về phía cánh cửa sắt đang mở he hé."
    "Qua lớp thấu kính cũ, ranh giới giữa tầng hầm và hành lang không còn là một khoảng không bình thường. Bên kia đường viền không phải cầu thang lên thành phố, mà là một khoảng xám phẳng lì, không chiều sâu, không trọng lượng — như một bức tường kính dày phủ đầy tro."

    scene bg counter collapse with dissolve
    play sound resonance
    "Bốn kỷ vật trên bàn rung lên cùng một lúc."
    "Đồng hồ của Mara rì rì dồn dập, giọt thủy ngân đập liên hồi vào vạch năm mươi chín. La bàn của Tarek gõ cạch cạch xuống mặt gỗ. Lõi của Vespera phóng ra một tia tím mảnh. Thẻ của Borin nóng rực dù không có ngọn lửa nào."
    "Sau lưng tôi, hàng trăm lọ thủy tinh nhấp nháy đồng điệu theo một nhịp duy nhất — nhịp đập của một trái tim già đã cố bám vào quá khứ quá lâu."
    k "Không ai ở ngoài kia nghe thấy mình cả. Kể cả hai đứa nhóc tối qua. Họ đi ngang qua, rọi đèn vào, và chẳng thấy gì khác ngoài mấy đường ống cũ…"

    "Đầu tôi đau nhói khi cố nối lại bức tranh. Không thể bước ra khỏi cửa. Giọng nói không xuyên qua khe hở. Cuốn sổ chỉ có nét chữ của tôi. Máy chẩn đoán từ chối ghi vì đã chứa quá nhiều bản sao của một ca trực…"
    k_think "Vậy rốt cuộc, người đang đứng trong tầng hầm này là một kỹ thuật viên sống sót sau sự cố — hay chỉ là phần dư chấn cuối cùng chưa chịu tắt đi?"

    "Tôi không dám trả lời ngay. Tôi bước lại gần cánh cửa lần nữa, không lao ra, chỉ đưa bàn tay trái chạm vào vệt mờ giữa hai lớp không gian."
    "Không tiếng rít. Không lực kéo ngược. Ngón tay tôi chỉ lướt qua một lớp lạnh khô khốc, trống rỗng — như chạm vào một trang biên lai chưa từng được viết tên."
    play sound door
    "Tôi khép cửa, gài chốt, rồi quay về ngồi trước quầy."
    "Bốn kỷ vật đã im bặt. Ánh đèn vàng vẫn chập chờn, chiếu xuống cuốn sổ đang mở sẵn ở trang gần cuối — nơi chỉ còn đúng một dòng trống duy nhất chờ được điền vào trước khi ngày thứ bảy bắt đầu."
    return
