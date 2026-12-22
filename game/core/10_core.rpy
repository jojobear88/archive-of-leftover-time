## =============================================================================
##  PHÚT THỨ 59 — Kho Lưu Trữ Của Những Giờ Thừa
##  Lõi: kênh âm thanh, lớp hiệu ứng, nhân vật, transform, trạng thái ánh sáng.
## =============================================================================

## Lớp "fx" nằm giữa master và transient: bụi, tro, vignette, nhiễu hạt.
## `scene` chỉ xoá lớp master nên hiệu ứng không bị mất khi đổi nền.
define config.layers = [ "master", "fx", "transient", "screens", "overlay" ]

init python:
    renpy.music.register_channel("ambient", mixer="ambient", loop=True, tight=True)
    renpy.music.register_channel("sfx2", mixer="sfx", loop=False)
    renpy.music.register_channel("drone", mixer="ambient", loop=True, tight=True)

## Âm thanh --------------------------------------------------------------------
define audio.amb_calm     = "audio/amb/vault_calm.wav"
define audio.amb_flicker  = "audio/amb/vault_flicker.wav"
define audio.amb_collapse = "audio/amb/vault_collapse.wav"

define audio.theme   = "audio/music/ledger_theme.wav"
define audio.echoes  = "audio/music/echoes.wav"
define audio.release = "audio/music/release.wav"

define audio.tick        = "audio/sfx/tick.wav"
define audio.clock_stall = "audio/sfx/clock_stall.wav"
define audio.door        = "audio/sfx/door.wav"
define audio.drip        = "audio/sfx/drip.wav"
define audio.beep        = "audio/sfx/beep.wav"
define audio.error       = "audio/sfx/error.wav"
define audio.glitch      = "audio/sfx/glitch.wav"
define audio.page        = "audio/sfx/page.wav"
define audio.pages_storm = "audio/sfx/pages_storm.wav"
define audio.resonance   = "audio/sfx/resonance.wav"
define audio.pullback    = "audio/sfx/pullback.wav"
define audio.thud        = "audio/sfx/thud.wav"
define audio.pen         = "audio/sfx/pen.wav"
define audio.powerup     = "audio/sfx/powerup.wav"
define audio.powerdown   = "audio/sfx/powerdown.wav"
define audio.static      = "audio/sfx/static.wav"
define audio.wings       = "audio/sfx/wings.wav"
define audio.footsteps   = "audio/sfx/footsteps.wav"
define audio.heavy_steps = "audio/sfx/heavy_steps.wav"
define audio.crystal     = "audio/sfx/crystal.wav"
define audio.clank       = "audio/sfx/clank.wav"
define audio.alarm       = "audio/sfx/alarm.wav"
define audio.chime       = "audio/sfx/chime.wav"

define config.main_menu_music = audio.theme

## Biến trạng thái -------------------------------------------------------------
default day = 1
default chapter_no = 0
default chapter_name = ""
default hud_on = False
default mood_state = "none"

## Điểm "thừa nhận": mỗi lần Kraft chịu nhìn thẳng vào sự thật thay vì né tránh.
default truth = 0
## Lựa chọn với từng kỷ vật (giữ lời hứa sửa / nói thật).
default promise = { }

default persistent.endings = set()
default persistent.loops = 0

## Nhân vật --------------------------------------------------------------------
## Kraft kể chuyện ở ngôi thứ nhất: lời dẫn dùng narrator, lời nói thành tiếng dùng k.

define narrator = Character(None, what_color="#ddd3bf", ctc="ctc_blink", ctc_position="nestled")
define k = Character("Kraft", image="kraft", who_color="#3a2b12", ctc="ctc_blink", ctc_position="nestled")
define k_think = Character(None, what_color="#b9c6e6", what_italic=True, what_prefix="“", what_suffix="”", ctc="ctc_blink", ctc_position="nestled")

