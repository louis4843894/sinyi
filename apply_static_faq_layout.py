from pathlib import Path

html = '''<!DOCTYPE html>
<html lang="zh-Hant">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>FAQ & How to Apply</title>
    <style>
      :root {
        --green-1: #eaf5ee;
        --green-2: #d9f0e4;
        --green-3: #c4e7d3;
        --green-4: #5cae88;
        --green-5: #2f8567;
        --green-6: #1f5b46;
        --green-7: #0f3d32;
        --gray-1: #f4f4f4;
        --gray-2: #e9e9e9;
        --gray-3: #d8d8d8;
        --gray-4: #7d7d7d;
        --text: #1e1e1e;
        --white: #ffffff;
        --red: #d4614c;
      }

      * { box-sizing: border-box; }
      html, body { margin: 0; padding: 0; }
      body {
        font-family: "Microsoft JhengHei", "PingFang TC", Arial, sans-serif;
        background: #f5f5f5;
        color: var(--text);
      }

      .page {
        max-width: 1280px;
        margin: 0 auto;
        background: #fff;
      }

      .topbar {
        height: 82px;
        background: #f8f8f8;
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 28px;
        border-bottom: 1px solid rgba(0,0,0,0.06);
      }

      .brand-wrap {
        display: flex;
        align-items: center;
        gap: 12px;
      }

      .logo {
        width: 48px;
        height: 48px;
        border-radius: 12px;
        background: linear-gradient(135deg, #1d5c44, #7fd1a7);
        position: relative;
      }
      .logo::before {
        content: "";
        position: absolute;
        inset: 10px 12px 12px 12px;
        border: 3px solid rgba(255,255,255,0.9);
        border-radius: 8px 8px 14px 14px;
      }

      .brand-name {
        font-weight: 900;
        letter-spacing: 0.08em;
        font-size: 18px;
        color: var(--green-7);
      }

      .nav {
        display: flex;
        align-items: center;
        gap: 26px;
        font-size: 14px;
        color: #2d2d2d;
      }
      .nav a {
        text-decoration: none;
        color: inherit;
      }
      .nav a:hover { color: var(--green-5); }

      .small-cta {
        padding: 10px 20px;
        border-radius: 999px;
        border: 1px solid rgba(24,92,68,0.35);
        color: var(--green-6);
        background: #fff;
        font-weight: 700;
        font-size: 14px;
      }

      .hero {
        background: linear-gradient(180deg, #dff1e6 0%, #d3eadf 100%);
        padding: 28px 28px 0 28px;
      }

      .hero-inner {
        background: rgba(255,255,255,0.15);
        border-radius: 0;
        padding: 18px 0 0 0;
      }

      .hero-title {
        font-size: clamp(28px, 3vw, 60px);
        line-height: 1.1;
        margin: 0;
        letter-spacing: -0.04em;
        color: #1d4035;
        font-weight: 900;
      }
      .hero-title .en {
        font-weight: 800;
        font-size: 0.8em;
        letter-spacing: 0.02em;
      }
      .hero-title .cn {
        display: block;
        margin-top: 8px;
        color: var(--green-7);
      }

      .hero-visual {
        position: relative;
        margin-top: 20px;
        height: 300px;
        background: linear-gradient(135deg, #dfeee7 0%, #a8d1b5 100%);
        border-radius: 0;
        overflow: hidden;
      }

      .skyline {
        position: absolute;
        inset: 0;
        background:
          linear-gradient(180deg, rgba(255,255,255,0.2), rgba(255,255,255,0.0)),
          linear-gradient(180deg, rgba(18,66,51,0.12), rgba(18,66,51,0.02));
      }

      .building {
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 200px;
        background:
          linear-gradient(90deg, transparent 0 28%, rgba(255,255,255,0.15) 28% 29%, transparent 29% 31%, rgba(255,255,255,0.1) 31% 32%, transparent 32% 35%, rgba(255,255,255,0.18) 35% 36%, transparent 36% 43%, rgba(255,255,255,0.12) 43% 44%, transparent 44% 47%, rgba(255,255,255,0.12) 47% 48%, transparent 48% 55%, rgba(255,255,255,0.12) 55% 56%, transparent 56% 64%, rgba(255,255,255,0.14) 64% 65%, transparent 65% 75%, rgba(255,255,255,0.1) 75% 76%, transparent 76% 100%);
      }
      .building::before {
        content: "";
        position: absolute;
        inset: 0;
        background: linear-gradient(180deg, rgba(0,0,0,0.0), rgba(35,75,66,0.25));
      }

      .floating-badge {
        position: absolute;
        right: 18px;
        top: 18px;
        width: 85px;
        height: 85px;
        border-radius: 50%;
        background: rgba(255,255,255,0.6);
        border: 2px solid rgba(55,122,93,0.25);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 12px;
        color: var(--green-7);
        font-weight: 700;
        text-align: center;
        line-height: 1.4;
      }

      .tab-row {
        display: flex;
        justify-content: center;
        gap: 14px;
        padding: 18px 0 24px;
      }

      .tab {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        min-width: 180px;
        height: 42px;
        border-radius: 999px;
        border: 1px solid rgba(24,92,68,0.35);
        background: rgba(255,255,255,0.55);
        font-size: 14px;
        font-weight: 700;
        color: var(--green-6);
      }
      .tab.active {
        background: var(--green-4);
        color: white;
        border-color: var(--green-4);
      }

      .faq-wrap {
        background: rgba(255,255,255,0.4);
        padding: 10px 28px 40px;
      }

      .faq-box {
        background: rgba(255,255,255,0.7);
        border-radius: 0 0 12px 12px;
        border: 1px solid rgba(78, 134, 111, 0.2);
        overflow: hidden;
      }

      .faq-item {
        border-bottom: 1px solid rgba(74, 124, 101, 0.2);
        background: rgba(255,255,255,0.25);
      }
      .faq-item:last-child { border-bottom: none; }

      details {
        width: 100%;
        margin: 0;
      }
      summary {
        list-style: none;
        cursor: pointer;
        user-select: none;
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 20px 24px;
        font-weight: 700;
        color: var(--text);
        position: relative;
      }
      summary::-webkit-details-marker { display: none; }
      summary .left {
        display: flex;
        align-items: center;
        gap: 16px;
        min-width: 0;
      }
      .q-label {
        color: var(--green-5);
        font-weight: 900;
        min-width: 22px;
      }
      .plus {
        width: 18px;
        height: 18px;
        position: relative;
        flex-shrink: 0;
      }
      .plus::before, .plus::after {
        content: "";
        position: absolute;
        background: var(--green-5);
        border-radius: 2px;
      }
      .plus::before {
        width: 18px;
        height: 2px;
        left: 0;
        top: 8px;
      }
      .plus::after {
        width: 2px;
        height: 18px;
        left: 8px;
        top: 0;
      }
      details[open] .plus::after { opacity: 0; }
      details[open] summary {
        color: var(--green-7);
      }

      .answer {
        padding: 0 24px 20px 60px;
        color: #4b4b4b;
        line-height: 1.8;
        font-size: 15px;
      }

      .step-wrap {
        padding: 38px 28px 20px;
        background: #f8f8f8;
      }

      .process {
        position: relative;
        max-width: 1100px;
        margin: 0 auto;
        padding: 20px 0 0;
      }
      .process-line {
        position: absolute;
        left: 130px; right: 130px; top: 88px;
        height: 2px;
        background: rgba(43, 151, 104, 0.38);
      }
      .process-grid {
        display: grid;
        grid-template-columns: repeat(5, minmax(150px, 1fr));
        gap: 18px 20px;
        align-items: start;
      }
      .step {
        background: rgba(255,255,255,0.75);
        border: 1px solid rgba(52,116,92,0.2);
        border-radius: 18px;
        height: 108px;
        padding: 12px 10px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
        position: relative;
        z-index: 1;
      }
      .step strong {
        display: inline-block;
        font-size: 12px;
        color: var(--green-6);
        border: 1px solid var(--green-4);
        border-radius: 999px;
        background: #eaf7f0;
        padding: 3px 8px;
        margin-bottom: 8px;
      }
      .step span {
        font-size: 14px;
        font-weight: 700;
        color: #1d3d2f;
      }
      .step.big {
        background: linear-gradient(180deg, #ebf8f0, #dff1e8);
      }
      .step.special {
        background: linear-gradient(180deg, #f9f7d8, #f0ebbd);
      }
      .step.clear {
        opacity: 0.85;
      }

      .cta-section {
        text-align: center;
        padding: 26px 20px 18px;
        background: #f8f8f8;
      }
      .cta-title {
        font-size: clamp(30px, 4vw, 60px);
        line-height: 1.1;
        margin: 0;
        color: var(--green-5);
        font-weight: 900;
        letter-spacing: -0.04em;
      }
      .cta-sub {
        margin-top: 12px;
        font-size: clamp(20px, 2vw, 28px);
        font-weight: 700;
        color: #204f40;
      }
      .cta-buttons {
        margin-top: 26px;
        display: flex;
        justify-content: center;
        gap: 18px;
        flex-wrap: wrap;
      }
      .cta-button {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        min-width: 220px;
        height: 62px;
        border-radius: 12px;
        background: linear-gradient(180deg, #ff8d73, #d85648);
        color: #fff;
        font-size: 24px;
        font-weight: 900;
        box-shadow: 0 8px 16px rgba(206, 84, 61, 0.2);
        text-decoration: none;
      }
      .cta-button.alt {
        background: linear-gradient(180deg, #54b77d, #128f59);
      }

      .footer {
        background: #f4f4f4;
        color: #2f2f2f;
        padding: 26px 28px 18px;
        border-top: 1px solid rgba(0,0,0,0.08);
      }
      .footer-grid {
        display: grid;
        grid-template-columns: 1.2fr 1fr 1.2fr 1.6fr;
        gap: 22px;
        align-items: start;
      }
      .footer-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 12px;
      }
      .spec {
        font-size: 14px;
        line-height: 1.8;
        color: #4f4f4f;
      }
      .socials {
        display: flex;
        gap: 10px;
        margin-top: 16px;
      }
      .social {
        width: 30px;
        height: 30px;
        border-radius: 50%;
        background: #dfeee6;
        color: var(--green-6);
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 900;
      }
      .footer-col h4 {
        margin: 0 0 10px;
        font-size: 15px;
        color: var(--green-7);
      }
      .footer-col ul {
        list-style: none;
        margin: 0;
        padding: 0;
        font-size: 13px;
        line-height: 1.9;
        color: #4d4d4d;
      }
      .footer-badge {
        margin-top: 18px;
        padding-top: 12px;
        border-top: 1px solid rgba(0,0,0,0.08);
        font-size: 12px;
        color: #6a6a6a;
        text-align: center;
      }

      @media (max-width: 900px) {
        .nav { display: none; }
        .topbar { padding: 0 18px; }
        .hero, .faq-wrap, .step-wrap, .footer { padding-left: 18px; padding-right: 18px; }
        .process-grid { grid-template-columns: repeat(2, minmax(140px, 1fr)); }
        .process-line { display: none; }
        .footer-grid { grid-template-columns: 1fr 1fr; }
      }
      @media (max-width: 560px) {
        .footer-grid, .process-grid { grid-template-columns: 1fr; }
        .cta-button { width: 100%; }
        .hero-visual { height: 220px; }
      }
    </style>
  </head>
  <body>
    <div class="page">
      <header class="topbar">
        <div class="brand-wrap">
          <div class="logo"></div>
          <div class="brand-name">信義房屋</div>
        </div>

        <nav class="nav" aria-label="主選單">
          <a href="#">信義企業集團</a>
          <a href="#">信義房屋</a>
          <a href="#">關於我們</a>
          <a href="#">不動產經紀人招募</a>
          <a href="#">徵才資訊</a>
        </nav>

        <button class="small-cta">加入我們！</button>
      </header>

      <section class="hero">
        <div class="hero-inner">
          <h1 class="hero-title">
            <span class="en">FAQ &amp; How to Apply</span>
            <span class="cn">不動產經紀人應徵問題與流程</span>
          </h1>

          <div class="hero-visual" aria-label="建築圖片區">
            <div class="skyline"></div>
            <div class="building"></div>
            <div class="floating-badge">想了解<br>職涯挑戰</div>
          </div>

          <div class="tab-row">
            <div class="tab active">不動產經紀人常見問題</div>
            <div class="tab">其他疑問</div>
          </div>
        </div>
      </section>

      <section class="faq-wrap">
        <div class="faq-box">
          <div class="faq-item">
            <details open>
              <summary>
                <div class="left">
                  <span class="q-label">Q1</span>
                  <span>新人前 6 個月真的有 5 萬元？7 萬元又是什麼？</span>
                </div>
                <span class="plus" aria-hidden="true"></span>
              </summary>
              <div class="answer">一般新人前 6 個月有保障月領 5 萬元；通過甄選的「信義雙 7 明日之星」計畫，則可挑戰首年月領 7 萬元。計劃內的菁英業務每 3 個月考核；潛力業務於第六個月達標，也可轉為菁英業務。成為菁英業務，第 7 個月起保障月領七萬或你當月有成交底薪 + 個團獎月領超過七萬，採擇優發放喔。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <div class="left">
                  <span class="q-label">Q2</span>
                  <span>如果這個月沒有成交，會不會就沒有收入？</span>
                </div>
                <span class="plus" aria-hidden="true"></span>
              </summary>
              <div class="answer">不會。前 6 個月仍有 5 萬元保障薪資；第 7 個月起依年資與績效考核，為符合勞動法令的基本薪資底薪，不會因此沒有收入喔。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <div class="left">
                  <span class="q-label">Q3</span>
                  <span>如果連續幾個月沒成交，會被直接淘汰嗎？</span>
                </div>
                <span class="plus" aria-hidden="true"></span>
              </summary>
              <div class="answer">不會只用「幾個月沒成交」決定去留。試用考核會綜合訓練進度、工作執行與績效進行階段檢核，師父、店長也會協助找出卡點、補強能力；最終是否轉正，仍依整體表現與公司辦法評估。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <div class="left">
                  <span class="q-label">Q4</span>
                  <span>新人通常多久會有第一筆成交？</span>
                </div>
                <span class="plus" aria-hidden="true"></span>
              </summary>
              <div class="answer">沒有固定答案，會受到商圈、房市、客戶決策期及個人累積影響。公司提供 180 天系統訓練、一對一師徒制及店長陪跑，協助新人從開發、配案、帶看到交易流程逐步上手。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <div class="left">
                  <span class="q-label">Q5</span>
                  <span>除了成交，新人還會看哪些表現？</span>
                </div>
                <span class="plus" aria-hidden="true"></span>
              </summary>
              <div class="answer">不只看成交，也會追蹤課程與證照進度、商圈／物件熟悉度、客戶追蹤、開發執行、服務流程及團隊協作，讓新人知道每個階段該累積哪些能力。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <div class="left">
                  <span class="q-label">Q6</span>
                  <span>新人真的會有師父帶嗎？</span>
                </div>
                <span class="plus" aria-hidden="true"></span>
              </summary>
              <div class="answer">新人前 6 個月由資深師父一對一帶領，店長也會共同追蹤，從商圈熟悉、客戶開發、配案、帶看到交易流程逐步實作。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <div class="left">
                  <span class="q-label">Q7</span>
                  <span>房仲是不是每天都在打陌生電話？</span>
                </div>
                <span class="plus" aria-hidden="true"></span>
              </summary>
              <div class="answer">不會只有陌生電話開發。日常還包含電話／訊息聯繫、社區走訪與服務、提供市場資訊、物件曝光、追蹤潛在需求等，也會運用公司系統與 AI 智能配案協助媒合。電話開發是工作的一部分，但不是全部。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <div class="left">
                  <span class="q-label">Q8</span>
                  <span>沒有房仲經驗或證照，也可以應徵嗎？</span>
                </div>
                <span class="plus" aria-hidden="true"></span>
              </summary>
              <div class="answer">可以。面試時不必先有不動產經紀人證照；錄取後，公司會安排 4 天 30 小時的營業員課程，報到前通過考試即可。營業員考照費補助 1/3；入職前已有經紀人及格證明者，任職滿半年後另有 3 萬 6 千元獎勵。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <div class="left">
                  <span class="q-label">Q9</span>
                  <span>沒有人脈也做得起來嗎？一定要先找親友買房嗎？</span>
                </div>
                <span class="plus" aria-hidden="true"></span>
              </summary>
              <div class="answer">不一定要靠親友成交，也不是所有物件與客戶都要自己從零開始找。信義採全台直營，銷售物件及客戶／物件資訊共享，再搭配 AI 配案、行銷、代書、法務、客服及 SinyiCare 十大守護等團隊資源，協助新人累積客戶與成交機會。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <div class="left">
                  <span class="q-label">Q10</span>
                  <span>現在房市交易量比較低，新人會不會很難做？</span>
                </div>
                <span class="plus" aria-hidden="true"></span>
              </summary>
              <div class="answer">景氣確實會影響成交速度，但新人不需要完全自己承擔。前 6 個月有月領保障 5 萬元，第 7 個月起仍有底薪，並可運用全直營資料、AI 配案、房市／法規課程，以及行銷、代書、法務、客服等團隊資源，在市場較慢時持續累積客戶與專業，讓自己會有幫助客戶完成家業夢想的契機。</div>
            </details>
          </div>
        </div>
      </section>

      <section class="step-wrap">
        <div class="process">
          <div class="process-line"></div>
          <div class="process-grid">
            <div class="step big"><strong>STEP 1</strong><span>點擊快速徵信</span></div>
            <div class="step"><strong>STEP 2</strong><span>人資審查入職</span></div>
            <div class="step clear"><strong>STEP 3</strong><span>面試確認</span></div>
            <div class="step"><strong>STEP 4</strong><span>繳交報名資料</span></div>
            <div class="step big"><strong>STEP 5</strong><span>報到受訓</span></div>
            <div class="step"><strong>STEP 6</strong><span>錄取成功</span></div>
            <div class="step special"><strong>STEP 7</strong><span>進入工作</span></div>
            <div class="step clear"><strong>STEP 8</strong><span>培訓陪跑</span></div>
            <div class="step"><strong>STEP 9</strong><span>安排職務</span></div>
            <div class="step big"><strong>STEP 10</strong><span>正式上線</span></div>
          </div>
        </div>
      </section>

      <section class="cta-section">
        <h2 class="cta-title">挺你！相信自己相信未來！</h2>
        <div class="cta-sub">造屬不動產，職涯開新局</div>
        <div class="cta-buttons">
          <a href="#" class="cta-button">認識集團福利</a>
          <a href="#" class="cta-button alt">查看集團職缺</a>
        </div>
      </section>

      <footer class="footer">
        <div class="footer-grid">
          <div>
            <div class="footer-brand">
              <div class="logo" style="width: 36px;height:36px;border-radius:10px;"></div>
              <div class="brand-name" style="font-size: 16px;">信義房屋</div>
            </div>
            <div class="spec">我們是值得信賴的專業房仲品牌，提供安心、透明、創新與成長的職涯機會。</div>
            <div class="socials">
              <div class="social">f</div>
              <div class="social">◎</div>
              <div class="social">◎</div>
              <div class="social">◎</div>
            </div>
          </div>

          <div class="footer-col">
            <h4>關於信義</h4>
            <ul>
              <li>信義房屋</li>
              <li>信義企管</li>
              <li>不動產營業團隊</li>
              <li>加入我們</li>
            </ul>
          </div>

          <div class="footer-col">
            <h4>常見問題</h4>
            <ul>
              <li>薪資制度</li>
              <li>新人成長</li>
              <li>職涯發展</li>
              <li>應徵流程</li>
            </ul>
          </div>

          <div class="footer-col">
            <h4>聯絡資訊</h4>
            <ul>
              <li>官方 LINE：@sinyi</li>
              <li>客服電話：0800-093-688</li>
              <li>信義企業集團</li>
              <li>地址：台北市信義區</li>
            </ul>
          </div>
        </div>

        <div class="footer-badge">© 2026 信義房屋 All Rights Reserved.</div>
      </footer>
    </div>
  </body>
</html>
'''

path = Path(r'c:\Users\cvu31\OneDrive\文件\信義QA&官方帳號\不動產經紀人（房仲）應徵問題與流程 - 信義企業集團人才招募網.html')
path.write_text(html, encoding='utf-8')
print('Static FAQ page layout written.')
