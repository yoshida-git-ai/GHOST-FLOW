"""Optional smoke test: pip install playwright; install Chromium or set CHROMIUM_PATH."""
import os, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1] / 'prototypes' / 'awakening'
ui_only = os.environ.get('UI_ONLY') == '1'
with sync_playwright() as p, tempfile.TemporaryDirectory() as profile:
    context = p.chromium.launch_persistent_context(profile, executable_path=os.environ.get('CHROMIUM_PATH') or None, channel=None if os.environ.get('CHROMIUM_PATH') else 'chromium', headless=not bool(os.environ.get('HEADED')), ignore_default_args=['--disable-extensions'], args=['--no-sandbox'] if ui_only else [f'--disable-extensions-except={root}', f'--load-extension={root}', '--no-sandbox'], viewport={'width':380,'height':1050}, reduced_motion='reduce')
    try:
        if not ui_only:
            worker = context.service_workers[0] if context.service_workers else context.wait_for_event('serviceworker', timeout=15000)
            assert worker.url.startswith('chrome-extension://')
            url = '/'.join(worker.url.split('/')[:3]) + '/index.html'
        page = context.new_page()
        errors = []
        requests = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.on('request', lambda request: requests.append(request.url))
        def load_panel():
            if ui_only:
                html = (root / 'index.html').read_text(encoding='utf-8')
                html = html.replace('<link rel="stylesheet" href="styles.css">', '').replace('<script type="module" src="panel.mjs"></script>', '')
                page.set_content(html)
                page.add_style_tag(content=(root / 'styles.css').read_text(encoding='utf-8'))
                page.add_script_tag(content=(root / 'panel.mjs').read_text(encoding='utf-8'), type='module')
            else:
                page.goto(url)
        load_panel()
        expect(page.locator('#mode')).to_have_text('STANDBY')
        expect(page.locator('#event')).to_be_disabled()
        page.locator('#observe').click()
        expect(page.locator('#mode')).to_have_text('DEMO ACTIVE')
        page.locator('#event').click()
        page.locator('#event').click()
        expect(page.locator('#count')).to_have_text('2')
        page.locator('#observe').click()
        expect(page.locator('#event')).to_be_disabled()
        expect(page.locator('#count')).to_have_text('2')
        page.locator('#probe').click()
        expect(page.locator('#probe')).to_be_enabled(timeout=15000)
        assert page.locator('#nano').inner_text() in {'AVAILABLE','DOWNLOADABLE','DOWNLOADING','UNAVAILABLE','UNSUPPORTED','UNKNOWN','CHECK FAILED'}
        if os.environ.get('SCREENSHOT_PATH'):
            page.locator('#observe').click()
            page.screenshot(path=os.environ['SCREENSHOT_PATH'], full_page=True)
        page.locator('#clear').click()
        expect(page.locator('#count')).to_have_text('0')
        expect(page.locator('#mode')).to_have_text('STANDBY')
        expect(page.locator('#nano')).to_have_text('NOT CHECKED')
        if ui_only:
            page.goto("about:blank")
            load_panel()
        else:
            page.reload()
        expect(page.locator('#count')).to_have_text('0')
        assert not errors, errors
        assert not [x for x in requests if x.startswith(('https://','http://'))], requests
        print('PASS: ' + ('isolated HTML/CSS/JS UI only' if ui_only else 'installed MV3 service worker and extension page') + '; demo start/event/stop/clear/reload; AI availability probe; no external page requests or JS errors')
    finally:
        context.close()
