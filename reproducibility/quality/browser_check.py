"""Browser comparison of the offline reader and the independent Python calculations."""
from model import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    tab=browser.new_page(viewport={'width':1260,'height':900})
    errors=[]
    tab.on('pageerror',lambda e:errors.append(str(e)))
    tab.goto((OUT/'Explorer.html').as_uri())
    tests=sorted(set([FIRST+1000000*i for i in range(100)]+[LAST,97125512,97152576,100000000,36005468,100015054]))
    for n in tests:
        a=tab.evaluate('n=>solve(n)',n)
        d=solve(n)
        for key in ['p','y','a']:
            assert np.array_equal(a[key],d[key]),(n,key)
        assert np.array_equal(a['q'],d['cal'])
        assert np.array_equal(a['e'],d['e']/4096) and np.array_equal(a['o'],d['o']/20000)
        assert np.array_equal(a['pass'],d['ok'])
        assert np.array_equal(a['alt'],alternative(d)[1]) and a['limit']==boundary(d)[2]
    tab.click('[data-id="36005205"]')
    assert tab.is_disabled('#prev')
    tab.click('#next')
    assert tab.input_value('#number')=='36,005,206'
    tab.click('[data-id="136005204"]')
    assert tab.is_disabled('#next')
    tab.fill('#number','hello');tab.press('#number','Enter')
    assert tab.inner_text('#problem')
    tab.fill('#number','100000000');tab.press('#number','Enter')
    assert 'passes' in tab.inner_text('#verdict') and '35.71%' in tab.inner_text('#limit')
    tab.select_option('#cond','9')
    assert '50.00%' in tab.inner_text('#methods')
    tab.select_option('#cond','0')
    tab.locator('#mix').evaluate('e=>{e.value=100;e.dispatchEvent(new Event("input"))}')
    assert '-21.09' in tab.inner_text('#sweep')
    if len(sys.argv)>1:tab.screenshot(path=sys.argv[1]+'/reader.png')
    tab.set_viewport_size({'width':390,'height':844})
    assert tab.evaluate('document.documentElement.scrollWidth<=390')
    if len(sys.argv)>1:tab.screenshot(path=sys.argv[1]+'/phone.png')
    assert not errors,errors
    browser.close()
    print(len(tests),'browser replays plus controls and mobile width passed')