define m  = Character("Mara",    image="mara",    who_color="#1d4a52", ctc="ctc_blink", ctc_position="nestled")
define t  = Character("Tarek",   image="tarek",   who_color="#7a3410", ctc="ctc_blink", ctc_position="nestled")
define v  = Character("Vespera", image="vespera", who_color="#6b1022", ctc="ctc_blink", ctc_position="nestled")
define b  = Character("Borin",   image="borin",   who_color="#4b3a20", ctc="ctc_blink", ctc_position="nestled")

## Cameo: trước khi hai cậu nhóc gọi tên nhau, Kraft chỉ biết họ qua ngoại hình.
define kosu_u   = Character("Nhóc lông cam vằn", who_color="#8a4a08", what_color="#cfd8e3", ctc="ctc_blink", ctc_position="nestled")
define jinpei_u = Character("Nhóc lông gấu",     who_color="#3e2a18", what_color="#cfd8e3", ctc="ctc_blink", ctc_position="nestled")
define kosu     = Character("Kosu",   who_color="#8a4a08", what_color="#cfd8e3", ctc="ctc_blink", ctc_position="nestled")
define jinpei   = Character("Jinpei", who_color="#3e2a18", what_color="#cfd8e3", ctc="ctc_blink", ctc_position="nestled")

## Dư chấn (chương 13): giọng nhạt, ánh bạc.
define em = Character("Mara · dư chấn",    who_color="#1d4a52", what_color="#d6ccf0", ctc="ctc_blink", ctc_position="nestled")
define et = Character("Tarek · dư chấn",   who_color="#7a3410", what_color="#d6ccf0", ctc="ctc_blink", ctc_position="nestled")
define ev = Character("Vespera · dư chấn", who_color="#6b1022", what_color="#d6ccf0", ctc="ctc_blink", ctc_position="nestled")
define eb = Character("Borin · dư chấn",   who_color="#4b3a20", what_color="#d6ccf0", ctc="ctc_blink", ctc_position="nestled")

## Tiếng vọng bộ đàm trong ký ức.
define radio = Character("Bộ đàm · ca trực cuối", who_color="#5a1d1d", what_color="#e7b3a8", what_italic=True, ctc="ctc_blink", ctc_position="nestled")

image ctc_blink:
    Text("▼", size=18, color="#d8b878")
    yoffset 4
    block:
        linear 0.5 alpha 0.15
        linear 0.5 alpha 1.0
        repeat

## Chân dung bên của Kraft (hiện trong khung thoại khi Kraft nói thành tiếng).
image side kraft = Composite(
    (232, 232),
    (0, 0), Solid("#0e1114"),
    (6, 6), Transform("images/chara/kraft.webp", crop=(250, 30, 330, 330), size=(220, 220)),
    (0, 0), Frame("gui/panel_small.png", 14, 14, 14, 14),
    )

## Vị trí nhân vật --------------------------------------------------------------
transform char_center:
    xanchor 0.5 xpos 0.5 yanchor 0.0 ypos 40

transform char_left:
    xanchor 0.5 xpos 0.28 yanchor 0.0 ypos 40

transform char_right:
    xanchor 0.5 xpos 0.72 yanchor 0.0 ypos 40

transform enter_soft:
    alpha 0.0 yoffset 18
    easein 0.7 alpha 1.0 yoffset 0

transform leave_soft:
    easeout 0.6 alpha 0.0 yoffset 12

## Nhân vật "dư chấn": nhạt dần, ánh tím bạc, thở chậm.
transform ghostly:
    matrixcolor TintMatrix("#cbbcff") * SaturationMatrix(0.3) * BrightnessMatrix(0.05)
    alpha 0.0
    easein 1.2 alpha 0.8
    block:
        ease 2.4 alpha 0.62 yoffset -6
        ease 2.4 alpha 0.82 yoffset 0
        repeat

transform ghost_fade:
    easeout 2.5 alpha 0.0 yoffset -30

## Nhân vật mất ổn định (ngày 5–6): thỉnh thoảng lệch sóng.
transform unstable:
    block:
        pause 3.2
        linear 0.04 xoffset 6 alpha 0.85
        linear 0.04 xoffset -4 alpha 1.0
        linear 0.04 xoffset 0
        pause 4.1
        linear 0.05 alpha 0.7
        linear 0.08 alpha 1.0
        repeat

