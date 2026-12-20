"""Canonical InvestMQuest site header (imq-nav) blocks.

synced from financial-analysis-bot/scripts/site_nav.py — do not edit by hand
(regenerate with:
  python3 -c "import sys; sys.path.insert(0,'<financial-analysis-bot>/scripts');
              import site_nav; print(site_nav.full_nav_block('pick','qus'))"
 and likewise 'qtw'; each block is full_nav_block(group, item) verbatim:
 <style id=imq-nav-style> + <header class=imq-nav-root> + dropdown <script>).

Synced 2026-07-07（整站 IA v2：三群 研究/市場/工具 → 四群 選股/研究/市場/系統；
QGM 自「工具 quant」移入「選股 pick」，group key 一律 'pick'）。
2026-07-09 補：市場群加入「總經深度報告」(/macro/)，us/tw 兩塊皆已同步。
2026-07-10 補：選股主控台整併——精選清單／Pipeline 漏斗／決策引擎三條收斂進
/cockpit/ 單一入口（標籤改「選股主控台」），下拉自 9 條瘦身為 6 條，us/tw 兩塊皆已同步。
2026-07-11 補：整站 nav 重排——頂層順序改「首頁·市場·選股·研究·心智模型·系統·使用指南·搜尋」；
「使用說明」改「使用指南」；新增頂層「搜尋」(/search.html)；研究群首增「個股總覽」(/t/)；
市場群增「資產輪動雷達」(/rotation/radar.html)；系統群增「裁決實績」(/track-record/)與「公開資料」(/data.html)；
us/tw 兩塊皆已由 canonical full_nav_block 重生為 byte-identical。
2026-07-16 補：市場群 monitor 之後加入「偵測警報網」(/detective/)，us/tw 兩塊皆已同步。

Pages must insert NAV_BLOCKS[market] immediately after <body>, separated by a
single newline — mirroring site_nav.py's idempotent injector, so re-running
that injector over docs/ leaves these pages byte-identical.
2026-08-20 補（intel 2.0 Phase C）：canonical 大改後全量重生——市場群 13→7（monitor／
偵測警報網／產業輪動／擁擠交易／regime／催化劑 六條目收斂進 /intel/ 情報監視器分頁殼，
intel 升首位；每日簡報 08-17 掛回；補齊 07-17 以來累積的頂層「投資流程」等變更）。
us/tw 兩塊皆由 canonical full_nav_block 重生、byte-identical 驗證通過。
2026-08-20 補（研究區整併第二階段，nav 瘦身）：研究 ▾ 由 7 項收斂為 3 項——「個股研究」
(/t/)／「產業研究」(/id/)／「Tier Matrix」(/id/tier_matrix.html)。移除的 4 項（個股 DD／
供應鏈地圖／多股對比／期望落差綜合研判）已於研究區整併第一階段（20260820）收進 /t/ 或
/id/ 分頁。us/tw 兩塊研究下拉皆已同步；其餘群不受影響，只手動替換研究下拉區塊字元。
2026-08-23 補（系統群 nav 整併 phase 0 catch-up）：補齊「選股入口整頓第二批」落後——
選股群收斂為單一「選股主控台」，改渲染成頂層直連（不再是下拉）；系統群加回「市場偵探」
("det", /detective/，排首位)。us/tw 兩塊已由 canonical full_nav_block('pick', 'qus'/'qtw')
重生為 byte-identical（見 financial-analysis-bot notes/site-internal/root/
_consolidation_system_20260823.md）。
2026-08-23 補（系統群 nav 瘦身 phase 2）：MENU["system"] 8→4 項，只留系統主控台
(/long-track/，原「追蹤總覽」改名)／量化回測／期貨部位計算機／公開資料；市場偵探／
裁決實績／持倉週掃／實單主系統四個下拉項移除（頁面仍可直達，只是不進系統群選單）。
us/tw 兩塊已由 canonical full_nav_block('pick','qus'/'qtw') 重生為 byte-identical。
2026-09-13 補：同步 canonical 的「模擬」入口，置於「系統」之後。
2026-09-23 補：研究 ▾ 下拉新增「個股儀表板」(/stock-dash/)，緊接在「個股研究」之後；
us/tw 兩塊皆已由 canonical full_nav_block('pick','cockpit') 重生為 byte-identical。
2026-09-23 晚補：研究 ▾ 下拉新增「投資想法」(/ideas/)，置於「產業研究」之後、「Tier
Matrix」之前——canonical 同日同步。us/tw 兩塊皆已由 canonical
full_nav_block('pick','cockpit') 重生為 byte-identical。
2026-09-30 補（catch-up，含 09-24／09-25 落後）：研究 ▾ 下拉緊接「個股儀表板」之後
新增「ETF 儀表板」(/etf-dash/，canonical 2026-09-24 新增) 與「主動式 ETF」
(/active-etf/，canonical 2026-09-25 新增)；「個股研究」標籤改「研究清單」（canonical
2026-09-30，個股內容併入個股儀表板）。us/tw 兩塊皆已由 canonical
full_nav_block('pick','qus'/'qtw') 重生為 byte-identical。
2026-10-05 補：研究 ▾ 下拉緊接「研究清單」之後加回「DD Screener」(/dd-screener/)——
canonical 同日同步。us/tw 兩塊皆已由 canonical full_nav_block 重生為 byte-identical。
2026-10-08 補：市場 ▾ 下拉緊接「總經深度報告」之後新增「總經資料庫」(/macro/db/)——
canonical 同日同步，已重新驗證對 canonical byte-identical。
2026-10-16 補：市場 ▾ 下拉緊接「總經資料庫」之後新增「AI 信用監測」(/ai-credit/)——
canonical 同日同步。
2026-10-19 補（catch-up）：市場 ▾ 補「台股籌碼」「韓股籌碼」，選股 ▾ 補「CAN SLIM 選股」；研究 ▾ 拿掉「Tier Matrix」，頂層拿掉「使用指南」。QGM 已不在選單，us／tw 兩塊由 canonical full_nav_block('pick','qus'/'qtw') 重生為 byte-identical，只剩群高亮。
2026-10-21 補：市場 ▾ 拆組——市場 ▾ 只留 5 項（市況主控台／情報監視器／每日簡報／資產輪動雷達／財報分析），
新增下拉「總經與籌碼 ▾」(group "macrochip"，排市場之後、選股之前，7 項：總經深度報告／總經資料庫／
AI 信用監測／台股籌碼／韓股籌碼／全球市場／產業板塊)。canonical 同日同步，已驗證 byte-identical（us/tw 兩塊）。
2026-10-24 補：頂層重新排序——首頁｜市場 ▾｜總經與籌碼 ▾｜研究 ▾｜選股｜系統 ▾｜投資流程｜模擬｜心智模型｜搜尋（只換位置）。canonical 同日同步，已驗證 byte-identical（us/tw 兩塊）。
2026-10-30 補：研究 ▾ 下拉緊接「DD Screener」之後新增「RS 排行」(/screeners.html)——canonical 同日同步，已驗證 byte-identical（us/tw 兩塊）。
2026-11-03 補：總經與籌碼 ▾ 下拉緊接「韓股籌碼」之後新增「美股籌碼」(/us-chips/)——canonical 同日同步，已驗證 byte-identical（us/tw 兩塊）。
2026-11-21 補：研究 ▾ 下拉緊接「CAN SLIM 選股」之後新增「大跌領導股」(/leaders/)——canonical 同日同步，已驗證 byte-identical（us/tw 兩塊）。
2026-12-07 補：研究 ▾ 下拉緊接「大跌領導股」之後新增「個股燈號」(/lamps/)——canonical 同日同步，已驗證 byte-identical（us/tw 兩塊）。
2026-12-08 補：美術改版 D（深藍典藏）——canonical 只改 NAV_STYLE，us/tw 兩塊的 <style id="imq-nav-style"> 整段同步，選單與 script 不變，已驗證 byte-identical（us/tw 兩塊）；inject_nav.py 直接讀本檔 NAV_BLOCKS，不另存副本。
2026-12-17 補：市場 ▾ 在「每日簡報」之後新增「每日功課」(/homework/)；研究 ▾ 在「個股儀表板」之後新增「護城河資料庫」(/moat/)、移除「研究清單」(/t/)——canonical 同日同步，已驗證 byte-identical。
2026-12-20 補：研究 ▾ 移除「個股裁決實績」(/track-record/，頁面已撤下)；首頁之後補上 12-18 的「台股專區」(/tw/)——canonical 同步，已驗證 byte-identical。
"""

