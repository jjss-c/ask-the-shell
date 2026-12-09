<a id="zh"></a>

# 來一卦吧 🐢🪙

**中文** ｜ [English](#en)

心裡默念一件放不下的事，搖動龜殼擲六次銅錢，古書會翻到屬於你的那一卦，鐵口直斷。

易經銅錢卦的網頁小工具，用手機或電腦的瀏覽器打開就能玩，不用下載、不用註冊。純屬娛樂，如有雷同，便是天意。

**👉 [立即試玩](https://jjss-c.github.io/ask-the-shell/)**

| 搖卦 | 卦頁 | 分享卡 |
| --- | --- | --- |
| ![按住刻著類別的龜殼搖，卦盤由下往上填](screenshots/shake-mobile.png) | ![古書翻到你的那一卦，蓋上朱砂印章](screenshots/page-mobile.png) | ![黑金底、宣紙卡片的分享卡](screenshots/share-card.jpg) |

## 怎麼玩

1. **選類別**：五個龜殼上刻著事業學業、感情人際、財運、健康、綜合，點一個，然後在心裡默念你的問題（不用打字）。
2. **搖卦**：按住龜殼搖一搖、放開倒出三枚銅錢；手機也可以真的搖。一共擲六次，卦盤的六條虛線由下往上一條一條填滿。
3. **翻書**：古書打開、書頁翻動，停在你的那一卦，蓋上朱砂紅的「斷」字印章。卦辭、白話解說和你問的類別由上往下排，手機上也好讀。
4. **分享**：產生分享卡傳給朋友，或再卜一卦。

還有一個藏起來的彩蛋：同一件事一直問的話……古書可能不太想理你。

## 內容

- **64 卦**，每卦有《周易》的卦辭原文、白話總斷，和五個類別各自的斷語
- **傳統銅錢卦算法**：每次擲三枚銅錢，背面算 3、有字的一面算 2，加起來得到老陰、少陽、少陰、老陽
- 卦辭逐卦對照過《周易》原文；白話解說全部是自己寫的，不是出自《易經》，也沒有抄網路上的解說

## 技術

整個遊戲只有一個 `index.html`：

- 龜殼、銅錢、古書、朱砂印章、四角的祥雲都用 SVG 和 CSS 畫，沒有任何圖片素材
- 搖殼、銅錢落桌、翻書、蓋章的聲音用 Web Audio API 即時合成
- 手機可以用動作感應真的搖（iPhone 要先同意），支援的 Android 手機還會震動
- 分享卡用 Canvas 繪製（1080×1620），手機可以透過系統分享選單直接傳到 LINE、IG 或存進相簿，卡片下方印有遊戲網址
- 唯一的外部資源是 Google Fonts 的「霞鶩文楷 TC」和「Noto Serif TC」字型

## 怎麼做出來的

這是我的第二個 **vibe coding** 作品：我不會寫程式，用 Claude Code 以聊天的方式做出來。第一個作品是聖誕節的[北極郵局](https://jjss-c.github.io/arctic-post/)。

這次學到的新東西：

- **讓 AI 檢查 AI**：古文是 AI 憑記憶寫的，看起來都很像，人眼很難發現少一個字。所以請 Claude 寫好以後，再用程式抓下《周易》原文逐字比對。
- **原文和新寫的要分清楚**：卦辭是兩三千年前的原文，一個字都不能改；白話解說是新寫的，可以大改。兩邊分開標示，審稿時才不會搞混。
- **邊做邊學**：64 卦的內容稿每一卦都附了白話的學習小筆記，審稿的同時也順便學易經。

完整的開發紀錄在 [DEVLOG.md](DEVLOG.md)。

### 版本演進

| 版本 | 改了什麼 |
| --- | --- |
| v1.3.1 | 手機實測後的小修正：卦辭改回橫的（直的在手機上會被拆開）、搖卦提示更短、卦盤加寬、聲音按鈕不再擋到書頁 |
| v1.3 | 拿掉算命攤，少滑很多：改成點刻字的龜殼選類別、銅錢放大兩倍、卦辭直排（卦頁和分享卡）、四角加祥雲、小字放大 |
| v1.1 | 加上算命攤場景：點布旗選類別、桌上卦盤顯示搖卦進度、古書攤在桌上；電腦也能下載分享卡 |
| v1 | 第一版：搖卦、翻書、64 卦、朱砂印章、音效、分享卡、同一件事一直問的彩蛋 |

## 版權

© 2026 jjss-c。原始碼公開供參考與觀看，未提供開源授權；如需使用或改作，請先聯絡作者。卦辭出自《周易》。

---

<a id="en"></a>

# Ask the Shell 🐢🪙

[中文](#zh) ｜ **English**

Think of one thing that is on your mind. Shake a tortoise shell and throw three coins, six times. An old book opens to your hexagram and gives you a clear answer.

This is a small web tool for I Ching coin reading. (The I Ching, or "Book of Changes," is a very old Chinese book. People have used it to ask about the future for about 3,000 years.) You can use it in the browser on your phone or computer. You don't need to download anything or sign up. It is just for fun. If it comes true, it must be fate!

> **Note:** The tool is only in Traditional Chinese for now.

**👉 [Try it now](https://jjss-c.github.io/ask-the-shell/)**

## How it works

1. **Choose a topic**: Tap one of five tortoise shells. Each shell has a topic on it: work and school, love and people, money, health, or everything. Then think of your question. You don't type it.
2. **Shake**: Hold the shell to shake it, and let go to drop three coins. On a phone, you can also really shake the phone. You do this six times. There are six empty lines on a small wooden board. Each time, one line is filled in, from the bottom to the top.
3. **The book opens**: The pages turn and stop at your hexagram. A red stamp with the word "斷" (the answer) lands on the page. The old text comes first. The everyday reading and your topic come under it, so it is easy to read on a phone.
4. **Share**: Make a share card for your friends, or ask again.

There is also one hidden surprise. If you keep asking about the same thing… the old book may not want to answer you.

## What's inside

- **64 hexagrams**. Each one has the original text from the I Ching, a short reading in everyday Chinese, and a reading for each of the five topics.
- **The traditional coin method**: For each throw, the back of a coin counts as 3 and the front counts as 2. The total tells you which kind of line you get.
- I checked the original text of every hexagram, one by one. I wrote all the everyday readings myself. They are not from the I Ching, and I did not copy them from the internet.

## Tech

The whole tool is one file: `index.html`.

- The shell, coins, book, red stamp and the gold clouds in the corners are drawn with SVG and CSS. There are no image files.
- The sounds (shaking, coins falling, pages turning, the stamp) are made by code in real time with the Web Audio API.
- On a phone, you can really shake to play (on iPhone, you need to say yes first). Some Android phones also vibrate.
- The share card is drawn on a Canvas (1080×1620). On a phone, you can use the share menu to send it to LINE or Instagram, or save it to your photos. The link to the tool is printed on the card.
- The only things from outside the file are two fonts from Google Fonts: "LXGW WenKai TC" and "Noto Serif TC".

## How it was made (a beginner's diary)

This is my second **vibe coding** project. I don't write code. I made it with Claude Code just by chatting. My first project was [Arctic Post](https://jjss-c.github.io/arctic-post/), a Christmas game.

New things I learned this time:

- **Let the AI check the AI**: Claude wrote the old Chinese text from memory. All of it looks old and correct, so it is very hard for a person to see one missing word. After Claude wrote it, a small program downloaded the original I Ching text and checked every word.
- **Keep the old text and the new text apart**: The original text is about 3,000 years old, so I can't change even one word. The everyday readings are new, so I can change them a lot. I marked the two parts clearly, so I don't mix them up when I check them.
- **Learn while you make**: For every hexagram, my review notes have a short, easy explanation. So I learn about the I Ching while I check the text.

The full dev log is in [DEVLOG.md](DEVLOG.md). It is in Chinese.

### Versions

| Version | What changed |
| --- | --- |
| v1.3.1 | Small fixes after testing on phones. The old text goes left to right again (top to bottom was hard to read on a small screen). A shorter tip, a wider board, and the sound button no longer covers the page. |
| v1.3 | No more fortune-teller's table, so you scroll much less. Now you tap a shell with a topic on it. The coins are twice as big. The old text goes from top to bottom (on the page and the share card). Gold clouds in the corners, and bigger small text. |
| v1.1 | A fortune-teller's table: tap a flag to choose a topic, see your progress on the table, and the book opens on the table. You can also download the share card on a computer. |
| v1 | First version: shaking, the book, 64 hexagrams, the red stamp, sounds, the share card, and the "same question again" surprise |

## Copyright

© 2026 jjss-c. Anyone can read the source code, but it has no open-source license. Please ask me before you use it or change it. The original hexagram texts are from the I Ching.
