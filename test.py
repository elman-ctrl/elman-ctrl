from pathlib import Path
from shutil import which
from PIL import Image
from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("chromium"))
    for width in (320, 390, 768, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        page.set_content(Path("index.html").read_text())
        assert page.evaluate("document.body.scrollWidth") <= width
        for pattern in ("Orbit", "Wave", "Tiles"):
            page.get_by_role("button", name=pattern).click()
            for color in ("Vermilion", "Cobalt", "Orchid", "Forest", "Ink"):
                button = page.get_by_role("button", name=color)
                button.click()
                assert button.get_attribute("aria-pressed") == "true"
        page.fill("#headline", "Forma")
        page.fill("#caption", "Weekend edition")
        page.press("#rotation", "End")
        assert page.inner_text("#angle") == "360°"
        with page.expect_download() as download:
            page.click("#save")
        with Image.open(download.value.path()) as image:
            assert image.size == (1800, 2400)
            assert image.getpixel((0, 0))[:3] == (24, 24, 27)
            image.load()
        page.click("#shuffle")
        page.click("#reset")
        assert page.input_value("#headline") == "Sonic Form"
        assert page.input_value("#rotation") == "32"
        page.close()
        print(width, "OK")
    browser.close()
