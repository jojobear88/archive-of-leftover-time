## =============================================================================
##  Màn hình trong game: HUD ngày, thẻ chương, máy chẩn đoán, giấy tờ,
##  Sổ biên lai (codex kỷ vật) và thông báo biên lai mới.
## =============================================================================

## ----------------------------------------------------------------------------
## Sổ biên lai: dữ liệu
## ----------------------------------------------------------------------------
define LEDGER_DB = {
    "notice": {
        "order": 0, "code": "HH-00 / 07",
        "item": "Lệnh niêm phong & giải tỏa",
        "sender": "Hiệp hội · Khu vực ngầm số 0",
        "desc": "Tờ công văn nằm trên mặt bàn gỗ sồi đã ngả màu vì dầu máy. Con dấu đỏ sẫm, dòng chữ in đậm đã mờ góc: Hiệu lực 7 ngày.",
    },
    "mara": {
        "order": 1, "code": "THỦY-59",
        "item": "Đồng hồ thủy ngân",
        "sender": "Mara · thợ lặn vận tải tuyến bến cũ",
        "desc": "Vỏ hợp kim đồng xỉn màu, mặt kính dày chịu áp suất. Cột thủy ngân nằm bất động ngay sát vạch năm mươi chín phút. Khi nghiêng, bên trong vọng ra tiếng rì rì như hơi thở bị nín dưới nước.",
    },
    "invoice": {
        "order": 2, "code": "CA-CUỐI",
        "item": "Hóa đơn thanh toán ca trực cuối",
        "sender": "Không người ký nhận",
        "desc": "Kẹp chặt bằng kẹp sắt đen sau hộp đầu nối đồng. Không có mã vạch Hiệp hội. Phí lưu giữ: 7 ngày.",
    },
    "tarek": {
        "order": 3, "code": "SEC-00 / VAULT-B",
        "item": "La bàn cánh gãy",
        "sender": "Tarek · trinh sát không phận cũ",
        "desc": "Vỏ đồng móp một góc, đường khắc cánh gãy cụp một bên. Kim không quay theo từ trường: nó kéo thẳng xuống dưới. Mặt trong nắp sau khắc: SEC-00 / VAULT-B / SHIFT-END.",
    },
    "vespera": {
        "order": 4, "code": "LÕI-00 · 50%",
        "item": "Lõi ma lực nứt đôi",
        "sender": "Vespera · người thu hồi di vật",
        "desc": "Khối tinh thể tím sẫm tách làm hai nửa không khớp. Sâu trong mặt cắt: nét gạch chéo kép nối vòng tròn nhỏ — chữ ký bảo trì của chính Kraft.",
    },
    "backups": {
        "order": 5, "code": "#04 · #12 · #19",
        "item": "Các lọ “bản dự phòng”",
        "sender": "Kraft (?)",
        "desc": "Những lọ thủy tinh tưởng là mẫu vật nhiều năm. Nhãn viết tay, nét nghiêng phải quen thuộc: Bản dự phòng — Không ghi đè. Bên trong chỉ có cùng một ca trực lặp lại.",
    },
    "borin": {
        "order": 6, "code": "EXP-09 // GATE-00 // SEC-B",
        "item": "Thẻ thám hiểm cháy xém",
        "sender": "Borin · cựu thợ rèn, người gác cổng",
        "desc": "Nhựa composite cong vênh, ảnh nhận diện mờ nhòe. Ở góc dưới bên phải, dưới lớp keo ép nhiệt: một vân tay xanh lam lệch ở đốt ngón trỏ phải.",
    },
    "blueprint": {
        "order": 7, "code": "SEALED // 00",
        "item": "Bản vẽ kết cấu Ga Số 0",
        "sender": "Lưu trữ Hiệp hội",
        "desc": "Trục cầu thang giữa −30 m và −15 m bị phủ kín bởi ký hiệu bê tông đổ tràn. COLLAPSE_SECTOR_00 // PERMANENT_BURIAL. Một vòng tròn đỏ khoanh đúng bàn làm việc: BUFFER_LOCKED.",
    },
    "final": {
        "order": 8, "code": "CA TRỰC CUỐI",
        "item": "Xác nhận kết thúc ca trực",
        "sender": "Kraft",
        "desc": "Trang cuối cùng của cuốn sổ bìa da sẫm. Một dòng kẻ ngang mờ nhạt và khoảng trống dành cho chữ ký.",
    },
}

default ledger = { }