transform shake_small:
    linear 0.05 xoffset 8
    linear 0.05 xoffset -8
    linear 0.05 xoffset 5
    linear 0.05 xoffset -3
    linear 0.05 xoffset 0

## Rung toàn màn hình
define hpunch_soft = Move((8, 0), (-8, 0), .08, bounce=True, repeat=True, delay=.4)
define flash_white = Fade(0.08, 0.0, 0.5, color="#fff")
define flash_violet = Fade(0.1, 0.0, 0.8, color="#b9a2ff")
define slow_dissolve = Dissolve(1.6)
define long_dissolve = Dissolve(3.0)

## =============================================================================
##  NỀN: 3 trạng thái ánh sáng (Baseline / Flickering / Collapse) + Warm (kết)
## =============================================================================

transform bg_flicker_tf:
    matrixcolor TintMatrix("#c4dcff") * SaturationMatrix(0.75) * BrightnessMatrix(-0.06)
    block:
        pause 2.4
        linear 0.05 matrixcolor TintMatrix("#c4dcff") * SaturationMatrix(0.75) * BrightnessMatrix(-0.28)
        linear 0.07 matrixcolor TintMatrix("#c4dcff") * SaturationMatrix(0.75) * BrightnessMatrix(-0.06)
        pause 0.25
        linear 0.04 matrixcolor TintMatrix("#c4dcff") * SaturationMatrix(0.75) * BrightnessMatrix(-0.32)
        linear 0.12 matrixcolor TintMatrix("#c4dcff") * SaturationMatrix(0.75) * BrightnessMatrix(-0.06)
        pause 3.4
        repeat

transform bg_collapse_tf:
    matrixcolor TintMatrix("#bfaed6") * SaturationMatrix(0.32) * BrightnessMatrix(-0.18) * ContrastMatrix(1.18)
    xalign 0.5 yalign 0.5 zoom 1.035
    block:
        ease 7.0 zoom 1.05 xalign 0.47
        ease 7.0 zoom 1.035 xalign 0.53
        repeat

transform bg_warm_tf:
    matrixcolor TintMatrix("#ffd8a0") * SaturationMatrix(0.85) * BrightnessMatrix(-0.04)

transform bg_menu_tf:
    matrixcolor TintMatrix("#c8b896") * SaturationMatrix(0.55) * BrightnessMatrix(-0.24)
    xalign 0.5 yalign 0.5 zoom 1.05
    block:
        ease 16.0 xalign 0.35
        ease 16.0 xalign 0.65
        repeat

transform bg_menu_warm_tf:
    matrixcolor TintMatrix("#ffd9a6") * SaturationMatrix(0.7) * BrightnessMatrix(-0.12)
    xalign 0.5 yalign 0.5 zoom 1.05
    block:
        ease 16.0 xalign 0.35
        ease 16.0 xalign 0.65
        repeat

image bg counter          = "images/bg/bg_vault_counter.webp"
image bg counter flicker  = At("images/bg/bg_vault_counter.webp", bg_flicker_tf)
image bg counter collapse = At("images/bg/bg_vault_counter.webp", bg_collapse_tf)
image bg counter warm     = At("images/bg/bg_vault_counter.webp", bg_warm_tf)

image bg shelf            = "images/bg/bg_shelf_archive.webp"
image bg shelf flicker    = At("images/bg/bg_shelf_archive.webp", bg_flicker_tf)
image bg shelf collapse   = At("images/bg/bg_shelf_archive.webp", bg_collapse_tf)

image bg door             = "images/bg/bg_vault_door_gap.webp"
image bg door flicker     = At("images/bg/bg_vault_door_gap.webp", bg_flicker_tf)
image bg door collapse    = At("images/bg/bg_vault_door_gap.webp", bg_collapse_tf)
image bg door warm        = At("images/bg/bg_vault_door_gap.webp", bg_warm_tf)

