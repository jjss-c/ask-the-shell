# 產生連結預覽圖 og-image.png（1200×630）
# 用法：python3 tests/make_og.py index.html
# 用遊戲開場畫面截圖：左邊油燈＋標題，右邊龜殼和三枚銅錢。改了開場畫面或龜殼、銅錢的樣子時重跑一次。
import sys, os, pathlib
from playwright.sync_api import sync_playwright
G = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'index.html')
OUT = os.path.join(os.path.dirname(G), 'og-image.png')
with sync_playwright() as p:
    pg = p.chromium.launch().new_page(viewport={'width': 1200, 'height': 630})
    pg.goto(pathlib.Path(G).as_uri()); pg.wait_for_timeout(1500)
    pg.evaluate("""() => {
      document.querySelector('#snd').hidden = true; document.querySelector('.foot').hidden = true;
      document.querySelector('#start').hidden = true; document.querySelector('.desc').hidden = true;
      document.querySelectorAll('.glow,.flame').forEach(e => e.style.animation = 'none');
      const st = document.querySelector('#stage'); st.style.maxWidth = '1200px'; st.style.padding = '0'; st.style.minHeight = '630px';
      const s = document.querySelector('#sIntro'); s.style.cssText = 'display:flex;flex-direction:row;align-items:center;justify-content:center;gap:70px;height:630px;animation:none';
      const left = document.createElement('div'); left.append(...[...s.children]); s.append(left);
      const right = document.createElement('div'); right.style.cssText = 'width:300px;text-align:center';
      right.innerHTML = '<div style="width:250px;margin:0 auto">' + document.querySelector('#shell').innerHTML + '</div>' +
        '<div class="coins" style="height:auto;margin-top:16px">' + [false, true, false].map((b, i) => window.__ats.coinSVG(b, i)).join('') + '</div>' +
        '<p class="sub" style="margin:18px 0 0;letter-spacing:.3em">搖龜殼 · 擲銅錢 · 翻古書</p>';
      s.append(right);
    }""")
    pg.wait_for_timeout(1200)
    pg.screenshot(path=OUT)
print('已存：', OUT)
