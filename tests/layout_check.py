# 來一卦吧 版面檢查：360、390、412 寬的手機和 1100 寬的電腦，各玩一輪
# 用法：python3 tests/layout_check.py index.html
# 每個寬度都強制擲出「卦辭＋白話最長」的那一卦和類別，每個畫面截圖並列出超出框的文字。
# 也檢查：選類別的五個龜殼不能擋到標題和說明；搖卦提示只佔一行、卦盤記號不貼右框；搖卦時銅錢出現、說明文字出現，銅錢的位置都不能移動。
# 每行結尾是 [] 代表沒問題。最後也會檢查彩蛋頁，並把最長的分享卡存下來看網址有沒有被宣紙蓋到。
import sys, os, base64, tempfile, pathlib
from playwright.sync_api import sync_playwright
G = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'index.html')
OUT = os.path.join(tempfile.gettempdir(), 'ats_layout'); os.makedirs(OUT, exist_ok=True); print('截圖存在：', OUT)
JS = """() => { const bad=[]; const st=document.querySelector('#stage').getBoundingClientRect();
 document.querySelectorAll('.scene.on *, .foot *').forEach(el=>{ if(!el.childNodes.length) return; const hasText=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()); if(!hasText) return;
  const r=el.getBoundingClientRect(); if(!r.width) return; const cs=getComputedStyle(el); if(cs.visibility==='hidden'||cs.opacity==='0') return;
  if(el.closest('svg')) return;
  if(el.scrollWidth>el.clientWidth+2 && cs.overflow!=='visible') bad.push('scroll:'+el.tagName+'#'+el.id+' '+el.textContent.slice(0,20));
  if(r.left<st.left-1||r.right>st.right+1||r.right>innerWidth) bad.push('out:'+el.tagName+'.'+el.className+' '+el.textContent.slice(0,20)+' '+Math.round(r.left)+'-'+Math.round(r.right));
 });
 const p=document.querySelector('#page'); if(p && !p.hidden){ const pr=p.getBoundingClientRect(), s=document.querySelector('#stamp').getBoundingClientRect();
   p.querySelectorAll('p,h2,span.lab').forEach(t=>{ const tr=t.getBoundingClientRect(); if(tr.right>pr.right-30) bad.push('into-binding:'+t.id); });
   if(s.bottom>pr.bottom+2) bad.push('stamp outside page'); }
 // 選類別：五個龜殼不能擋到標題、提示和「閉上眼默念」說明
 const hit=(a,b)=>a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1;
 const vis=el=>{ const r=el.getBoundingClientRect(); return r.width&&r.height&&el.offsetParent!==null&&!el.closest('[hidden]'); };
 const shells=[...document.querySelectorAll('.scene.on .cat')].filter(vis);
 const texts=[...document.querySelectorAll('.scene.on h2, .scene.on #pick, .scene.on #think')].filter(vis);
 shells.forEach(f=>texts.forEach(c=>{ if(hit(f.getBoundingClientRect(),c.getBoundingClientRect())) bad.push('shell-covers:'+(c.id||c.tagName)+' by '+f.dataset.k); }));
 // 搖卦：提示文字只佔一行；卦盤上「老陰 ×」等記號離右框至少 8 像素；龜殼和卦盤並排
 const tip=document.querySelector('.scene.on #tip'); if(tip&&vis(tip)&&tip.textContent){ const lh=parseFloat(getComputedStyle(tip).lineHeight); const rg=document.createRange(); rg.selectNodeContents(tip); if(tip.textContent.length<20&&rg.getBoundingClientRect().height>lh*1.5) bad.push('tip wraps'); }
 const hb=document.querySelector('.scene.on #hexB'); if(hb&&vis(hb)){ const br=hb.getBoundingClientRect();
   hb.querySelectorAll('em').forEach(e=>{ if(e.getBoundingClientRect().right>br.right-8) bad.push('mark near edge:'+e.textContent); });
   const sr=document.querySelector('#shell').getBoundingClientRect(); if(sr.bottom<br.top) bad.push('shell and board not side by side'); }
 return bad; }"""
LONGEST = """() => { const G=window.__ats.GUA; let best=null;
  for(const g of G) for(const k of Object.keys(g.cat)){ const n=g.ci.length+g.zong.length+g.cat[k].length; if(!best||n>best.n) best={n,i:g.no-1,k,name:g.name}; }
  return best; }"""