# market -> canonical header block ('us' -> /qgm/ active, 'tw' -> /qgm-tw/ active)
NAV_BLOCKS = {
    "us": """<style id="imq-nav-style">
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&family=Playfair+Display:wght@700&family=IBM+Plex+Mono:wght@400;500;600&display=swap');
/* 2026-12-08 美術改版 D（深藍典藏）：共用色票與字體。變數一律 --imq- 開頭；--imq-bg／--imq-accent 已被 data、search、t、track-record、mental-models 五頁自己用掉，所以底色叫 paper。A 版留下的 --imq-red、--imq-f-logo／head／sans 保留成別名。站頭只用這些變數畫自己，不改各頁內文。 */
:root{--imq-paper:#f5f1e8;--imq-surface:#fffdf8;--imq-ink:#0c1a30;--imq-ink2:#4c5a72;--imq-ink3:#8590a3;--imq-line:#e3dccd;--imq-rule:#0a1d3b;--imq-navy:#0a1d3b;--imq-navy2:#132f5c;--imq-brass:#b8924a;--imq-brass2:#d9bd84;--imq-brass-ink:#9a7430;--imq-up:#1c7a4a;--imq-down:#b83a2e;--imq-red:#b83a2e;--imq-track:#e8e1d2;--imq-grid:#ebe5d8;--imq-zebra:#faf6ec;--imq-sh:0 1px 2px rgba(10,29,59,.05),0 10px 30px rgba(10,29,59,.07);--imq-band:radial-gradient(90% 130% at 85% 0%,#1d4480 0%,#132f5c 34%,#0a1d3b 78%);--imq-s1:#1f4e96;--imq-s2:#a97a25;--imq-s3:#1f8a70;--imq-s4:#b83a2e;--imq-s5:#7a5bb5;--imq-s6:#d4628f;--imq-f-display:'Noto Serif TC',Georgia,serif;--imq-f-brand:'Playfair Display','Noto Serif TC',Georgia,serif;--imq-f-body:'Inter','Noto Sans TC',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;--imq-f-num:'IBM Plex Mono',ui-monospace,SFMono-Regular,Menlo,monospace;--imq-f-logo:var(--imq-f-brand);--imq-f-head:var(--imq-f-display);--imq-f-sans:var(--imq-f-body)}
/* 2026-10-29 持有人不要連結沒點藍、點過變紫：:where 權重為 0，各頁自己寫的連結顏色都會蓋過，只取代瀏覽器預設色（2026-12-08 改 --imq-ink） */
:where(a){color:#0c1a30}
.imq-nav-root{position:sticky;top:0;display:block;background:var(--imq-navy);color:#fff;margin:0;padding:0 20px;border:0;border-bottom:1px solid rgba(217,189,132,.3);border-radius:0;box-shadow:none;backdrop-filter:none;height:auto;min-height:0;font-size:13.5px;line-height:1.3;text-align:left;font-family:var(--imq-f-body);font-style:normal;z-index:1000}
.imq-nav-inner{box-sizing:border-box;max-width:1140px;height:60px;margin:0 auto;padding:0;position:relative;display:flex;flex-direction:row;flex-wrap:nowrap;align-items:stretch;justify-content:space-between;gap:16px}
.imq-logo{display:block;align-self:center;flex-shrink:0;font-family:var(--imq-f-brand) !important;font-size:20px;font-weight:700;font-style:normal;letter-spacing:.005em;line-height:1.2;white-space:nowrap;color:#fff !important;text-decoration:none !important;background:none !important;padding:0 !important;margin:0;border:0}
.imq-logo:hover{color:#fff !important;text-decoration:none !important}
.imq-logo span{color:var(--imq-brass2)}
.imq-menu{position:static;display:flex;justify-content:flex-end;align-items:stretch;flex-wrap:nowrap;gap:0;margin:0 0 0 auto;padding:0;list-style:none;background:none;border:0;box-shadow:none}
.imq-menu > a,.imq-dd-btn{display:inline-flex;align-items:center;gap:4px;height:auto;margin:0;padding:2px 13px 0;border:0;border-radius:0;background:none;box-shadow:inset 0 -2px 0 transparent;color:rgba(255,255,255,.72) !important;font-family:var(--imq-f-body);font-size:13.5px;font-weight:500;font-style:normal;letter-spacing:.03em;line-height:1.3;text-transform:none;text-decoration:none !important;white-space:nowrap;cursor:pointer;transition:color .15s}
.imq-menu > a:hover,.imq-dd-btn:hover,.imq-dd:hover > .imq-dd-btn,.imq-dd.open > .imq-dd-btn{color:#fff !important;background:none}
.imq-menu > a.active,.imq-dd.active > .imq-dd-btn{color:#fff !important;background:none;box-shadow:inset 0 -2px 0 var(--imq-brass2)}
.imq-dd{position:relative;display:flex;align-items:stretch}
.imq-dd-menu{display:none;position:absolute;top:100%;left:0;margin:0;padding:6px 0;min-width:190px;background:var(--imq-navy);border:1px solid rgba(217,189,132,.5);border-radius:6px;box-shadow:0 14px 34px rgba(5,14,30,.32),0 2px 6px rgba(5,14,30,.2);text-align:left;z-index:1001}
.imq-dd:hover .imq-dd-menu,.imq-dd:focus-within .imq-dd-menu,.imq-dd.open .imq-dd-menu{display:block}
.imq-dd-menu a{display:block;margin:0;padding:8px 16px;border:0;border-radius:0;background:none;box-shadow:none;color:rgba(255,255,255,.78) !important;font-family:var(--imq-f-body);font-size:13.5px;font-weight:500;letter-spacing:.02em;line-height:1.4;text-decoration:none !important;white-space:nowrap;transition:color .12s,background .12s}
.imq-dd-menu a:hover{color:#fff !important;background:rgba(217,189,132,.12)}
.imq-dd-menu a.active{color:var(--imq-brass2) !important;font-weight:600;background:rgba(217,189,132,.08)}
.imq-caret{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;font-size:10px;opacity:.55;margin-left:1px}
.imq-subnav{background:var(--imq-navy2);margin:0;padding:0 20px;border:0;border-bottom:1px solid rgba(217,189,132,.22);font-family:var(--imq-f-body)}
.imq-subnav-inner{box-sizing:border-box;max-width:1140px;margin:0 auto;padding:0;display:flex;flex-wrap:wrap;gap:0 4px}
.imq-subnav a{margin:0;padding:9px 10px 8px;border:0;border-radius:0;background:none;box-shadow:inset 0 -2px 0 transparent;color:rgba(255,255,255,.66) !important;font-size:12.5px;font-weight:500;letter-spacing:.03em;line-height:1.4;text-decoration:none !important}
.imq-subnav a:hover{color:#fff !important;background:none}
.imq-subnav a.active{color:#fff !important;font-weight:600;background:none;box-shadow:inset 0 -2px 0 var(--imq-brass2)}
@media(min-width:1280px){.imq-nav-inner,.imq-subnav-inner,html body .wrap,html body .container,html body .masthead-inner,html body .crumb,html body .header-inner,html body .hero-inner,html body .cover-inner,html body header.top .inner,html body header.masthead .inner,html body header.site .inner,html body header.dd-head .hrow,html body header.top .hdr-row,html body .imq-foot .in,html body #tw .container,html body #us .container,html body #global .container,html body .lc-wrap,html body .course-nav-inner,html body .mm-hero,html body .mm-table-wrap,html body .mm-lolla-inner,html body .mm-tray-inner,html body .v19-frame{max-width:max(1240px,min(1700px,calc(100% - 48px)))}html body .shell,html body header.site .hdr-inner{max-width:max(1480px,min(1700px,calc(100% - 48px)))}html.imq-wb body{max-width:max(var(--imq-wb0),min(1700px,calc(100% - 48px)))}html.imq-wm body main,html.imq-wm body main.page{max-width:max(var(--imq-wm0),min(1700px,calc(100% - 48px)))}html body .v19-frame{width:auto}html body.v19-dd main.page{min-width:0}}
@media(max-width:900px){
  .imq-nav-root{padding:0 12px}
  .imq-nav-inner{height:auto;flex-wrap:wrap;gap:0;padding:10px 0 0}
  .imq-logo{width:100%;padding:0 0 2px 2px !important}
  .imq-menu{width:100%;margin:0;justify-content:flex-start;flex-wrap:wrap}
  .imq-menu > a,.imq-dd-btn{font-size:13px;padding:9px 8px 8px;letter-spacing:.02em}
  .imq-dd{position:static}
  .imq-dd-menu{top:100%;left:0;right:0;min-width:0;padding:4px 0}
  .imq-dd:hover .imq-dd-menu,.imq-dd:focus-within .imq-dd-menu,.imq-dd.open .imq-dd-menu{display:grid;grid-template-columns:1fr 1fr}
  .imq-dd-menu a{white-space:normal;padding:9px 14px}
  .imq-subnav{padding:0 12px}
  .imq-subnav a{font-size:12px;padding:8px 8px 7px}
}
</style>
<header class="imq-nav-root">
  <div class="imq-nav-inner">
    <a class="imq-logo" href="/">InvestMQuest<span>.</span> Research</a>
    <nav class="imq-menu">
      <a href="/">首頁</a>
      <a href="/tw/">台股專區</a>
      <div class="imq-dd">
        <button type="button" class="imq-dd-btn">市場<span class="imq-caret">▾</span></button>
        <div class="imq-dd-menu">
          <a href="/market/">市況主控台</a>
          <a href="/intel/">情報監視器</a>
          <a href="/briefing/">每日簡報</a>
          <a href="/homework/">每日功課</a>
          <a href="/rotation/radar.html">資產輪動雷達</a>
          <a href="/markets.html">風險偏好儀表</a>
          <a href="/earnings/">財報分析</a>
        </div>
      </div>
      <div class="imq-dd">
        <button type="button" class="imq-dd-btn">總經與籌碼<span class="imq-caret">▾</span></button>
        <div class="imq-dd-menu">
          <a href="/macro/">總經深度報告</a>
          <a href="/macro/db/">總經資料庫</a>
          <a href="/ai-credit/">AI 信用監測</a>
          <a href="/tw-chips/">台股籌碼</a>
          <a href="/kr-chips/">韓股籌碼</a>
          <a href="/us-chips/">美股籌碼</a>
        </div>
      </div>
      <div class="imq-dd">
        <button type="button" class="imq-dd-btn">研究<span class="imq-caret">▾</span></button>
        <div class="imq-dd-menu">
          <a href="/stock-dash/">個股儀表板</a>
          <a href="/moat/">護城河資料庫</a>
          <a href="/dd-screener/">DD Screener</a>
          <a href="/screeners.html">RS 排行</a>
          <a href="/canslim/">CAN SLIM 選股</a>
          <a href="/leaders/">大跌領導股</a>
          <a href="/lamps/">個股燈號</a>
          <a href="/etf-dash/">ETF 儀表板</a>
          <a href="/active-etf/">主動式 ETF</a>
          <a href="/id/">產業研究</a>
          <a href="/ideas/">投資想法</a>
        </div>
      </div>
      <a href="/cockpit/" class="active">選股</a>
      <div class="imq-dd">
        <button type="button" class="imq-dd-btn">系統<span class="imq-caret">▾</span></button>
        <div class="imq-dd-menu">
          <a href="/long-track/">系統主控台</a>
          <a href="/backtest/">量化回測</a>
          <a href="/tools/">期貨部位計算機</a>
          <a href="/data.html">公開資料</a>
        </div>
      </div>
      <a href="/flow/">投資流程</a>
      <a href="/simulation/">模擬</a>
      <a href="/mental-models/">心智模型</a>
      <a href="/search.html">搜尋</a>
    </nav>
  </div>
</header>
<script>(function(){document.querySelectorAll('.imq-dd-btn').forEach(function(btn){btn.addEventListener('click',function(e){e.preventDefault();var dd=btn.closest('.imq-dd');document.querySelectorAll('.imq-dd.open').forEach(function(d){if(d!==dd)d.classList.remove('open')});dd.classList.toggle('open')})});document.addEventListener('click',function(e){if(!e.target.closest('.imq-dd'))document.querySelectorAll('.imq-dd.open').forEach(function(d){d.classList.remove('open')})});})();(function(){var h=document.documentElement,b=document.body;if(!b)return;function cap(el){var m=parseFloat(getComputedStyle(el).maxWidth);return m>=600&&m<1700?m:0}var m=cap(b);if(m){h.classList.add('imq-wb');h.style.setProperty('--imq-wb0',m+'px')}var p=document.createElement('main');p.className='page';b.appendChild(p);m=cap(p);if(m){h.classList.add('imq-wm');h.style.setProperty('--imq-wm0',m+'px')}b.removeChild(p)})();</script>""",
    "tw": """<style id="imq-nav-style">
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+TC:wght@400;500;700&family=Noto+Serif+TC:wght@600;700&family=Playfair+Display:wght@700&family=IBM+Plex+Mono:wght@400;500;600&display=swap');
/* 2026-12-08 美術改版 D（深藍典藏）：共用色票與字體。變數一律 --imq- 開頭；--imq-bg／--imq-accent 已被 data、search、t、track-record、mental-models 五頁自己用掉，所以底色叫 paper。A 版留下的 --imq-red、--imq-f-logo／head／sans 保留成別名。站頭只用這些變數畫自己，不改各頁內文。 */
:root{--imq-paper:#f5f1e8;--imq-surface:#fffdf8;--imq-ink:#0c1a30;--imq-ink2:#4c5a72;--imq-ink3:#8590a3;--imq-line:#e3dccd;--imq-rule:#0a1d3b;--imq-navy:#0a1d3b;--imq-navy2:#132f5c;--imq-brass:#b8924a;--imq-brass2:#d9bd84;--imq-brass-ink:#9a7430;--imq-up:#1c7a4a;--imq-down:#b83a2e;--imq-red:#b83a2e;--imq-track:#e8e1d2;--imq-grid:#ebe5d8;--imq-zebra:#faf6ec;--imq-sh:0 1px 2px rgba(10,29,59,.05),0 10px 30px rgba(10,29,59,.07);--imq-band:radial-gradient(90% 130% at 85% 0%,#1d4480 0%,#132f5c 34%,#0a1d3b 78%);--imq-s1:#1f4e96;--imq-s2:#a97a25;--imq-s3:#1f8a70;--imq-s4:#b83a2e;--imq-s5:#7a5bb5;--imq-s6:#d4628f;--imq-f-display:'Noto Serif TC',Georgia,serif;--imq-f-brand:'Playfair Display','Noto Serif TC',Georgia,serif;--imq-f-body:'Inter','Noto Sans TC',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;--imq-f-num:'IBM Plex Mono',ui-monospace,SFMono-Regular,Menlo,monospace;--imq-f-logo:var(--imq-f-brand);--imq-f-head:var(--imq-f-display);--imq-f-sans:var(--imq-f-body)}
/* 2026-10-29 持有人不要連結沒點藍、點過變紫：:where 權重為 0，各頁自己寫的連結顏色都會蓋過，只取代瀏覽器預設色（2026-12-08 改 --imq-ink） */
:where(a){color:#0c1a30}
.imq-nav-root{position:sticky;top:0;display:block;background:var(--imq-navy);color:#fff;margin:0;padding:0 20px;border:0;border-bottom:1px solid rgba(217,189,132,.3);border-radius:0;box-shadow:none;backdrop-filter:none;height:auto;min-height:0;font-size:13.5px;line-height:1.3;text-align:left;font-family:var(--imq-f-body);font-style:normal;z-index:1000}
.imq-nav-inner{box-sizing:border-box;max-width:1140px;height:60px;margin:0 auto;padding:0;position:relative;display:flex;flex-direction:row;flex-wrap:nowrap;align-items:stretch;justify-content:space-between;gap:16px}
.imq-logo{display:block;align-self:center;flex-shrink:0;font-family:var(--imq-f-brand) !important;font-size:20px;font-weight:700;font-style:normal;letter-spacing:.005em;line-height:1.2;white-space:nowrap;color:#fff !important;text-decoration:none !important;background:none !important;padding:0 !important;margin:0;border:0}
.imq-logo:hover{color:#fff !important;text-decoration:none !important}
.imq-logo span{color:var(--imq-brass2)}
.imq-menu{position:static;display:flex;justify-content:flex-end;align-items:stretch;flex-wrap:nowrap;gap:0;margin:0 0 0 auto;padding:0;list-style:none;background:none;border:0;box-shadow:none}
.imq-menu > a,.imq-dd-btn{display:inline-flex;align-items:center;gap:4px;height:auto;margin:0;padding:2px 13px 0;border:0;border-radius:0;background:none;box-shadow:inset 0 -2px 0 transparent;color:rgba(255,255,255,.72) !important;font-family:var(--imq-f-body);font-size:13.5px;font-weight:500;font-style:normal;letter-spacing:.03em;line-height:1.3;text-transform:none;text-decoration:none !important;white-space:nowrap;cursor:pointer;transition:color .15s}
.imq-menu > a:hover,.imq-dd-btn:hover,.imq-dd:hover > .imq-dd-btn,.imq-dd.open > .imq-dd-btn{color:#fff !important;background:none}
.imq-menu > a.active,.imq-dd.active > .imq-dd-btn{color:#fff !important;background:none;box-shadow:inset 0 -2px 0 var(--imq-brass2)}
.imq-dd{position:relative;display:flex;align-items:stretch}
.imq-dd-menu{display:none;position:absolute;top:100%;left:0;margin:0;padding:6px 0;min-width:190px;background:var(--imq-navy);border:1px solid rgba(217,189,132,.5);border-radius:6px;box-shadow:0 14px 34px rgba(5,14,30,.32),0 2px 6px rgba(5,14,30,.2);text-align:left;z-index:1001}
.imq-dd:hover .imq-dd-menu,.imq-dd:focus-within .imq-dd-menu,.imq-dd.open .imq-dd-menu{display:block}
.imq-dd-menu a{display:block;margin:0;padding:8px 16px;border:0;border-radius:0;background:none;box-shadow:none;color:rgba(255,255,255,.78) !important;font-family:var(--imq-f-body);font-size:13.5px;font-weight:500;letter-spacing:.02em;line-height:1.4;text-decoration:none !important;white-space:nowrap;transition:color .12s,background .12s}
.imq-dd-menu a:hover{color:#fff !important;background:rgba(217,189,132,.12)}
.imq-dd-menu a.active{color:var(--imq-brass2) !important;font-weight:600;background:rgba(217,189,132,.08)}
.imq-caret{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;font-size:10px;opacity:.55;margin-left:1px}
.imq-subnav{background:var(--imq-navy2);margin:0;padding:0 20px;border:0;border-bottom:1px solid rgba(217,189,132,.22);font-family:var(--imq-f-body)}
.imq-subnav-inner{box-sizing:border-box;max-width:1140px;margin:0 auto;padding:0;display:flex;flex-wrap:wrap;gap:0 4px}
.imq-subnav a{margin:0;padding:9px 10px 8px;border:0;border-radius:0;background:none;box-shadow:inset 0 -2px 0 transparent;color:rgba(255,255,255,.66) !important;font-size:12.5px;font-weight:500;letter-spacing:.03em;line-height:1.4;text-decoration:none !important}
.imq-subnav a:hover{color:#fff !important;background:none}
.imq-subnav a.active{color:#fff !important;font-weight:600;background:none;box-shadow:inset 0 -2px 0 var(--imq-brass2)}
@media(min-width:1280px){.imq-nav-inner,.imq-subnav-inner,html body .wrap,html body .container,html body .masthead-inner,html body .crumb,html body .header-inner,html body .hero-inner,html body .cover-inner,html body header.top .inner,html body header.masthead .inner,html body header.site .inner,html body header.dd-head .hrow,html body header.top .hdr-row,html body .imq-foot .in,html body #tw .container,html body #us .container,html body #global .container,html body .lc-wrap,html body .course-nav-inner,html body .mm-hero,html body .mm-table-wrap,html body .mm-lolla-inner,html body .mm-tray-inner,html body .v19-frame{max-width:max(1240px,min(1700px,calc(100% - 48px)))}html body .shell,html body header.site .hdr-inner{max-width:max(1480px,min(1700px,calc(100% - 48px)))}html.imq-wb body{max-width:max(var(--imq-wb0),min(1700px,calc(100% - 48px)))}html.imq-wm body main,html.imq-wm body main.page{max-width:max(var(--imq-wm0),min(1700px,calc(100% - 48px)))}html body .v19-frame{width:auto}html body.v19-dd main.page{min-width:0}}
@media(max-width:900px){
  .imq-nav-root{padding:0 12px}
  .imq-nav-inner{height:auto;flex-wrap:wrap;gap:0;padding:10px 0 0}
  .imq-logo{width:100%;padding:0 0 2px 2px !important}
  .imq-menu{width:100%;margin:0;justify-content:flex-start;flex-wrap:wrap}
  .imq-menu > a,.imq-dd-btn{font-size:13px;padding:9px 8px 8px;letter-spacing:.02em}
  .imq-dd{position:static}
  .imq-dd-menu{top:100%;left:0;right:0;min-width:0;padding:4px 0}
  .imq-dd:hover .imq-dd-menu,.imq-dd:focus-within .imq-dd-menu,.imq-dd.open .imq-dd-menu{display:grid;grid-template-columns:1fr 1fr}
  .imq-dd-menu a{white-space:normal;padding:9px 14px}
  .imq-subnav{padding:0 12px}
  .imq-subnav a{font-size:12px;padding:8px 8px 7px}
}
</style>
<header class="imq-nav-root">
  <div class="imq-nav-inner">
    <a class="imq-logo" href="/">InvestMQuest<span>.</span> Research</a>
    <nav class="imq-menu">
      <a href="/">首頁</a>
      <a href="/tw/">台股專區</a>
      <div class="imq-dd">
        <button type="button" class="imq-dd-btn">市場<span class="imq-caret">▾</span></button>
        <div class="imq-dd-menu">
          <a href="/market/">市況主控台</a>
          <a href="/intel/">情報監視器</a>
          <a href="/briefing/">每日簡報</a>
          <a href="/homework/">每日功課</a>
          <a href="/rotation/radar.html">資產輪動雷達</a>
          <a href="/markets.html">風險偏好儀表</a>
          <a href="/earnings/">財報分析</a>
        </div>
      </div>
      <div class="imq-dd">
        <button type="button" class="imq-dd-btn">總經與籌碼<span class="imq-caret">▾</span></button>
        <div class="imq-dd-menu">
          <a href="/macro/">總經深度報告</a>
          <a href="/macro/db/">總經資料庫</a>
          <a href="/ai-credit/">AI 信用監測</a>
          <a href="/tw-chips/">台股籌碼</a>
          <a href="/kr-chips/">韓股籌碼</a>
          <a href="/us-chips/">美股籌碼</a>
        </div>
      </div>
      <div class="imq-dd">
        <button type="button" class="imq-dd-btn">研究<span class="imq-caret">▾</span></button>
        <div class="imq-dd-menu">
          <a href="/stock-dash/">個股儀表板</a>
          <a href="/moat/">護城河資料庫</a>
          <a href="/dd-screener/">DD Screener</a>
          <a href="/screeners.html">RS 排行</a>
          <a href="/canslim/">CAN SLIM 選股</a>
          <a href="/leaders/">大跌領導股</a>
          <a href="/lamps/">個股燈號</a>
          <a href="/etf-dash/">ETF 儀表板</a>
          <a href="/active-etf/">主動式 ETF</a>
          <a href="/id/">產業研究</a>
          <a href="/ideas/">投資想法</a>
        </div>
      </div>
      <a href="/cockpit/" class="active">選股</a>
      <div class="imq-dd">
        <button type="button" class="imq-dd-btn">系統<span class="imq-caret">▾</span></button>
        <div class="imq-dd-menu">
          <a href="/long-track/">系統主控台</a>
          <a href="/backtest/">量化回測</a>
          <a href="/tools/">期貨部位計算機</a>
          <a href="/data.html">公開資料</a>
        </div>
      </div>
      <a href="/flow/">投資流程</a>
      <a href="/simulation/">模擬</a>
      <a href="/mental-models/">心智模型</a>
      <a href="/search.html">搜尋</a>
    </nav>
  </div>
</header>
<script>(function(){document.querySelectorAll('.imq-dd-btn').forEach(function(btn){btn.addEventListener('click',function(e){e.preventDefault();var dd=btn.closest('.imq-dd');document.querySelectorAll('.imq-dd.open').forEach(function(d){if(d!==dd)d.classList.remove('open')});dd.classList.toggle('open')})});document.addEventListener('click',function(e){if(!e.target.closest('.imq-dd'))document.querySelectorAll('.imq-dd.open').forEach(function(d){d.classList.remove('open')})});})();(function(){var h=document.documentElement,b=document.body;if(!b)return;function cap(el){var m=parseFloat(getComputedStyle(el).maxWidth);return m>=600&&m<1700?m:0}var m=cap(b);if(m){h.classList.add('imq-wb');h.style.setProperty('--imq-wb0',m+'px')}var p=document.createElement('main');p.className='page';b.appendChild(p);m=cap(p);if(m){h.classList.add('imq-wm');h.style.setProperty('--imq-wm0',m+'px')}b.removeChild(p)})();</script>""",
}
