from playwright.sync_api import sync_playwright
from pathlib import Path
from PIL import Image
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in (1440,390):
  t=b.new_page(viewport={'width':w,'height':900})
  t.route('https://demo.test/',lambda r:r.fulfill(content_type='text/html',body=Path('index.html').read_text()))
  t.goto('https://demo.test/')
  assert t.evaluate('document.body.scrollWidth')<=w
  t.screenshot(path=f'veyra-{w}.png',full_page=True)
  t.click('#right')
  for i in range(4):
   t.locator('#dials button').nth(i).click()
   for j in range(3):
    t.locator('#straps button').nth(j).click()
    assert t.inner_text('#price')==['$1,280','$1,360','$1,330'][j]
  t.click('#add')
  t.click('#items button:last-child')
  assert '$2,660' in t.inner_text('#total')
  t.reload()
  assert '2' in t.inner_text('#bag')
  t.click('#bag')
  t.click('#checkout')
  assert '0' in t.inner_text('#bag')
  print(w,'OK')
im=Image.open('veyra-1440.png');im.thumbnail((760,550));im.save('preview.png')
