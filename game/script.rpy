## =============================================================================
##  PHÚT THỨ 59 — Kho Lưu Trữ Của Những Giờ Thừa
##  Luồng chính. Nội dung từng chương nằm trong game/story/.
## =============================================================================

default final_choice = None

label start:

    $ truth = 0
    $ promise = { }
    $ ledger = { }
    $ shown_day = 0
    $ hud_on = False
    show screen hud

    call ch01
    call ch02
    call ch03
    call ch04
    call ch05
    call ch06
    call ch07
    call ch08
    call ch09
    call ch10
    call ch11
    call ch12
    call ch13
    call ch14

    if final_choice == "sign":
        call ch15
    else:
        call ending_loop

    $ hud_on = False
    hide screen hud
    $ renpy.music.stop(channel="ambient", fadeout=3.0)
    stop music fadeout 3.0
    scene black_soft
    $ mood("none")
    with long_dissolve
    return


## Bật HUD sau thẻ ngày / ngắt cảnh (nếu người chơi không tắt trong Thiết lập).
label hud_resume:
    $ hud_on = not persistent.hide_hud
    return
