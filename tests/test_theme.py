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
    light = build_theme(mode="light")
    assert light.variables["section"] == "#3C7A86"
    assert light.variables["hint"] == "#4A6F8F"
    assert light.variables["result"] == "#0E7490"
    amber = build_theme(mode="light", accent="amber")
    assert amber.variables["section"] == "#3C7A86"
    assert amber.variables["result"] == "#0E7490"