image black_soft = Solid("#07080a")

## =============================================================================
##  LỚP HIỆU ỨNG (layer fx)
## =============================================================================

image fx dust = SnowBlossom(Transform("images/fx/dust.png", zoom=0.32, alpha=0.45),
    count=46, border=40, xspeed=(-14, 14), yspeed=(-16, 12), start=0, fast=True)

image fx dust_warm = SnowBlossom(Transform("images/fx/dust.png", zoom=0.42, alpha=0.6),
    count=60, border=40, xspeed=(-10, 10), yspeed=(-22, -4), start=0, fast=True)

image fx motes_cyan = SnowBlossom(Transform("images/fx/mote_cyan.png", zoom=0.36, alpha=0.6),
    count=34, border=40, xspeed=(-22, 22), yspeed=(-34, 6), start=0, fast=True)

image fx motes_violet = SnowBlossom(Transform("images/fx/mote_violet.png", zoom=0.42, alpha=0.65),
    count=40, border=40, xspeed=(-18, 18), yspeed=(-48, -10), start=0, fast=True)

image fx ash = SnowBlossom(Transform("images/fx/ash.png", alpha=0.5),
    count=70, border=40, xspeed=(-26, 26), yspeed=(36, 110), start=0, fast=True)

image fx papers = SnowBlossom(Transform("images/fx/paper.png", zoom=0.7),
    count=26, border=120, xspeed=(-620, -280), yspeed=(-140, 140), start=0, fast=True, horizontal=True)

image fx vignette = "images/fx/vignette.png"
image fx vignette_soft = Transform("images/fx/vignette.png", alpha=0.55)

transform grain_tf:
    alpha 0.32
    block:
        xpos -40 ypos -30
        pause 0.06
        xpos -170 ypos -110
        pause 0.06
        xpos -95 ypos -200
        pause 0.06
        xpos -220 ypos -60
        pause 0.06
        repeat

image fx grain = At(Tile("images/fx/noise.png", size=(2240, 1400)), grain_tf)

transform flickerdark_tf:
    alpha 0.0
    block:
        pause 3.6
        linear 0.04 alpha 0.42
        linear 0.09 alpha 0.0
        pause 0.22
        linear 0.03 alpha 0.55
        linear 0.14 alpha 0.0
        pause 4.8
        repeat

image fx flickerdark = At(Solid("#000"), flickerdark_tf)

transform warmglow_tf:
    blend "add"
    alpha 0.0
    easein 3.0 alpha 0.28
    block:
        ease 4.0 alpha 0.22
        ease 4.0 alpha 0.3
        repeat

image fx warmglow = At(Transform("images/fx/glow.png", zoom=3.6, matrixcolor=TintMatrix("#ffae55"), xanchor=0.5, yanchor=0.5, xpos=700, ypos=260), warmglow_tf)

image fx scanlines = Transform(Tile("images/fx/scanlines.png", size=(1920, 1080)), alpha=0.55)

init python:

    _MOOD_FX = {
        "none":     [],
        "calm":     ["fx dust", "fx vignette_soft"],
        "flicker":  ["fx motes_cyan", "fx dust", "fx flickerdark", "fx vignette"],
        "collapse": ["fx ash", "fx motes_violet", "fx grain", "fx flickerdark", "fx vignette"],
        "echo":     ["fx motes_violet", "fx grain", "fx vignette"],
        "warm":     ["fx warmglow", "fx dust_warm", "fx vignette_soft"],
        "dark":     ["fx grain", "fx vignette"],
    }
    _MOOD_AMB = {
        "calm": audio.amb_calm, "flicker": audio.amb_flicker, "collapse": audio.amb_collapse,
        "echo": audio.amb_collapse, "dark": audio.amb_collapse,
    }

    def mood(state, ambient=True, fade=2.0):
        """Đặt lớp hiệu ứng + âm nền theo trạng thái ánh sáng."""
        store.mood_state = state
        renpy.scene(layer="fx")
        for name in _MOOD_FX.get(state, []):
            renpy.show(name, layer="fx", tag=name.replace(" ", "_"))
        if ambient:
            amb = _MOOD_AMB.get(state)
            if amb:
                renpy.music.play(amb, channel="ambient", fadein=fade, fadeout=fade, if_changed=True)
            else:
                renpy.music.stop(channel="ambient", fadeout=fade)

