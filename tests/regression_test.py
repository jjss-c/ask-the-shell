# 來一卦吧 自動試玩測試（3 輪）
# 用法：python3 tests/regression_test.py index.html
# 需要 Python 的 playwright 套件和 Chromium。最後一行印出 TOTAL 3 runs; issues: 0 代表全部通過。
# 每輪：點布旗選類別 → 按住龜殼搖 6 次（檢查攤桌卦盤的虛線空位一條一條被填上） → 等古書翻到卦頁 → 檢查卦和六爻對得上、文字沒有 undefined、印章有蓋 → 產生分享卡 → 再卜一卦。
# 360 寬玩 2 輪、1000 寬玩 1 輪。第 2 輪故意選「同一個類別再問」，要出現蒙卦古訓彩蛋。另外檢查：點太快會提示多搖一下、銅錢機率接近 1:3:3:1。
import sys, os, random, base64, tempfile, pathlib
from playwright.sync_api import sync_playwright
GAME = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'index.html')
OUT = os.path.join(tempfile.gettempdir(), 'ats_test'); os.makedirs(OUT, exist_ok=True)
print('截圖與分享卡存在：', OUT)
random.seed(7)
CATS = ['career', 'love', 'money', 'health', 'all']
EGG_RUNS = {2}

def shake_once(pg, hold):
    pg.wait_for_function('!window.__ats.st.busy')
    bb = pg.locator('#shell').bounding_box()
    pg.mouse.move(bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2)
    pg.mouse.down(); pg.wait_for_timeout(hold); pg.mouse.up()

runs = []; n = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    # 第一頁先檢查銅錢機率
    pg = b.new_page(); pg.goto(pathlib.Path(GAME).as_uri())
    dist = pg.evaluate("""() => { const c={6:0,7:0,8:0,9:0}; for(let i=0;i<16000;i++) c[window.__ats.cast().v]++; return c; }""")
    ratio = {k: round(v / 16000 * 8, 2) for k, v in dist.items()}
    print('銅錢機率（理想 6:1 7:3 8:3 9:1）：', ratio)
    dist_bad = any(abs(ratio[k] - e) > .25 for k, e in [('6', 1), ('7', 3), ('8', 3), ('9', 1)])
    pg.close()
    plan = [(360, 2), (1000, 1)]
    for w, rounds in plan:
        pg = b.new_page(viewport={'width': w, 'height': 820 if w > 500 else 740})
        errs = []
        pg.on('pageerror', lambda e: errs.append('PAGEERR ' + str(e)))
        pg.on('console', lambda m: m.type == 'error' and 'fonts.g' not in m.text and errs.append('CONSOLE ' + m.text))
        pg.goto(pathlib.Path(GAME).as_uri())
        pg.click('#start'); pg.wait_for_selector('#sAsk.on')
        used = []
        for r in range(rounds):
            n += 1; rec = {'run': n, 'w': w}; issues = []
            egg = bool(n in EGG_RUNS and used)   # 這一頁已經問過某個類別，才能測「同類別再問」
            cat = used[-1] if egg else random.choice([c for c in CATS if c not in used])
            if not egg: used.append(cat)
            rec['cat'] = cat; rec['egg'] = bool(egg)
            pg.click(f'.cat[data-k="{cat}"]')
            if pg.get_attribute(f'.cat[data-k="{cat}"]', 'aria-pressed') != 'true': issues.append('category not selected')
            pg.click('#ready')
            if not egg:
                pg.wait_for_selector('#sShake.on')
                if r == 0:  # 點太快：不算一次，要提示多搖一下
                    shake_once(pg, 80); pg.wait_for_timeout(200)
                    if pg.evaluate('window.__ats.st.yaos.length') != 0: issues.append('short tap counted')
                    if '多搖' not in pg.text_content('#tip'): issues.append('no shake-more tip')
                for i in range(6):
                    shake_once(pg, random.randint(350, 700))
                    pg.wait_for_function(f'window.__ats.st.yaos.length === {i + 1}')
                    if pg.locator('#coins .coin').count() != 3: issues.append('not 3 coins')
                    if 'undefined' in pg.text_content('#yaoName'): issues.append('yaoName undefined')
                    bars = pg.locator('#hexB .bar:not(.empty)').count()
                    pg.wait_for_function(f"document.querySelectorAll('#hexB .bar:not(.empty)').length === {i + 1}")
                    if pg.locator('#hexB .bar.empty').count() != 5 - i: issues.append('dashed slots wrong')
            try: pg.wait_for_selector('#acts:not([hidden])', timeout=15000)
            except Exception:
                print('  !! 卦頁沒有出現', errs, pg.evaluate("JSON.stringify({scene:[...document.querySelectorAll('.scene.on')].map(s=>s.id), yaos:window.__ats.st.yaos, busy:window.__ats.st.busy})"))
                pg.screenshot(path=f'{OUT}/run{n}_fail.png'); raise
            info = pg.evaluate("""() => { const r = window.__ats.st.result, p = document.querySelector('#page');
                return {gua: +p.dataset.gua, egg: p.dataset.egg, name: r.g.name, lines: r.g.lines, yaos: r.yaos,
                        text: p.innerText, stamp: document.querySelector('#stamp').className + '|' + document.querySelector('#stamp').textContent}; }""")
            rec['gua'] = f"{info['gua']} {info['name']}"; rec['yaos'] = ''.join(map(str, info['yaos']))
            if egg:
                if info['egg'] != '1' or '再三瀆' not in info['text'] or '不告' not in info['stamp']: issues.append('egg page wrong')
            else:
                if info['egg'] != '0': issues.append('unexpected egg')
                if not 1 <= info['gua'] <= 64: issues.append('bad gua no')
                if ''.join(str(v % 2) for v in info['yaos']) != info['lines']: issues.append('lines do not match yaos')
                if any(v not in (6, 7, 8, 9) for v in info['yaos']) or len(info['yaos']) != 6: issues.append('bad yao values')
                if 'in' not in info['stamp'] or '斷' not in info['stamp']: issues.append('stamp missing')
            for bad in ('undefined', 'null', 'NaN'):
                if bad in info['text']: issues.append('page has ' + bad)
            pg.click('#cardBtn'); pg.wait_for_selector('#modal:not([hidden])', timeout=10000); pg.wait_for_timeout(300)
            src = pg.get_attribute('#cardImg', 'src') or ''
            if not src.startswith('data:image/png') or len(src) < 50000: issues.append('card small/missing')
            else: open(f'{OUT}/run{n}_card.png', 'wb').write(base64.b64decode(src.split(',')[1]))
            pb = pg.evaluate('window.__ats.lastCard.paperBottom')
            if pb > 1480: issues.append(f'card paper too tall {pb}')
            pg.click('#mclose'); pg.wait_for_timeout(150)
            pg.screenshot(path=f'{OUT}/run{n}.png', full_page=True)
            rec['issues'] = issues + errs; errs.clear(); runs.append(rec); print(rec)
            pg.click('#again'); pg.wait_for_timeout(300)
            if not pg.locator('#sAsk.on').count(): print('  !! again did not return to category'); rec['issues'].append('again broken')
            if pg.locator('.cat[aria-pressed="true"]').count(): rec['issues'].append('category not cleared')
        pg.close()
total = sum(len(r['issues']) for r in runs) + (1 if dist_bad else 0)
print('TOTAL', n, 'runs; issues:', total)