init python:

    def ledger_add(key, status, note=None, quiet=False):
        """Thêm/cập nhật một biên lai trong Sổ biên lai."""
        new = key not in store.ledger
        store.ledger[key] = { "status": status, "note": note }
        if not quiet:
            item = LEDGER_DB[key]["item"]
            renpy.show_screen("ledger_toast", item=item, status=status, new=new)
            renpy.sound.play(audio.page, channel="sfx2")

    def ledger_sorted():
        return sorted(store.ledger.keys(), key=lambda k: LEDGER_DB[k]["order"])

    def diag(*lines, **kw):
        """Hiện màn hình máy chẩn đoán ma lực với các dòng mã."""
        store.diag_lines = list(lines)
        renpy.show_screen("diag", lines=list(lines), tone=kw.get("tone", "cyan"))
        if kw.get("sound", True):
            renpy.sound.play(audio.error if kw.get("tone") == "red" else audio.beep, channel="sfx2")

    def diag_off():
        renpy.hide_screen("diag")

    def paper(title, *lines):
        renpy.show_screen("paper_doc", title=title, lines=list(lines))
        renpy.sound.play(audio.page, channel="sfx2")

    def paper_off():
        renpy.hide_screen("paper_doc")

default diag_lines = [ ]

## ----------------------------------------------------------------------------
## HUD: ngày & đồng hồ treo tường (luôn kẹt ở phút 59)
## ----------------------------------------------------------------------------
transform hud_hand_tremble:
    transform_anchor True
    xanchor 0.5 yanchor 1.0
    xpos 27 ypos 27 zoom 0.09
    rotate 354
    block:
        pause 1.0
        linear 0.06 rotate 355.2
        linear 0.10 rotate 354
        repeat

screen hud():
    zorder 5
    if hud_on and not _menu and not renpy.showing("cg"):
        frame:
            style "hud_frame"
            hbox:
                spacing 16
                fixed:
                    xysize (54, 54)
                    add Transform("gui/clock_face.png", size=(54, 54))
                    add "gui/clock_hand.png" at hud_hand_tremble
                vbox:
                    yalign 0.5
                    spacing 0
                    text ("NGÀY %d / 7" % day) style "hud_day"
                    text (chapter_name.upper() if chapter_name else "CA TRỰC CUỐI") style "hud_sub"

style hud_frame:
    xpos 34 ypos 26
    padding (16, 10, 24, 10)
    background Frame("gui/panel_small.png", 14, 14, 14, 14)

style hud_day:
    font phut59_font("title")
    size 24
    color "#e0c07f"
    kerning 2.0

style hud_sub:
    font phut59_font("ui")
    size 16
    color "#9a917e"
    kerning 1.5

## ----------------------------------------------------------------------------
## Thẻ chương: một tờ biên lai trên nền đen
## ----------------------------------------------------------------------------
transform card_in:
    alpha 0.0 yoffset 24
    easein 1.0 alpha 1.0 yoffset 0

screen chapter_card(n, title, sub):
    zorder 150
    modal True
    add Solid("#07080a")
    add "images/fx/vignette.png"
    frame at card_in:
        style "card_frame"
        vbox:
            xalign 0.5
            spacing 10
            text ("BIÊN LAI SỐ %02d" % n) style "card_kicker"
            add Solid("#b08d57", xysize=(520, 2)) xalign 0.5
            null height 10
            text ("Chương %d" % n) style "card_num"
            text title style "card_title"
            null height 12
            text sub style "card_sub"
            null height 18
            hbox:
                xalign 0.5
                spacing 10
                for i in range(1, 8):
                    if i < day:
                        text "◆" style "card_pip" color "#6d5a3a"
                    elif i == day:
                        text "◆" style "card_pip" color "#e0c07f"
                    else:
                        text "◇" style "card_pip" color "#4a4438"

style card_frame:
    xalign 0.5 yalign 0.48
    xminimum 760
    padding (70, 50, 70, 50)
    background Frame("gui/frame.png", 40, 40, 40, 40)

style card_kicker:
    font phut59_font("mono")
    size 22
    color "#b08d57"
    kerning 6.0
    xalign 0.5

style card_num:
    font phut59_font("ui")
    size 26
    color "#9a917e"
    kerning 3.0
    xalign 0.5

style card_title:
    font phut59_font("title")
    size 64
    color "#f1e6cc"
    xalign 0.5
    textalign 0.5
    outlines [(2, "#00000088", 0, 2)]

