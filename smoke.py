from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
    b=p.chromium.launch()
    page=b.new_page()
    page.on('pageerror',lambda e:print(e))
    page.goto(Path('index.html').resolve().as_uri())
    for width in [390,1280]:
        page.set_viewport_size(dict(width=width,height=850))
        for btn in page.locator('nav button').all():
            btn.click()
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.click('#reset')
    page.click('#spike')
    page.evaluate('step();step();draw()')
    assert 'ALERT' in page.inner_text('#statusLine')
    page.evaluate('for(let i=0;i<10;i++)step();draw()')
    assert 'below' in page.inner_text('#statusLine')
    for sel,n in [('#csv',3),('#save',2),('#download',0)]:
        page.locator('nav button').nth(n).click()
        with page.expect_download() as d:page.click(sel)
        assert d.value.path().stat().st_size>300
    assert 'No topic match' in page.inner_text('#results')
    page.locator('nav button').nth(1).click()
    for btn,word in zip(page.locator('#samples button').all(),['Python','2024','firmware']):
        btn.click()
        assert word in page.inner_text("#answer").split("\n\n")[0]
    page.fill('input','Kubernetes?')
    page.click('form button')
    assert 'No matching' in page.inner_text('#answer')
    print('Browser checks passed')
