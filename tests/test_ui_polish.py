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
