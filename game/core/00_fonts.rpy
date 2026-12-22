## Phông chữ ---------------------------------------------------------------
## Mặc định dùng DejaVuSans (có đủ dấu tiếng Việt, đi kèm Ren'Py).
## Muốn đổi phông: thả file .ttf/.otf hỗ trợ tiếng Việt vào game/fonts/ với
## tên body.ttf / title.ttf / ui.ttf / mono.ttf (hoặc một trong các tên bên dưới).

init -10 python:

    _PHUT59_FONTS = {
        "body":  ["fonts/body.ttf", "fonts/Lora-Regular.ttf", "fonts/Spectral-Regular.ttf", "fonts/NotoSerif-Regular.ttf"],
        "title": ["fonts/title.ttf", "fonts/Lora-Bold.ttf", "fonts/Spectral-SemiBold.ttf", "fonts/NotoSerif-Bold.ttf"],
        "ui":    ["fonts/ui.ttf", "fonts/BeVietnamPro-Regular.ttf", "fonts/NotoSans-Regular.ttf"],
        "mono":  ["fonts/mono.ttf", "fonts/JetBrainsMono-Regular.ttf", "fonts/NotoSansMono-Regular.ttf"],
    }

    def phut59_font(kind):
        for f in _PHUT59_FONTS.get(kind, []):
            if renpy.loadable(f):
                return f
        if kind == "title":
            return "DejaVuSans-Bold.ttf"
        return "DejaVuSans.ttf"
