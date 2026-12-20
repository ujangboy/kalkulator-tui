import pytest
from textual.color import Color

from hitung.app import HitungApp
from hitung.config import Settings
from hitung.storage import Storage


async def test_roomy_class_and_active_marker(tmp_path):
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(100, 30)) as pilot:
        await pilot.pause()
        assert app.query_one("#shell").has_class("-roomy")
        assert app.query_one("#side-standard").label.plain == "▶  Standard"
        assert app.query_one("#side-dashboard").label.plain == "▸  Dashboard"
        await pilot.click("#side-scientific")
        await pilot.pause()
        assert app.query_one("#side-scientific").label.plain == "▶  Scientific"
        assert app.query_one("#side-standard").label.plain == "▸  Standard"


async def test_roomy_off_below_30_rows(tmp_path):
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(100, 29)) as pilot:
        await pilot.pause()
        assert not app.query_one("#shell").has_class("-roomy")


async def test_tiny_layout_stays_single_row(tmp_path):
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(70, 20)) as pilot:
        await pilot.pause()
        assert not app.query_one("#shell").has_class("-roomy")
        assert app.query_one("#key-7").region.height == 1


async def test_sidebar_and_display_polish(tmp_path):
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(100, 30)) as pilot:
        await pilot.pause()
        standard = app.query_one("#side-standard")
        assert standard.region.height == 2
        # Token kustom $active dipakai apa adanya (#E9B96E), beda 1 dari $warning.
        assert standard.styles.color == Color.parse("#E9B96E")
        assert standard.styles.border_left[0] == "heavy"
        assert standard.styles.border_left[1] == Color.parse("#E9B96E")
        assert app.query_one("#side-dashboard").styles.color == Color.parse("#E5ECF5")
        assert app.query_one(".side-section").styles.color == Color.parse("#6FA8B8")
        result = app.query_one("#calc-result")
        assert result.styles.color == Color.parse("#5FD7E8")
        assert result.region.height == 3
        assert app.query_one("#calc-status").styles.color == Color.parse("#7FA6C9")
        assert app.query_one("#calc-angle").styles.color == Color.parse("#96A4B7")
        assert app.query_one("#calc-expression").styles.color == Color.parse("#96A4B7")


async def test_keypad_colors_and_fit(tmp_path):
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(100, 30)) as pilot:
        await pilot.pause()
        key7 = app.query_one("#key-7")
        divide = app.query_one("#key-divide")
        clear = app.query_one("#key-clear")
        equals = app.query_one("#key-equals")
        assert key7.styles.background == Color.parse("#13243A")
        assert key7.styles.color == Color.parse("#F2F6FC")
        assert divide.styles.background == Color.parse("#143A66")
        assert tuple(divide.styles.border_top) == ("tall", Color.parse("#4C9BFF"))
        assert clear.styles.background == Color.parse("#5E1B26")
        assert tuple(clear.styles.border_top) == ("tall", Color.parse("#F07A7A"))
        # $warning dihitung Textual sebagai #E8B96E (sumber tema #E9B96E).
        assert equals.styles.background == Color.parse("#E8B96E")
        assert equals.styles.color == Color.parse("#1A1206")
        assert tuple(equals.styles.border_top) == ("tall", Color.parse("#E8B96E"))
        # Mode compact: tombol tinggi 2 supaya ada celah 1 baris antar baris.
        assert equals.region.height == key7.region.height == 2
        assert equals.region.y + equals.region.height <= 30


async def test_roomy_layout_fits_at_120x40(tmp_path):
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.pause()
        equals = app.query_one("#key-equals")
        assert app.query_one("#calc-result").region.height == 3
        assert equals.region.y + equals.region.height <= 40
        # Non-compact tidak berubah: tombol tetap tinggi 3 dan celah baris tetap 1.
        key7 = app.query_one("#key-7")
        key4 = app.query_one("#key-4")
        assert key7.region.height == 3
        assert key4.region.y >= key7.region.y + key7.region.height + 1


async def test_roomy_narrow_width_keeps_keys_on_grid(tmp_path):
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(60, 30)) as pilot:
        await pilot.pause()
        equals = app.query_one("#key-equals")
        assert equals.region.width > 0
        assert equals.region.x + equals.region.width <= 60


