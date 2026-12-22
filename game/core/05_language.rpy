## =============================================================================
##  Song ngữ Việt / Anh.
##  Tiếng Việt là ngôn ngữ gốc (None); bản tiếng Anh nằm trong game/tl/english/.
## =============================================================================

default persistent.lang_chosen = False

init -5 python:

    def tr(s):
        """Dịch một chuỗi theo ngôn ngữ đang chọn (dùng cho chuỗi ghép bằng %)."""
        return renpy.translate_string(s) if s else s

    def _ltext(st, at, s, **kw):
        return Text(renpy.translate_string(s), substitute=False, **kw), None

    def LText(s, **kw):
        """Text dùng trong image/CG: tự đổi theo ngôn ngữ."""
        return DynamicDisplayable(_ltext, s, **kw)

    def l10n_save_name(name):
        """save_name được lưu bằng tiếng Việt: 'Ngày N · Tên chương'."""
        import re
        m = re.match(r"^Ngày (\d+) · (.+)$", name or "")
        if not m:
            return name
        return tr("Ngày %d · %s") % (int(m.group(1)), tr(m.group(2)))

## Lần chạy đầu tiên: chọn ngôn ngữ. Sau đó đổi ở sảnh chính hoặc Thiết lập.
label splashscreen:
    if not persistent.lang_chosen:
        scene black
        call screen language_select
        $ persistent.lang_chosen = True
    return

screen language_select():
    add Solid("#07080a")
    add "images/fx/vignette.png"
    vbox:
        xalign 0.5 yalign 0.48
        spacing 26
        text "NGÔN NGỮ · LANGUAGE" style "card_kicker"
        add Solid("#b08d57", xysize=(520, 2)) xalign 0.5
        null height 10
        textbutton "Tiếng Việt" style "lang_button" action [Language(None), Return(True)]
        textbutton "English" style "lang_button" action [Language("english"), Return(True)]

style lang_button:
    xalign 0.5
    xminimum 420
    padding (24, 14, 24, 14)
    hover_background Frame(Solid("#b08d5733"), 0, 0)
    hover_sound "audio/sfx/ui_hover.wav"
    activate_sound "audio/sfx/ui_click.wav"

style lang_button_text:
    font phut59_font("title")
    size 44
    xalign 0.5
    idle_color "#d6ccb6"
    hover_color "#fff1cc"

style mm_lang_button:
    xminimum 0
    xmaximum None
    padding (10, 6, 10, 6)
    hover_sound "audio/sfx/ui_hover.wav"
    activate_sound "audio/sfx/ui_click.wav"

style mm_lang_button_text:
    font phut59_font("ui")
    size 22
    idle_color "#7d7462"
    hover_color "#fff1cc"
    selected_color "#e0c07f"
