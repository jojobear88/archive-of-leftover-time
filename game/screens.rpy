################################################################################
## PHÚT THỨ 59 — Giao diện
## Chủ đề: tiệm cầm đồ magitech dưới hầm. Đồng thau xỉn, giấy biên lai ngả vàng,
## mực xanh của sổ, màn hình chẩn đoán xanh lục và chiếc đồng hồ kẹt ở phút 59.
################################################################################

init offset = -1

define C_BRASS   = "#b08d57"
define C_BRASS_L = "#e0c07f"
define C_PARCH   = "#dccba3"
define C_INK     = "#2b2418"
define C_INKBLUE = "#1d2b6e"
define C_DIM     = "#9a917e"
define C_TEXT    = "#ebe3d2"

################################################################################
## Styles cơ bản
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")

style button:
    properties gui.button_properties("button")
    hover_sound "audio/sfx/ui_hover.wav"
    activate_sound "audio/sfx/ui_click.wav"

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5

style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")

style bar:
    ysize 12
    left_bar Solid(C_BRASS)
    right_bar Solid("#262b31")

style vbar:
    xsize 12
    top_bar Solid("#262b31")
    bottom_bar Solid(C_BRASS)

style scrollbar:
    ysize 10
    base_bar Solid("#1c2024")
    thumb Solid(C_BRASS)
    unscrollable gui.unscrollable

style vscrollbar:
    xsize 10
    base_bar Solid("#1c2024")
    thumb Solid(C_BRASS)
    hover_thumb Solid(C_BRASS_L)
    unscrollable gui.unscrollable

style slider:
    ysize 34
    left_bar Fixed(Solid(C_BRASS, ysize=6, yalign=0.5))
    right_bar Fixed(Solid("#3a3f45", ysize=6, yalign=0.5))
    left_gutter 0
    right_gutter 0
    thumb Solid(C_BRASS_L, xsize=10, ysize=34)
    hover_thumb Solid("#fff1cc", xsize=10, ysize=34)
    thumb_offset 5
    bar_vertical False

style vslider:
    xsize 34
    top_bar Solid("#3a3f45")
    bottom_bar Solid(C_BRASS)
    thumb Solid(C_BRASS_L, xsize=34, ysize=10)
    thumb_offset 5

style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", 40, 40, 40, 40)


################################################################################
## Say screen
################################################################################

screen say(who, what):

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what"

    ## Chân dung bên của Kraft nằm ở khoảng lề trái của khung thoại.
    if not renpy.variant("small"):
        add SideImage() xpos 52 yalign 1.0 yoffset -28


init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label

