from hitung.theme import build_theme, ACCENTS


def test_dark_theme_colors():
    theme = build_theme(mode="dark", accent="blue")
    assert theme.background == "#0B0F16"
    assert theme.surface == "#111927"
    assert theme.panel == "#151C28"
    assert theme.primary == "#4389F5"
    assert theme.variables["border"] == "#29374A"
    assert theme.variables["muted"] == "#96A4B7"


def test_accents():
    assert ACCENTS["blue"] == "#4389F5"
    assert ACCENTS["mint"] == "#55D6A4"
    assert ACCENTS["amber"] == "#E9B96E"


def test_default_accent_is_blue_and_bogus_falls_back():
    assert build_theme().primary == ACCENTS["blue"]
    assert build_theme(accent="bogus").primary == ACCENTS["blue"]
    assert build_theme(mode="light").background == "#F4F7FB"


def test_polish_tokens_dark_and_light():
    dark = build_theme(mode="dark")
    assert dark.variables["section"] == "#6FA8B8"
    assert dark.variables["hint"] == "#7FA6C9"
    assert dark.variables["result"] == "#5FD7E8"
    assert dark.variables["active"] == "#E9B96E"
    light = build_theme(mode="light")
    assert light.variables["section"] == "#33707C"
    assert light.variables["hint"] == "#4A6F8F"
    assert light.variables["result"] == "#0E7490"
    assert light.variables["active"] == "#7A4E0E"
    amber = build_theme(mode="light", accent="amber")
    assert amber.variables["section"] == "#33707C"
    assert amber.variables["result"] == "#0E7490"
    assert amber.variables["active"] == "#7A4E0E"


def _luminance(hex_color: str) -> float:
    channels = [int(hex_color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [
        c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels
    ]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def _contrast(first: str, second: str) -> float:
    a, b = sorted((_luminance(first), _luminance(second)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def _blend(fg: str, bg: str, alpha: float) -> str:
    channels = [
        round(alpha * int(fg[i : i + 2], 16) + (1 - alpha) * int(bg[i : i + 2], 16))
        for i in (1, 3, 5)
    ]
    return "#" + "".join(f"{value:02X}" for value in channels)


def test_light_polish_tokens_stay_accessible():
    light = build_theme(mode="light")
    panel = light.variables["sidebar"]
    for alpha in (0.14, 0.20):  # latar aktif normal dan saat hover
        background = _blend(light.warning, panel, alpha)
        assert _contrast(light.variables["active"], background) >= 4.5
    assert _contrast(light.variables["section"], panel) >= 4.5