style card_sub:
    font phut59_font("ui")
    size 24
    color "#c9a86a"
    italic True
    xalign 0.5

style card_pip:
    size 22

label chapter_card(n, title, sub, d=None):
    if d is not None:
        $ day = d
    $ chapter_no = n
    $ chapter_name = title
    $ save_name = "Chương %d · %s" % (n, title)
    $ hud_on = False
    window hide
    show screen chapter_card(n, title, sub)
    with Dissolve(1.0)
    play sound tick
    pause 2.6
    return

label chapter_card_out:
    hide screen chapter_card
    $ hud_on = not persistent.hide_hud
    with Dissolve(1.2)
    return

## ----------------------------------------------------------------------------
## Máy chẩn đoán ma lực: màn hình CRT nhỏ góc trên phải
## ----------------------------------------------------------------------------
transform crt_in:
    alpha 0.0 zoom 0.96
    easein 0.25 alpha 1.0 zoom 1.0

transform crt_jitter:
    block:
        pause 2.0
        linear 0.03 xoffset 3
        linear 0.03 xoffset -2
        linear 0.03 xoffset 0
        pause 3.1
        repeat

screen diag(lines, tone="cyan"):
    zorder 20
    $ col = { "cyan": "#9ff5d0", "red": "#ff8f86", "white": "#f6ecd2" }.get(tone, "#9ff5d0")
    frame at crt_in:
        style "diag_frame"
        fixed:
            fit_first True
            vbox at crt_jitter:
                spacing 6
                text "MÁY CHẨN ĐOÁN MA LỰC · KÊNH 00" style "diag_head"
                null height 4
                for l in lines:
                    text l style "diag_line" color col substitute False slow_cps 55
            add Transform(Tile("images/fx/scanlines.png"), alpha=0.5)

style diag_frame:
    xalign 0.97 ypos 40
    xmaximum 860
    padding (34, 26, 34, 26)
    background Frame("gui/frame.png", 40, 40, 40, 40)

style diag_head:
    font phut59_font("mono")
    size 15
    color "#6f8a7c"
    kerning 3.0

style diag_line:
    font phut59_font("mono")
    size 25
    outlines [(3, "#9ff5d022", 0, 0)]

## ----------------------------------------------------------------------------
## Giấy tờ: công văn / biên lai hiện giữa màn hình
## ----------------------------------------------------------------------------
transform paper_in:
    alpha 0.0 yoffset -20 rotate -1.5
    easein 0.5 alpha 1.0 yoffset 0 rotate -1.0

screen paper_doc(title, lines):
    zorder 18
    frame at paper_in:
        style "paper_frame"
        vbox:
            spacing 14
            text title style "paper_title" substitute False
            add Solid("#7a2a2a66", xysize=(780, 2))
            for l in lines:
                text l style "paper_line" substitute False

style paper_frame:
    xalign 0.5 ypos 70
    xsize 880
    padding (50, 40, 50, 44)
    background Frame("gui/namebox.png", 58, 12, 28, 12)

style paper_title:
    font phut59_font("title")
    size 30
    color "#3a1a12"
    kerning 1.5

style paper_line:
    font phut59_font("body")
    size 28
    color "#2b2418"

## ----------------------------------------------------------------------------
## Thông báo biên lai mới
## ----------------------------------------------------------------------------
transform toast_slide:
    xoffset 460 alpha 0.0
    easein 0.45 xoffset 0 alpha 1.0
    pause 3.2
    easeout 0.5 xoffset 460 alpha 0.0

screen ledger_toast(item, status, new=True):
    zorder 120
    frame at toast_slide:
        style "toast_frame"
        vbox:
            spacing 2
            text ("BIÊN LAI MỚI" if new else "CẬP NHẬT BIÊN LAI") style "toast_kicker"
            text item style "toast_item"
            text ("Tình trạng: " + status) style "toast_status"
    timer 4.3 action Hide("ledger_toast")

style toast_frame:
    xalign 1.0 ypos 120
    xoffset -30
    padding (84, 16, 34, 16)
    background Frame("gui/button/choice_idle_background.png", 112, 22, 60, 22)

style toast_kicker:
    font phut59_font("mono")
    size 15
    color "#7a2a2a"
    kerning 3.0

style toast_item:
    font phut59_font("title")
    size 26
    color "#2b2418"

style toast_status:
    font phut59_font("ui")
    size 19
    color "#1d2b6e"
    italic True