## =============================================================================
##  CG: 7 CG có sẵn + 7 CG dựng bằng layer (bổ sung theo bảng phân cảnh)
## =============================================================================

image cg mara_clock    = "images/cg/cg_mara_mercury_clock.webp"
image cg ledger        = "images/cg/cg_ledger_unassigned.webp"
image cg tarek_compass = "images/cg/cg_tarek_compass_lock.webp"
image cg vespera_core  = "images/cg/cg_vespera_split_core.webp"
image cg diag_full     = "images/cg/cg_diag_memory_full.webp"
image cg borin_print   = "images/cg/cg_borin_fingerprint.webp"
image cg ending        = "images/cg/cg_ending_bittersweet.webp"

## --- Ch.8: ánh đèn pin quét qua khe cửa (cameo Kosu & Jinpei) -----------------
image cameo_kids_raw = Fixed(
    Transform("images/chara/jinpei.webp", zoom=0.5, xpos=800, ypos=300),
    Transform("images/chara/kosu.webp", zoom=0.52, xpos=640, ypos=285),
    xysize=(1920, 1080))

image cameo_gap_mask = Fixed(
    Transform(Solid("#fff"), xysize=(238, 660), xpos=722, ypos=250),
    xysize=(1920, 1080))

transform cameo_far:
    matrixcolor TintMatrix("#b9d3ff") * SaturationMatrix(0.35) * BrightnessMatrix(-0.12)
    alpha 0.0
    easein 1.5 alpha 0.85
    block:
        pause 1.7
        linear 0.05 alpha 0.4
        linear 0.08 alpha 0.85
        pause 2.4
        linear 0.04 alpha 0.55
        linear 0.1 alpha 0.85
        repeat

transform beam_sweep:
    blend "add"
    transform_anchor True
    xanchor 0.0 yanchor 0.5 xpos 875 ypos 560
    rotate -4
    alpha 0.0
    easein 0.8 alpha 0.85
    block:
        ease 2.2 rotate 14
        linear 0.05 alpha 0.25
        linear 0.06 alpha 0.85
        ease 2.6 rotate -6
        linear 0.04 alpha 0.4
        linear 0.1 alpha 0.85
        repeat

image cg cameo_gap:
    contains:
        "images/bg/bg_vault_door_gap.webp"
        matrixcolor TintMatrix("#d0dcff") * SaturationMatrix(0.7) * BrightnessMatrix(-0.12)
    contains:
        AlphaMask("cameo_kids_raw", "cameo_gap_mask")
        cameo_far
    contains:
        "images/fx/beam.png"
        beam_sweep

## --- Ch.9: Kraft bị kéo ngược vào vùng đệm --------------------------------------
transform pull_main:
    xanchor 0.5 xpos 860 yanchor 0.0 ypos 150 zoom 0.82
    matrixcolor SaturationMatrix(0.5) * BrightnessMatrix(-0.08)
    rotate -5
    block:
        ease 0.9 xpos 820 rotate -7
        ease 0.9 xpos 860 rotate -5
        repeat

transform pull_echo(dx, a):
    xanchor 0.5 xpos (860 + dx) yanchor 0.0 ypos 150 zoom 0.82 rotate -5
    matrixcolor TintMatrix("#8fa8ff") * SaturationMatrix(0.0)
    alpha a
    block:
        ease 0.9 xpos (820 + dx) rotate -7
        ease 0.9 xpos (860 + dx) rotate -5
        repeat

transform ink_thread(y, r):
    xanchor 0.0 yanchor 0.5 xpos -40 ypos y rotate r
    transform_anchor True
    alpha 0.0
    easein 1.2 alpha 0.8
    block:
        ease 1.3 alpha 0.45
        ease 1.3 alpha 0.85
        repeat

