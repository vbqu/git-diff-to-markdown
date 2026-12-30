"""Integration test for PatchBrief by vbqu."""
import os
import subprocess
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright


def main(tmp):
    def git(*args):
        return subprocess.check_output(['git', '-C', tmp, *args])
    git('init', '-q')
    source = tmp / 'source file.txt'
    source.write_text('red\nblue\n')
    removed = tmp / 'old.txt'
    removed.write_text('remove me\n')
    git('add', '.')
    source.write_text('red\ngreen\n')
    removed.unlink()
    patch = git('diff','--no-color').decode()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
        page = browser.new_page(viewport={'width':1360,'height':820})
        page.set_default_timeout(4000)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
        page.context.set_offline(True)
        assert page.locator('nav button').count() == 3, errors
        page.screenshot(path='preview.png')
        page.click('#load')
        page.fill('#source','not a patch')
        page.click('#parse')
        assert page.inner_text('#err')
        page.fill('#source',patch)
        page.click('#parse')
        assert page.locator('nav button').count() == 2
        page.click('.del')
        page.fill('#comment','Keep this line')
        page.click('#save')
        page.click('#reviewed')
        page.click('#next')
        page.click('.add')
        page.fill('#comment','Check new value')
        page.click('#save')
        page.click('#export')
        text = page.input_value('#output')
        assert 'old line 1' in text and 'new line 2' in text
        assert 'source file.txt' in text and 'green' not in text
        page.check('#include')
        assert 'green' in page.input_value('#output')
        with page.expect_download() as download:
            page.click('#download')
        assert 'Keep this line' in download.value.path().read_text()
        page.keyboard.press('Escape')
        page.set_viewport_size({'width':375, 'height':812})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert not errors, errors
        browser.close()


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as folder:
        main(Path(folder))
    print('PatchBrief tests passed.')
