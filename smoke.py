"""Optional end-to-end checks using Playwright and Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(Path('index.html').resolve().as_uri())
    for width in [390, 1280]:
        page.set_viewport_size(dict(width=width, height=850))
        for btn in page.locator('nav button').all():
            btn.click()
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert 'Verify separately' in page.inner_text('#results')
    page.locator('nav button').nth(3).click()
    page.locator('#samples button').first.click()
    assert 'less than an hour' in page.inner_text('#answers')
    page.locator('nav button').nth(1).click()
    page.click('#reset')
    page.click('#inject')
    page.get_by_text('ALERT · 5-min').wait_for(timeout=9000)
    page.get_by_text('Below threshold · 5-min').wait_for(timeout=15000)
    page.locator('nav button').nth(2).click()
    for selector in ['#raw','#json','#download']:
        with page.expect_download() as d:
            page.click(selector)
        assert d.value.path().stat().st_size > 100
    assert not errors, errors
    browser.close()