style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height
    background Image("gui/textbox.png", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    ypos gui.name_ypos
    ysize gui.namebox_height
    xminimum 230
    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5
    color C_INK
    kerning 1.0

style say_dialogue:
    properties gui.text_properties("dialogue")
    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos
    line_spacing 8
    adjust_spacing False
    outlines [(2, "#00000066", 0, 1)]


################################################################################
## Input screen
################################################################################

screen input(prompt):
    style_prefix "input"

    window:
        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


################################################################################
## Choice screen: những mảnh biên lai có lỗ bấm
################################################################################

transform choice_appear(i):
    alpha 0.0 xoffset -30
    pause (0.08 * i)
    easein 0.35 alpha 1.0 xoffset 0

screen choice(items):
    style_prefix "choice"

    add Solid("#0000007a")

    vbox:
        text "— CHỌN MỘT DÒNG ĐỂ GHI VÀO SỔ —" style "choice_header"
        null height 10
        for n, i in enumerate(items):
            button at choice_appear(n):
                action i.action
                hbox:
                    spacing 26
                    text ("%02d" % (n + 1)) style "choice_num"
                    text i.caption style "choice_button_text"

style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    yalign 0.42
    spacing gui.choice_spacing

style choice_header:
    font phut59_font("mono")
    size 18
    color C_BRASS
    kerning 4.0
    xalign 0.5

style choice_button is default:
    properties gui.button_properties("choice_button")
    xsize gui.choice_button_width
    hover_sound "audio/sfx/ui_hover.wav"
    activate_sound "audio/sfx/pen.wav"

style choice_button_text is default:
    properties gui.text_properties("choice_button")
    font phut59_font("body")
    size 29
    xmaximum 820
    yalign 0.5

style choice_num:
    font phut59_font("mono")
    size 22
    yalign 0.5
    idle_color "#7a2a2a"
    hover_color C_INKBLUE


################################################################################
## Quick menu
################################################################################

screen quick_menu():

    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"
            xalign 0.985
            yalign 0.995
            spacing 6

            textbutton _("Lùi") action Rollback()
            text "·" style "quick_sep"
            textbutton _("Nhật ký") action ShowMenu('history')
            text "·" style "quick_sep"
            textbutton _("Sổ biên lai") action ShowMenu('ledger')
            text "·" style "quick_sep"
            textbutton _("Tua") action Skip() alternate Skip(fast=True, confirm=True)
            text "·" style "quick_sep"
            textbutton _("Tự động") action Preference("auto-forward", "toggle")
            text "·" style "quick_sep"
            textbutton _("Lưu") action ShowMenu('save')
            text "·" style "quick_sep"
            textbutton _("L.nhanh") action QuickSave()
            text "·" style "quick_sep"
            textbutton _("T.nhanh") action QuickLoad()
            text "·" style "quick_sep"
            textbutton _("Thiết lập") action ShowMenu('preferences')

init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_button is default
style quick_button_text is button_text

style quick_button:
    properties gui.button_properties("quick_button")
    padding (4, 2, 4, 2)
    hover_sound "audio/sfx/ui_hover.wav"
    activate_sound "audio/sfx/ui_click.wav"

style quick_button_text:
    properties gui.text_properties("quick_button")
    font phut59_font("ui")
    size 19
    idle_color "#857c6b"
    hover_color C_BRASS_L
    selected_color C_BRASS_L

style quick_sep:
    size 19
    color "#4f483c"
    yalign 0.5


################################################################################
## Navigation (menu trong game)
################################################################################

screen navigation():

    vbox:
        xpos 70
        ypos 60
        spacing 0
        text "PHÚT THỨ 59" style "nav_logo"
        text "Kho Lưu Trữ Của Những Giờ Thừa" style "nav_logo_sub"

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.55

        spacing gui.navigation_spacing

        if main_menu:
            textbutton _("Mở ca trực") action Start()
        else:
            textbutton _("Nhật ký thoại") action ShowMenu("history")
            textbutton _("Sổ biên lai") action ShowMenu("ledger")
            textbutton _("Lưu biên lai") action ShowMenu("save")

        textbutton _("Lục sổ cũ") action ShowMenu("load")
        textbutton _("Thiết lập") action ShowMenu("preferences")
        textbutton _("Kho lưu trữ") action ShowMenu("gallery")

        if _in_replay:
            textbutton _("Kết thúc hồi tưởng") action EndReplay(confirm=True)
        elif not main_menu:
            textbutton _("Về sảnh chính") action MainMenu()

        textbutton _("Về tiệm") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
            textbutton _("Trợ giúp") action ShowMenu("help")

        if renpy.variant("pc"):
            textbutton _("Rời ca") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")
    left_padding 22
    ypadding 8
    hover_background Frame(Solid("#b08d5722"), 0, 0)
    selected_background Frame(Solid("#b08d5733"), 0, 0)
    hover_foreground Solid(C_BRASS, xsize=4)
    selected_foreground Solid(C_BRASS_L, xsize=4)

style navigation_button_text:
    properties gui.text_properties("navigation_button")
    font phut59_font("ui")
    size 30
    idle_color C_DIM
    hover_color C_BRASS_L
    selected_color "#fff4dc"

style nav_logo:
    font phut59_font("title")
    size 38
    color C_BRASS_L
    kerning 4.0

style nav_logo_sub:
    font phut59_font("ui")
    size 18
    color "#7d7462"
    italic True


################################################################################
## Main Menu: sảnh chờ của tiệm cầm đồ
################################################################################

transform mm_hand_stuck:
    transform_anchor True
    xanchor 0.5 yanchor 1.0 xpos 320 ypos 320
    rotate 354
    block:
        pause 0.94
        linear 0.04 rotate 355.4
        linear 0.12 rotate 354
        repeat

transform mm_hand_free:
    transform_anchor True
    xanchor 0.5 yanchor 1.0 xpos 320 ypos 320
    rotate 354
    pause 1.2
    ease 2.0 rotate 360
    block:
        linear 60.0 rotate 720
        repeat

transform mm_clock_breathe:
    alpha 0.0
    easein 2.5 alpha 0.55
    block:
        ease 4.0 alpha 0.45
        ease 4.0 alpha 0.6
        repeat

transform mm_title_in:
    alpha 0.0 xoffset -30
    easein 1.6 alpha 1.0 xoffset 0

transform mm_entry_in(i):
    alpha 0.0 xoffset -20
    pause (0.6 + 0.09 * i)
    easein 0.45 alpha 1.0 xoffset 0

transform mm_glitch:
    alpha 0.8
    block:
        pause 2.2
        linear 0.04 xoffset 5 alpha 0.3
        linear 0.04 xoffset -3 alpha 1.0
        linear 0.04 xoffset 0 alpha 0.8
        pause 3.4
        repeat

screen mm_entry(n, label, action):
    button at mm_entry_in(n):
        style "mm_entry"
        action action
        hbox:
            spacing 22
            text ("%02d" % n) style "mm_entry_num"
            text label style "mm_entry_text"

screen main_menu():

    tag menu

    add "mm_bg"
    add "fx dust"
    add "gui/overlay/main_menu.png"
    add Solid("#0b0d10cc", xsize=820)
    add Solid("#b08d5799", xsize=2, ysize=900, xpos=820, yalign=0.5)

    add "mm_clock" at mm_clock_breathe:
        xanchor 0.5 yanchor 0.5 xpos 1390 ypos 520

    vbox at mm_title_in:
        xpos 110
        ypos 110
        spacing 4
        text "KHO LƯU TRỮ CỦA NHỮNG GIỜ THỪA" style "mm_kicker"
        text "Phút Thứ 59{#title}" style "mm_title"
        text "Tiệm cầm đồ ký ức · Ga Trung Chuyển Số 0" style "mm_sub"

    vbox:
        xpos 110
        ypos 470
        spacing 2

        use mm_entry(1, _("Mở ca trực"), Start())
        $ last = renpy.newest_slot(r"\d+|quick-\d+|auto-\d+")
        if last is not None:
            use mm_entry(2, _("Tiếp tục ca trực"), FileLoad(last, slot=True))
        else:
            use mm_entry(2, _("Tiếp tục ca trực"), None)
        use mm_entry(3, _("Lục sổ cũ"), ShowMenu("load"))
        use mm_entry(4, _("Kho lưu trữ"), ShowMenu("gallery"))
        use mm_entry(5, _("Thiết lập"), ShowMenu("preferences"))
        use mm_entry(6, _("Về tiệm"), ShowMenu("about"))
        if renpy.variant("pc"):
            use mm_entry(7, _("Rời ca"), Quit(confirm=False))

    if "true" in persistent.endings:
        text "SIGNATURE_VERIFIED · ARCHIVE_CLOSED" style "mm_status" color "#e8c98a"
    else:
        text "ERR_SYNC: 59m → 00m  |  BUFFER_OVERFLOW: DUPLICATE_ECHO" style "mm_status" at mm_glitch

    if persistent.loops:
        text ("ECHO_COUNT +%d" % persistent.loops) style "mm_loops" at mm_glitch

    hbox:
        xpos 110 ypos 955
        spacing 8
        style_prefix "mm_lang"
        textbutton "Tiếng Việt" action Language(None)
        textbutton "English" action Language("english")

    text "v[config.version]" style "mm_version"

style mm_kicker:
    font phut59_font("mono")
    size 20
    color C_BRASS
    kerning 5.0

style mm_title:
    font phut59_font("title")
    size 112
    color "#f3e8cf"
    outlines [(3, "#00000099", 0, 3)]

style mm_sub:
    font phut59_font("body")
    size 28
    italic True
    color "#b7ab92"

style mm_entry:
    xminimum 560
    padding (18, 9, 18, 9)
    hover_background Frame(Solid("#b08d571e"), 0, 0)
    hover_foreground Solid(C_BRASS, xsize=4)
    insensitive_foreground None
    hover_sound "audio/sfx/ui_hover.wav"
    activate_sound "audio/sfx/ui_click.wav"

style mm_entry_num:
    font phut59_font("mono")
    size 22
    yalign 0.5
    idle_color "#6d6250"
    hover_color C_BRASS_L
    insensitive_color "#3e3a33"

style mm_entry_text:
    font phut59_font("ui")
    size 36
    yalign 0.5
    idle_color "#d6ccb6"
    hover_color "#fff1cc"
    insensitive_color "#57524a"

style mm_status:
    font phut59_font("mono")
    size 18
    color "#7fd6b4"
    xanchor 0.5 xpos 1390 ypos 900

style mm_loops:
    font phut59_font("mono")
    size 18
    color "#ff8f86"
    xanchor 0.5 xpos 1390 ypos 932

style mm_version:
    font phut59_font("mono")
    size 16
    color "#5a5448"
    xpos 110 yalign 0.97


################################################################################
## Game Menu
################################################################################

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    if main_menu:
        add "mm_bg"
    add "gui/overlay/game_menu.png"

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Chừa chỗ cho navigation.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            spacing spacing

                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        spacing spacing

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("‹  Trở lại"):
        style "return_button"
        action Return()

    vbox:
        xpos 510
        ypos 52
        spacing 6
        text "SỔ CÁI · GA TRUNG CHUYỂN SỐ 0" style "game_menu_kicker"
        label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180
    background None

style game_menu_navigation_frame:
    xsize 450
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 60
    top_margin 15

style game_menu_viewport:
    xsize 1350

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_kicker:
    font phut59_font("mono")
    size 16
    color "#7d6f55"
    kerning 4.0

style game_menu_label:
    ysize 90

style game_menu_label_text:
    font phut59_font("title")
    size 58
    color "#f1e6cc"
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


################################################################################
## About
################################################################################

screen about():

    tag menu

    use game_menu(_("Về tiệm"), scroll="viewport"):

        style_prefix "about"

        vbox:
            spacing 18
            xmaximum 1180

            label "[config.name!t]"
            text _("Phiên bản [config.version!t]") style "about_small"
            add Solid("#b08d5766", xysize=(900, 2))

            ## gui.about thường được đặt trong options.rpy.
            if gui.about:
                text "[gui.about!t]"

            null height 10
            text _("Nhân vật") style "about_head"
            text _("{b}Kraft{/b} — chủ tiệm cầm đồ ký ức, thợ hiệu chuẩn di vật ở Ga Số 0.\n{b}Mara{/b} — thợ lặn vận tải tuyến ngầm.  ·  {b}Tarek{/b} — trinh sát không phận cũ.\n{b}Vespera{/b} — người thu hồi di vật.  ·  {b}Borin{/b} — cựu thợ rèn, người gác cổng.\n{b}Kosu & Jinpei{/b} — hai nhà thám hiểm trẻ (cameo).")

            null height 10
            text _("Được tạo bằng {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]") style "about_small"


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    font phut59_font("title")
    size 44
    color C_BRASS_L

style about_head:
    font phut59_font("mono")
    size 20
    color C_BRASS
    kerning 4.0

style about_small:
    size 22
    color "#8f8672"


################################################################################
## Load and Save: mỗi slot là một tờ biên lai
################################################################################

screen save():

    tag menu

    use file_slots(_("Lưu biên lai"))


screen load():

    tag menu

    use file_slots(_("Lục sổ cũ"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Trang {}"), auto=_("Tự động lưu"), quick=_("Lưu nhanh"))

    use game_menu(title):

        fixed:

            order_reverse True

            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.45

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        action FileAction(slot)

                        has vbox

                        add FileScreenshot(slot) xalign 0.5 ypos 0

                        null height 28

                        text (tr("BIÊN LAI #%02d") % slot) style "slot_code"

                        text FileTime(slot, format=_("{#file_time}%d/%m/%Y · %H:%M"), empty=_("— còn trống —")):
                            style "slot_time_text"

                        text l10n_save_name(FileSaveName(slot)):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            hbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                spacing gui.page_spacing

                textbutton _("‹") action FilePagePrevious()
                key "save_page_prev" action FilePagePrevious()

                if config.has_autosave:
                    textbutton _("{#auto_page}A") action FilePage("auto")

                if config.has_quicksave:
                    textbutton _("{#quick_page}Q") action FilePage("quick")

                for page in range(1, 10):
                    textbutton "[page]" action FilePage(page)

                textbutton _("›") action FilePageNext()
                key "save_page_next" action FilePageNext()



style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5
    xalign 0.5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    font phut59_font("mono")
    size 22
    color C_BRASS
    hover_color C_BRASS_L
    kerning 3.0

style page_button:
    padding (14, 6, 14, 6)
    hover_background Frame(Solid("#b08d5722"), 0, 0)

style page_button_text:
    font phut59_font("mono")
    size 24
    idle_color "#7d7462"
    hover_color C_BRASS_L
    selected_color "#fff4dc"

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.text_properties("slot_button")

style slot_code:
    font phut59_font("mono")
    size 18
    color "#7a2a2a"
    kerning 3.0
    xalign 0.5

style slot_time_text:
    font phut59_font("ui")
    size 19
    color "#3a3022"
    xalign 0.5

style slot_name_text:
    font phut59_font("body")
    size 19
    italic True
    color C_INKBLUE
    xalign 0.5


################################################################################
## Preferences
################################################################################

screen preferences():

    tag menu

    use game_menu(_("Thiết lập"), scroll="viewport"):

        vbox:
            spacing 30

            hbox:
                box_wrap True
                spacing 70

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("Hiển thị")
                        textbutton _("Cửa sổ") action Preference("display", "window")
                        textbutton _("Toàn màn hình") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Tua")
                    textbutton _("Cả đoạn chưa đọc") action Preference("skip", "toggle")
                    textbutton _("Sau lựa chọn") action Preference("after choices", "toggle")
                    textbutton _("Hiệu ứng chuyển") action InvertSelected(Preference("transitions", "toggle"))

                vbox:
                    style_prefix "check"
                    label _("Khung thoại")
                    textbutton _("Ẩn HUD ngày") action ToggleVariable("persistent.hide_hud", True, False)

                vbox:
                    style_prefix "radio"
                    label "Ngôn ngữ · Language"
                    textbutton "Tiếng Việt" action Language(None)
                    textbutton "English" action Language("english")

            null height 10

            hbox:
                style_prefix "slider"
                box_wrap True
                spacing 90

                vbox:

                    label _("Tốc độ chữ")

                    bar value Preference("text speed")

                    label _("Thời gian tự động")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("Nhạc")

                        hbox:
                            bar value Preference("music volume")

                    label _("Âm nền tầng hầm")

                    hbox:
                        bar value Preference("mixer ambient volume")

                    if config.has_sound:

                        label _("Hiệu ứng")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Thử") action Play("sound", config.sample_sound)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Tắt toàn bộ âm thanh"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"

default persistent.hide_hud = False

style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 6

style pref_label_text:
    font phut59_font("mono")
    size 20
    color C_BRASS
    kerning 3.0
    yalign 1.0

style pref_vbox:
    xsize 380

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    left_padding 40
    foreground Text("◇", size=24, color="#6d6250", yalign=0.5, xpos=8)
    selected_foreground Text("◆", size=24, color=C_BRASS_L, yalign=0.5, xpos=8)

style radio_button_text:
    properties gui.text_properties("radio_button")
    idle_color C_DIM
    hover_color C_BRASS_L
    selected_color "#fff4dc"

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    left_padding 40
    foreground Text("☐", size=26, color="#6d6250", yalign=0.5, xpos=6)
    selected_foreground Text("☒", size=26, color=C_BRASS_L, yalign=0.5, xpos=6)

style check_button_text:
    properties gui.text_properties("check_button")
    idle_color C_DIM
    hover_color C_BRASS_L
    selected_color "#fff4dc"

style slider_slider:
    xsize 520

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_button_text:
    properties gui.text_properties("slider_button")

style slider_vbox:
    xsize 675


################################################################################
## History
################################################################################

screen history():

    tag menu

    ## Tránh dự đoán màn hình này vì nó có thể rất lớn.
    predict False

    use game_menu(_("Nhật ký thoại"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        for h in _history_list:

            window:

                ## Bố cục đúng nếu history_height là None.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## Lấy màu từ thuộc tính who_color của Character.
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("Chưa có dòng nào được ghi lại.")


## Thẻ được phép hiển thị trong màn hình lịch sử.
define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height
    bottom_padding 22

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign
    font phut59_font("title")
    size 24
    color C_BRASS_L
    outlines [(2, "#c9b48a", 0, 0)]

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")
    size 26
    color "#d6ccb6"

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


################################################################################
## Sổ biên lai (codex kỷ vật)
################################################################################

screen ledger():

    tag menu

    default sel = None

    $ keys = ledger_sorted()
    if sel is None and keys:
        $ sel = keys[-1]

    use game_menu(_("Sổ biên lai")):

        hbox:
            spacing 40

            ## Cột trái: danh sách biên lai
            vbox:
                xsize 470
                spacing 8
                text (tr("%d / %d biên lai đã ghi") % (len(keys), len(LEDGER_DB))) style "ledger_count"
                null height 6
                viewport:
                    ysize 640
                    mousewheel True
                    scrollbars "vertical"
                    vbox:
                        spacing 8
                        for key in keys:
                            $ e = LEDGER_DB[key]
                            button:
                                style "ledger_entry"
                                action SetScreenVariable("sel", key)
                                selected (sel == key)
                                vbox:
                                    spacing 0
                                    text e["code"] style "ledger_entry_code"
                                    text e["item"] style "ledger_entry_item"
                        if not keys:
                            text _("Sổ còn trắng. Chưa có ai ghé tiệm.") style "ledger_empty"

            ## Cột phải: tờ biên lai chi tiết
            if sel is not None and sel in ledger:
                $ e = LEDGER_DB[sel]
                $ st = ledger[sel]
                frame:
                    style "ledger_paper"
                    vbox:
                        spacing 14
                        hbox:
                            xfill True
                            text "BIÊN LAI KÝ GỬI" style "ledger_paper_kicker"
                            text e["code"] style "ledger_paper_code" xalign 1.0
                        add Solid("#7a2a2a55", xysize=(740, 2))
                        text e["item"] style "ledger_paper_title"
                        hbox:
                            spacing 12
                            text "Người gửi:" style "ledger_field"
                            text e["sender"] style "ledger_value"
                        hbox:
                            spacing 12
                            text "Tình trạng:" style "ledger_field"
                            text st["status"] style "ledger_status"
                        null height 6
                        text e["desc"] style "ledger_desc"
                        if st.get("note"):
                            null height 4
                            text st["note"] style "ledger_note"

style ledger_count:
    font phut59_font("mono")
    size 18
    color "#7d6f55"
    kerning 2.0

style ledger_empty:
    italic True
    color "#7d7462"
    size 24

style ledger_entry:
    xsize 460
    padding (88, 12, 20, 12)
    background Frame("gui/button/choice_idle_background.png", 112, 22, 60, 22)
    hover_background Frame("gui/button/choice_hover_background.png", 112, 22, 60, 22)
    selected_background Frame("gui/button/choice_hover_background.png", 112, 22, 60, 22)
    hover_sound "audio/sfx/ui_hover.wav"
    activate_sound "audio/sfx/page.wav"

style ledger_entry_code:
    font phut59_font("mono")
    size 15
    color "#7a2a2a"
    kerning 2.0

style ledger_entry_item:
    font phut59_font("title")
    size 24
    idle_color "#2b2418"
    hover_color "#1d2b6e"
    selected_color "#1d2b6e"

style ledger_paper:
    xsize 840
    padding (70, 46, 60, 46)
    background Frame("gui/namebox.png", 58, 12, 28, 12)

style ledger_paper_kicker:
    font phut59_font("mono")
    size 18
    color "#7a2a2a"
    kerning 4.0

style ledger_paper_code:
    font phut59_font("mono")
    size 18
    color "#5a4a30"

style ledger_paper_title:
    font phut59_font("title")
    size 40
    color "#2b2418"

style ledger_field:
    font phut59_font("ui")
    size 22
    color "#6a5a3c"
    min_width 140

style ledger_value:
    font phut59_font("body")
    size 24
    color "#2b2418"
    xmaximum 560

style ledger_status:
    font phut59_font("body")
    size 24
    italic True
    color "#1d2b6e"
    xmaximum 560

style ledger_desc:
    font phut59_font("body")
    size 25
    color "#3a3022"
    line_spacing 6

style ledger_note:
    font phut59_font("body")
    size 24
    italic True
    color "#1d2b78"
    line_spacing 4


################################################################################
## Kho lưu trữ (phòng trưng bày CG + các kết thúc)
################################################################################

screen gallery():

    tag menu

    use game_menu(_("Kho lưu trữ"), scroll="viewport"):

        vbox:
            spacing 24

            $ seen = len([c for c, _n in GALLERY_CGS if renpy.seen_image(c)])
            text (tr("%d / %d khung ký ức đã được lưu") % (seen, len(GALLERY_CGS))) style "ledger_count"

            vpgrid:
                cols 3
                spacing 24
                for img, name in GALLERY_CGS:
                    if renpy.seen_image(img):
                        button:
                            style "gal_button"
                            action Show("gal_view", img=img, name=name)
                            vbox:
                                spacing 8
                                fixed:
                                    xysize (384, 216)
                                    add Transform(Transform(img, crop=(0, 0, 1920, 1080)), zoom=0.2)
                                text name style "gal_name"
                    else:
                        frame:
                            style "gal_locked"
                            vbox:
                                xalign 0.5 yalign 0.5
                                spacing 6
                                text "◇" style "gal_lock_icon"
                                text _("CHƯA LƯU TRỮ") style "gal_lock_text"

            null height 6
            text _("KẾT THÚC") style "about_head"
            hbox:
                spacing 30
                text ("◆ Những giờ thừa được trả lại" if "true" in persistent.endings else "◇ ???") style "gal_end"
                text ("◆ Ca trực thứ tám" if "loop" in persistent.endings else "◇ ???") style "gal_end"


screen gal_view(img, name):
    modal True
    zorder 200
    add Solid("#000")
    add img
    frame:
        style "gal_caption"
        text name style "gal_caption_text"
    button:
        xfill True yfill True
        background None
        action Hide("gal_view")
    key "game_menu" action Hide("gal_view")

style gal_button:
    padding (10, 10, 10, 10)
    background Frame("gui/frame.png", 40, 40, 40, 40)
    hover_background Frame(Solid("#b08d5744"), 0, 0)
    hover_sound "audio/sfx/ui_hover.wav"
    activate_sound "audio/sfx/ui_click.wav"

style gal_locked:
    xysize (404, 270)
    background Frame(Solid("#14171a"), 0, 0)

style gal_lock_icon:
    size 40
    color "#4a4438"
    xalign 0.5

style gal_lock_text:
    font phut59_font("mono")
    size 18
    color "#4a4438"
    kerning 4.0
    xalign 0.5

style gal_name:
    font phut59_font("body")
    size 21
    italic True
    color "#c9bda2"
    xalign 0.5

style gal_end:
    font phut59_font("ui")
    size 26
    color "#c9bda2"

style gal_caption:
    xalign 0.5 yalign 0.96
    padding (40, 12, 40, 12)
    background Frame(Solid("#000000aa"), 0, 0)

style gal_caption_text:
    font phut59_font("body")
    size 26
    italic True
    color "#e8dcc2"


################################################################################
## Help
################################################################################

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Trợ giúp"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                textbutton _("Bàn phím") action SetScreenVariable("device", "keyboard")
                textbutton _("Chuột") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Tay cầm") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Đọc tiếp / chọn.")

    hbox:
        label _("Space")
        text _("Đọc tiếp, bỏ qua lựa chọn.")

    hbox:
        label _("Phím mũi tên")
        text _("Di chuyển giữa các nút.")

    hbox:
        label _("Escape")
        text _("Mở menu trong game.")

    hbox:
        label _("Ctrl")
        text _("Giữ để tua.")

    hbox:
        label _("Tab")
        text _("Bật/tắt tua.")

    hbox:
        label _("Page Up")
        text _("Lùi về câu trước.")

    hbox:
        label _("Page Down")
        text _("Tiến tới câu sau.")

    hbox:
        label "H"
        text _("Ẩn khung thoại.")

    hbox:
        label "S"
        text _("Chụp màn hình.")

    hbox:
        label "V"
        text _("Bật/tắt {a=https://www.renpy.org/l/voicing}đọc màn hình{/a}.")

    hbox:
        label "Shift+A"
        text _("Mở menu trợ năng.")


screen mouse_help():

    hbox:
        label _("Chuột trái")
        text _("Đọc tiếp / chọn.")

    hbox:
        label _("Chuột giữa")
        text _("Ẩn khung thoại.")

    hbox:
        label _("Chuột phải")
        text _("Mở menu trong game.")

    hbox:
        label _("Lăn lên")
        text _("Lùi về câu trước.")

    hbox:
        label _("Lăn xuống")
        text _("Tiến tới câu sau.")


screen gamepad_help():

    hbox:
        label _("Cò phải\nA/Bottom")
        text _("Đọc tiếp / chọn.")

    hbox:
        label _("Cò trái\nVai trái")
        text _("Lùi về câu trước.")

    hbox:
        label _("Vai phải")
        text _("Tiến tới câu sau.")

    hbox:
        label _("D-Pad, cần analog")
        text _("Di chuyển giữa các nút.")

    hbox:
        label _("Start, Guide, B/Right")
        text _("Mở menu trong game.")

    hbox:
        label _("Y/Top")
        text _("Ẩn khung thoại.")

    textbutton _("Hiệu chỉnh") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.text_properties("help_button")
    idle_color C_DIM
    hover_color C_BRASS_L
    selected_color "#fff4dc"

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0
    color C_BRASS_L


################################################################################
## Confirm
################################################################################

screen confirm(message, yes_action, no_action):

    modal True

    zorder 200

    style_prefix "confirm"

    add Solid("#000000b0")

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 40

            text "XÁC NHẬN" style "confirm_kicker"

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("Đồng ý") action yes_action
                textbutton _("Hủy") action no_action

    ## Chuột phải và escape = "Hủy".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame("gui/frame.png", gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5
    xminimum 760

style confirm_kicker:
    font phut59_font("mono")
    size 18
    color C_BRASS
    kerning 5.0
    xalign 0.5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"
    size 32
    color "#efe5cf"

style confirm_button:
    properties gui.button_properties("confirm_button")
    padding (24, 8, 24, 8)
    hover_background Frame(Solid("#b08d5730"), 0, 0)

style confirm_button_text:
    properties gui.text_properties("confirm_button")
    size 30
    idle_color C_DIM
    hover_color C_BRASS_L


################################################################################
## Skip indicator
################################################################################

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("Đang tua thời gian")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos + 100
    xpos 34
    background Frame("gui/panel_small.png", 14, 14, 14, 14)
    padding (24, 12, 24, 12)

style skip_text:
    font phut59_font("mono")
    size 20
    color C_BRASS_L

style skip_triangle:
    font "DejaVuSans.ttf"


################################################################################
## Notify
################################################################################

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos + 110
    xpos 34
    background Frame("gui/panel_small.png", 14, 14, 14, 14)
    padding (24, 12, 24, 12)

style notify_text:
    properties gui.text_properties("notify")
    color C_BRASS_L


################################################################################
## NVL
################################################################################

screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background Solid("#0c0e11e6")
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign
    color C_BRASS_L

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


################################################################################
## Bubble
################################################################################

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}


################################################################################
## Chuỗi hệ thống tiếng Việt
################################################################################

init python:
    layout.ARE_YOU_SURE = _("Chắc chắn chứ?")
    layout.DELETE_SAVE = _("Xóa tờ biên lai này?")
    layout.OVERWRITE_SAVE = _("Ghi đè lên tờ biên lai này?")
    layout.LOADING = _("Lục lại sổ cũ sẽ mất những gì chưa ghi.\nVẫn tiếp tục?")
    layout.QUIT = _("Rời khỏi ca trực?")
    layout.MAIN_MENU = _("Quay về sảnh chính?\nNhững gì chưa ghi sẽ mất.")
    layout.END_REPLAY = _("Kết thúc hồi tưởng?")
    layout.SLOW_SKIP = _("Tua tới lựa chọn tiếp theo?")
    layout.FAST_SKIP = _("Tua qua những đoạn đã đọc tới lựa chọn tiếp theo?")
    layout.UNSEEN_SKIP = _("Tua qua cả những đoạn chưa đọc tới lựa chọn tiếp theo?")


################################################################################
## Mobile Variants
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("Lùi") action Rollback()
            textbutton _("Tua") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Tự động") action Preference("auto-forward", "toggle")
            textbutton _("Sổ") action ShowMenu("ledger")
            textbutton _("Menu") action ShowMenu()


style window:
    variant "small"
    background Image("gui/textbox.png", xalign=0.5, yalign=1.0)

style radio_button:
    variant "small"
    foreground Text("◇", size=24, color="#6d6250", yalign=0.5, xpos=8)

style check_button:
    variant "small"
    foreground Text("☐", size=26, color="#6d6250", yalign=0.5, xpos=6)

style nvl_window:
    variant "small"
    background Solid("#0c0e11e6")

style main_menu_frame:
    variant "small"
    background None

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize 14

style vbar:
    variant "small"
    xsize 14

style scrollbar:
    variant "small"
    ysize 14

style vscrollbar:
    variant "small"
    xsize 14

style slider:
    variant "small"
    ysize 40

style vslider:
    variant "small"
    xsize 40

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 900