async def test_compact_grid_has_even_gaps(tmp_path):
    """100x30 (compact): baris & kolom tombol dipisah latar gelap - tidak menyambung."""
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(100, 30)) as pilot:
        await pilot.pause()
        key7 = app.query_one("#key-7")
        key4 = app.query_one("#key-4")  # satu kolom tepat di bawah key-7
        key8 = app.query_one("#key-8")  # satu kolom tepat di kanan key-7
        # Celah baris minimal 1 sel penuh: y(key-4) >= bawah(key-7) + 1
        assert key4.region.y >= key7.region.y + key7.region.height + 1
        # Celah kolom tetap minimal 1
        assert key8.region.x >= key7.region.x + key7.region.width + 1
        # Keypad masih muat: baris "=" tidak keluar layar
        equals = app.query_one("#key-equals")
        assert equals.region.y + equals.region.height <= 30


async def test_compact_keypads_shrink_on_scientific_and_converter(tmp_path):
    """Scientific (prefix sci-, 7 kolom) & Converter (prefix conv-) ikut tinggi 2."""
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(100, 30)) as pilot:
        await pilot.pause()
        await pilot.click("#side-scientific")
        await pilot.pause()
        assert app.query_one("#sci-key-sqrt").region.height == 2
        sci_eq = app.query_one("#sci-key-equals")
        assert sci_eq.region.y + sci_eq.region.height <= 30

        await pilot.click("#side-converter")
        await pilot.pause()
        assert app.query_one("#conv-key-7").region.height == 2
        conv_eq = app.query_one("#conv-key-equals")
        assert conv_eq.region.y + conv_eq.region.height <= 30


@pytest.mark.parametrize("height", [38, 39])
async def test_roomy_layout_fits_at_38_and_39_rows(tmp_path, height):
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(120, height)) as pilot:
        await pilot.pause()
        equals = app.query_one("#key-equals")
        assert app.query_one("#calc-result").region.height == 3
        assert equals.region.y + equals.region.height <= height


async def test_light_theme_sidebar_uses_accessible_amber(tmp_path):
    Storage(tmp_path).save_settings(Settings(theme="light", accent="rose"))
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(100, 30)) as pilot:
        await pilot.pause()
        standard = app.query_one("#side-standard")
        # Token $active (#7A4E0E) dipakai untuk teks dan border kiri item aktif.
        assert standard.styles.color == Color.parse("#7A4E0E")
        assert standard.styles.border_left[0] == "heavy"
        assert standard.styles.border_left[1] == Color.parse("#7A4E0E")
        assert app.query_one(".side-section").styles.color == Color.parse("#33707C")
        assert app.query_one("#calc-result").styles.color == Color.parse("#0E7490")


async def test_key_focus_and_active_use_thin_border(tmp_path):
    """Fokus/aktif di area kalkulator: border tipis tall, dibedakan lewat warna."""
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(100, 30)) as pilot:
        await pilot.pause()
        key7 = app.query_one("#key-7")
        normal = tuple(key7.styles.border_top)
        key7.focus()
        await pilot.pause()
        focused = tuple(key7.styles.border_top)
        # Tall satu lapis; kalau aturan :focus key hilang, `Button:focus` yang menang (double).
        assert focused[0] == "tall"
        # Fokus tetap terlihat: warna border berubah dari state normal ($primary #4389F5 vs #2F4C70).
        assert focused[1] != normal[1]
        # State -active juga tall (bukan heavy).
        key4 = app.query_one("#key-4")
        key4.add_class("-active")
        await pilot.pause()
        assert tuple(key4.styles.border_top)[0] == "tall"


async def test_borders_use_tall_without_background_spill(tmp_path):
    """Border tall menempel di tepi sel, jadi latar isi tidak melewati garis."""
    app = HitungApp(data_dir=tmp_path)
    async with app.run_test(size=(100, 30)) as pilot:
        await pilot.pause()
        display = app.query_one("#calc-display")
        assert display.styles.border_top[0] == "tall"
        assert display.styles.border_left[0] == "tall"
        sidebar = app.query_one("#sidebar")
        assert sidebar.styles.border_right[0] == "tall"