image cg threshold:
    contains:
        "images/bg/bg_vault_door_gap.webp"
        bg_collapse_tf
    contains:
        "images/chara/kraft.webp"
        pull_echo(150, 0.18)
    contains:
        "images/chara/kraft.webp"
        pull_echo(80, 0.3)
    contains:
        "images/chara/kraft.webp"
        pull_main
    contains:
        Solid("#5a7dff", xysize=(980, 3))
        ink_thread(720, -14)
    contains:
        Solid("#3d5bd6", xysize=(1020, 2))
        ink_thread(800, -18)
    contains:
        Solid("#7c98ff", xysize=(940, 2))
        ink_thread(650, -9)
    contains:
        "fx papers"
    contains:
        "images/fx/vignette.png"

## --- Ch.10: kệ lọ cộng hưởng 59.00Hz ---------------------------------------------
transform jar_pulse(d):
    blend "add"
    xanchor 0.5 yanchor 0.5
    matrixcolor TintMatrix("#d8c9ff")
    zoom 0.34 alpha 0.0
    pause d
    block:
        ease 0.5 alpha 0.85 zoom 0.4
        ease 0.5 alpha 0.25 zoom 0.32
        repeat

image cg shelf_resonance:
    contains:
        "images/bg/bg_shelf_archive.webp"
        matrixcolor TintMatrix("#cfc6e6") * SaturationMatrix(0.45) * BrightnessMatrix(-0.12)
        block:
            linear 0.5 xoffset 2
            linear 0.5 xoffset -2
            repeat
    contains:
        "images/fx/glow.png"
        xpos 520 ypos 350
        jar_pulse(0.0)
    contains:
        "images/fx/glow.png"
        xpos 905 ypos 300
        jar_pulse(0.0)
    contains:
        "images/fx/glow.png"
        xpos 1180 ypos 255
        jar_pulse(0.0)
    contains:
        "images/fx/glow.png"
        xpos 1520 ypos 240
        jar_pulse(0.0)
    contains:
        "images/fx/glow.png"
        xpos 360 ypos 620
        jar_pulse(0.0)
    contains:
        "images/fx/glow.png"
        xpos 960 ypos 640
        jar_pulse(0.0)
    contains:
        "images/fx/glow.png"
        xpos 1180 ypos 650
        jar_pulse(0.0)
    contains:
        "images/fx/glow.png"
        xpos 1560 ypos 680
        jar_pulse(0.0)
    contains:
        "images/fx/glow.png"
        xpos 560 ypos 900
        jar_pulse(0.0)
    contains:
        "images/fx/glow.png"
        xpos 1240 ypos 860
        jar_pulse(0.0)
    contains:
        "fx motes_violet"
    contains:
        "images/fx/vignette.png"

## --- Ch.11: bản vẽ kết cấu bị vùi lấp ------------------------------------------
transform stamp_in:
    xanchor 0.5 yanchor 0.5 xpos 920 ypos 540 rotate -9
    alpha 0.0 zoom 1.6
    pause 1.0
    easein 0.25 alpha 0.92 zoom 1.0

transform redcircle_in:
    xanchor 0.5 yanchor 0.5 xpos 800 ypos 948
    alpha 0.0 zoom 1.4
    pause 2.2
    easein 0.5 alpha 1.0 zoom 1.0
    block:
        ease 1.0 alpha 0.6
        ease 1.0 alpha 1.0
        repeat