def shake(pg):
    pg.wait_for_function('!window.__ats.st.busy')
    bb = pg.locator('#shell').bounding_box(); pg.mouse.move(bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2)
    pg.mouse.down(); pg.wait_for_timeout(400); pg.mouse.up()
with sync_playwright() as p:
    b = p.chromium.launch()
    for w in [360, 390, 412, 1100]:
        pg = b.new_page(viewport={'width': w, 'height': 760 if w < 500 else 860}); pg.goto(pathlib.Path(G).as_uri())
        pg.wait_for_timeout(500)
        best = pg.evaluate(LONGEST)
        if w == 360: print('最長內容：', best)
        pg.evaluate(f"window.__ats.force = {best['i']}")
        pg.screenshot(path=os.path.join(OUT, f'{w}_1intro.png')); print(w, 'intro', pg.evaluate(JS))
        pg.click('#start'); pg.click(f".cat[data-k='{best['k']}']"); pg.wait_for_timeout(500)
        pg.screenshot(path=os.path.join(OUT, f'{w}_2ask.png')); print(w, 'ask', pg.evaluate(JS))
        pg.click('#ready'); pg.wait_for_selector('#sShake.on')
        # 第一次擲：記下「還沒有銅錢」「銅錢剛落下、說明還沒出現」「說明出現」三個時間點的銅錢位置，要一樣
        COINPOS = "() => { const r = document.querySelector('#coins').getBoundingClientRect(); return [Math.round(r.top), Math.round(r.height)]; }"
        pg.wait_for_timeout(700)  # 等畫面淡入（會往上滑 8 像素）結束再量
        pos = [pg.evaluate(COINPOS)]
        shake(pg); pg.wait_for_function("document.querySelectorAll('#coins .coin').length === 3")
        if pg.evaluate("document.querySelector('#yaoName').textContent") == '': pos.append(pg.evaluate(COINPOS))
        pg.wait_for_function("document.querySelector('#yaoName').textContent !== ''"); pos.append(pg.evaluate(COINPOS))
        print(w, 'coins move', [] if len(pos) == 3 and len(set(map(tuple, pos))) == 1 else ['coins moved ' + str(pos)])
        pg.wait_for_function('window.__ats.st.yaos.length === 1')
        for i in range(1, 3): shake(pg); pg.wait_for_function(f'window.__ats.st.yaos.length === {i + 1}')
        pg.wait_for_timeout(700); pg.screenshot(path=os.path.join(OUT, f'{w}_3shake.png')); print(w, 'shake', pg.evaluate(JS))
        for i in range(3, 6): shake(pg); pg.wait_for_function(f'window.__ats.st.yaos.length === {i + 1}')
        pg.wait_for_selector('#sBook.on'); pg.wait_for_timeout(1500)
        pg.screenshot(path=os.path.join(OUT, f'{w}_4book.png')); print(w, 'book', pg.evaluate(JS))
        pg.wait_for_selector('#acts:not([hidden])', timeout=15000); pg.wait_for_timeout(400)
        pg.screenshot(path=os.path.join(OUT, f'{w}_5page.png'), full_page=True); print(w, 'page', pg.evaluate(JS))
        if w == 360:
            pg.click('#cardBtn'); pg.wait_for_selector('#modal:not([hidden])'); pg.wait_for_timeout(300)
            src = pg.get_attribute('#cardImg', 'src'); open(os.path.join(OUT, 'longest_card.png'), 'wb').write(base64.b64decode(src.split(',')[1]))
            print('最長分享卡宣紙底部 y =', pg.evaluate('window.__ats.lastCard.paperBottom'), '（要小於 1480，網址框從 1500 開始）')
            pg.screenshot(path=os.path.join(OUT, f'{w}_6modal.png')); pg.click('#mclose')
        # 彩蛋頁
        pg.click('#again'); pg.click(f".cat[data-k='{best['k']}']"); pg.click('#ready')
        pg.wait_for_selector('#acts:not([hidden])', timeout=15000); pg.wait_for_timeout(300)
        pg.screenshot(path=os.path.join(OUT, f'{w}_7egg.png'), full_page=True); print(w, 'egg', pg.evaluate(JS))
        if w == 360:
            pg.click('#cardBtn'); pg.wait_for_selector('#modal:not([hidden])'); pg.wait_for_timeout(300)
            src = pg.get_attribute('#cardImg', 'src'); open(os.path.join(OUT, 'egg_card.png'), 'wb').write(base64.b64decode(src.split(',')[1]))
        pg.close()
