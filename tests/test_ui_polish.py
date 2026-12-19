from textual.color import Color

from hitung.app import HitungApp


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
        # Textual menghitung $warning (#E9B96E) menjadi #E8B96E di styles.
        assert standard.styles.color == Color.parse("#E8B96E")
        assert standard.styles.border_left[0] == "heavy"
        assert standard.styles.border_left[1] == Color.parse("#E8B96E")
        assert app.query_one("#side-dashboard").styles.color == Color.parse("#E5ECF5")
        assert app.query_one(".side-section").styles.color == Color.parse("#6FA8B8")
        result = app.query_one("#calc-result")
        assert result.styles.color == Color.parse("#5FD7E8")
        assert result.region.height == 3
        assert app.query_one("#calc-status").styles.color == Color.parse("#7FA6C9")
        assert app.query_one("#calc-angle").styles.color == Color.parse("#96A4B7")
        assert app.query_one("#calc-expression").styles.color == Color.parse("#96A4B7")