image cg blueprint:
    contains:
        "images/cg/parts/blueprint_base.png"
    contains:
        Text("MẶT ĐẤT ±0 m", size=24, color="#e6f0ffcc", font=phut59_font("mono"))
        xpos 96 ypos 112
    contains:
        Text("SẢNH VÉ · TUYẾN DÂN CƯ", size=24, color="#e6f0ffcc", font=phut59_font("mono"))
        xpos 610 ypos 205
    contains:
        Text("TRỤC CẦU THANG SẮT", size=22, color="#e6f0ffaa", font=phut59_font("mono"))
        xpos 1050 ypos 320
    contains:
        Text("−15 m", size=22, color="#e6f0ffaa", font=phut59_font("mono"))
        xpos 1622 ypos 395
    contains:
        Text("−30 m", size=22, color="#e6f0ffaa", font=phut59_font("mono"))
        xpos 1622 ypos 650
    contains:
        Text("−42 m  TẦNG HẦM · TIỆM CẦM ĐỒ", size=22, color="#e6f0ffcc", font=phut59_font("mono"))
        xpos 1440 ypos 1012
    contains:
        Text("Van xả áp phụ — kiểm tra định kỳ mỗi 72 giờ", size=22, color="#cfd9e6", italic=True)
        xpos 1240 ypos 720
    contains:
        Text("GA TRUNG CHUYỂN SỐ 0 — MẶT CẮT DỌC · BẢN LƯU HIỆP HỘI", size=26, color="#e6f0ff", font=phut59_font("mono"))
        xpos 96 ypos 40
    contains:
        Text("SEALED // COLLAPSE_SECTOR_00 // PERMANENT_BURIAL", size=40, color="#ff5a5a", bold=True, outlines=[(2, "#5a0d0d", 0, 0)])
        stamp_in
    contains:
        "images/cg/parts/blueprint_redcircle.png"
        redcircle_in
    contains:
        Text("BUFFER_LOCKED", size=28, color="#ff6b6b", bold=True, font=phut59_font("mono"))
        xpos 690 ypos 1030 alpha 0.0
        pause 2.8
        linear 0.4 alpha 1.0
    contains:
        "images/fx/vignette.png"
        alpha 0.6

## --- Ch.12: khung ảnh tĩnh của ca trực cuối (màn hình máy chẩn đoán) ------------
image cg truth_frame:
    contains:
        "images/bg/bg_vault_counter.webp"
        matrixcolor SaturationMatrix(0.0) * BrightnessMatrix(-0.3) * TintMatrix("#a8ffd8")
    contains:
        "images/chara/kraft.webp"
        xanchor 0.5 xpos 760 yanchor 0.0 ypos 330 zoom 0.8 rotate 12
        matrixcolor SaturationMatrix(0.0) * BrightnessMatrix(-0.25) * TintMatrix("#a8ffd8")
    contains:
        "fx grain"
    contains:
        "fx scanlines"
    contains:
        Text("● REC   SHIFT_FINAL · 23:59:59", size=30, color="#9ff5d0", font=phut59_font("mono"))
        xpos 90 ypos 70
        block:
            alpha 1.0
            pause 0.7
            alpha 0.3
            pause 0.5
            repeat
    contains:
        Text("ECHO_CYCLE 07/07 · SUBJECT_STATE: RESIDUAL_LOCK", size=28, color="#9ff5d0", font=phut59_font("mono"))
        xpos 90 ypos 980
    contains:
        Frame("gui/frame.png", 40, 40, 40, 40)
    contains:
        "images/fx/vignette.png"

## --- Ch.13: bốn tiếng vọng quanh bàn ------------------------------------------
transform echo_pose(x, d):
    xanchor 0.5 xpos x yanchor 0.0 ypos 260 zoom 0.68
    matrixcolor TintMatrix("#cbbcff") * SaturationMatrix(0.25) * BrightnessMatrix(0.06)
    alpha 0.0
    pause d
    easein 1.5 alpha 0.72
    block:
        ease 2.6 alpha 0.55 yoffset -8
        ease 2.6 alpha 0.75 yoffset 0
        repeat

transform table_glow:
    blend "add"
    xanchor 0.5 yanchor 0.5 xpos 720 ypos 830
    matrixcolor TintMatrix("#c9b6ff")
    zoom 1.4 alpha 0.3
    block:
        ease 2.0 alpha 0.55 zoom 1.6
        ease 2.0 alpha 0.3 zoom 1.4
        repeat

image cg four_echoes:
    contains:
        "images/bg/bg_vault_counter.webp"
        matrixcolor TintMatrix("#bfaed6") * SaturationMatrix(0.3) * BrightnessMatrix(-0.22)
    contains:
        "images/chara/mara.webp"
        echo_pose(300, 0.0)
    contains:
        "images/chara/tarek.webp"
        echo_pose(720, 0.6)
    contains:
        "images/chara/vespera.webp"
        echo_pose(1180, 1.2)
    contains:
        "images/chara/borin.webp"
        echo_pose(1600, 1.8)
    contains:
        "images/fx/glow.png"
        table_glow
    contains:
        "fx motes_violet"
    contains:
        "images/fx/vignette.png"

## --- Ch.14: nét mực "Kraft" chạm giấy ------------------------------------------
transform signature_write:
    xpos 820 ypos 640
    crop (0, 0, 0, 190)
    pause 1.2
    linear 3.2 crop (0, 0, 640, 190)

transform warm_page:
    matrixcolor TintMatrix("#ffe3b8") * BrightnessMatrix(-0.02)

image cg signing:
    contains:
        "images/cg/parts/ledger_page.png"
        warm_page
    contains:
        Text("Xác nhận kết thúc ca trực cuối — Ga Trung Chuyển Số 0.", size=36, color="#1c2a66", italic=True)
        xpos 520 ypos 300
    contains:
        Text("Số người có mặt: 05 · Ghi chú: không", size=34, color="#1c2a66aa", italic=True)
        xpos 520 ypos 425
    contains:
        Text("Người ký:", size=40, color="#1c2a66")
        xpos 520 ypos 700
    contains:
        Solid("#1c2a6688", xysize=(760, 3))
        xpos 760 ypos 800
    contains:
        Text("Kraft", size=150, color="#1d2b78", italic=True, bold=True, outlines=[(1, "#1d2b7844", 0, 0)])
        signature_write
    contains:
        "images/fx/glow.png"
        blend "add"
        xanchor 0.5 yanchor 0.5 xpos 1000 ypos 720 zoom 2.6
        matrixcolor TintMatrix("#ffb860")
        alpha 0.0
        pause 3.4
        ease 2.0 alpha 0.35
    contains:
        "fx dust_warm"
    contains:
        "images/fx/vignette.png"
        alpha 0.7

## Danh sách CG cho phòng trưng bày (Kho lưu trữ)
define GALLERY_CGS = [
    ("cg mara_clock",      "Rãnh thủy ngân đứng yên"),
    ("cg ledger",          "Đừng xóa nó"),
    ("cg tarek_compass",   "SEC-00 / VAULT-B"),
    ("cg vespera_core",    "Nửa mảnh linh hồn"),
    ("cg diag_full",       "Lời từ chối của máy móc"),
    ("cg borin_print",     "Dấu vân tay trên thẻ"),
    ("cg cameo_gap",       "Ánh đèn bên kia khe cửa"),
    ("cg threshold",       "Ngưỡng cửa không mở"),
    ("cg shelf_resonance", "Tần số 59.00Hz"),
    ("cg blueprint",       "Bản vẽ bị vùi lấp"),
    ("cg truth_frame",     "Dư chấn của chính mình"),
    ("cg four_echoes",     "Bốn tiếng vọng quanh bàn"),
    ("cg signing",         "Nét mực cuối cùng"),
    ("cg ending",          "Những giờ thừa được trả lại"),
    ]

## Ảnh nền & đồng hồ của sảnh chính (dùng transform trong screens.rpy)
image mm_bg = ConditionSwitch(
    "'true' in persistent.endings", At("images/bg/bg_vault_counter.webp", bg_menu_warm_tf),
    "True", At("images/bg/bg_vault_counter.webp", bg_menu_tf),
    )

image mm_clock = Fixed(
    "gui/clock_face.png",
    ConditionSwitch(
        "'true' in persistent.endings", At("gui/clock_hand.png", mm_hand_free),
        "True", At("gui/clock_hand.png", mm_hand_stuck),
        ),
    xysize=(640, 640))

