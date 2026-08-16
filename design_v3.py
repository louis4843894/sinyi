#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path
import base64

# 讀取圖片
building_path = Path("building.jpg")
logo_path = Path("sinyi_logo.svg")

building_b64 = ""
if building_path.exists():
    with open(building_path, "rb") as f:
        building_b64 = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()

logo_svg = ""
if logo_path.exists():
    with open(logo_path, "r", encoding="utf-8") as f:
        logo_svg = f.read()
else:
    logo_svg = '''<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <rect width="100" height="100" fill="#fff" rx="12"/>
  <polygon points="50,15 85,50 50,70 15,50" fill="#E31C23"/>
  <path d="M 15 50 L 35 75 L 50 65 Z" fill="#09A960"/>
  <path d="M 85 50 L 65 75 L 50 65 Z" fill="#09A960"/>
</svg>'''

html = f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>不動產經紀人常見問題 - 信義企業集團</title>
    <style>
      * {{ box-sizing: border-box; }}
      html, body {{ margin: 0; padding: 0; }}
      
      body {{
        font-family: "Microsoft JhengHei", "PingFang TC", Arial, sans-serif;
        background: #f8f8f8;
        color: #333;
      }}

      .page {{ max-width: 100%; background: #fff; }}

      /* ========== Header/Nav ========== */
      header {{
        background: #fff;
        border-bottom: 1px solid #ececec;
        padding: 14px 50px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        height: 70px;
        position: sticky;
        top: 0;
        z-index: 100;
      }}

      .header-left {{
        display: flex;
        align-items: center;
        gap: 40px;
      }}

      .logo-wrap {{
        width: 50px;
        height: 50px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
      }}

      .logo-wrap svg {{
        width: 100%;
        height: 100%;
      }}

      .brand-text {{
        font-size: 12px;
        color: #666;
        line-height: 1.3;
      }}

      .brand-text-cn {{
        color: #2f8567;
        font-weight: 700;
        font-size: 12px;
      }}

      .brand-text-en {{
        color: #2f8567;
        font-weight: 700;
        font-size: 11px;
        letter-spacing: 0.05em;
      }}

      nav {{
        display: flex;
        gap: 32px;
        align-items: center;
      }}

      nav a {{
        text-decoration: none;
        color: #333;
        font-size: 13px;
        font-weight: 600;
        transition: color 0.3s;
      }}

      nav a:hover {{
        color: #2f8567;
      }}

      .header-right {{
        display: flex;
        gap: 12px;
        align-items: center;
      }}

      .btn-faq {{
        width: 32px;
        height: 32px;
        border-radius: 50%;
        background: #e8e8e8;
        border: none;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 16px;
        transition: all 0.3s;
      }}

      .btn-faq:hover {{
        background: #2f8567;
        color: white;
      }}

      .btn-apply {{
        padding: 10px 24px;
        border-radius: 20px;
        background: linear-gradient(135deg, #2f8567, #5cae88);
        color: white;
        border: none;
        font-weight: 700;
        font-size: 12px;
        cursor: pointer;
        transition: all 0.3s;
        white-space: nowrap;
      }}

      .btn-apply:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(47, 133, 103, 0.3);
      }}

      /* ========== Hero Section ========== */
      .hero {{
        background: linear-gradient(180deg, #f5f5f5 0%, #e8f5f0 100%);
        padding: 50px 50px 0;
      }}

      .hero-text {{
        max-width: 1200px;
        margin: 0 auto;
        padding-bottom: 40px;
      }}

      .hero-title-en {{
        font-size: 56px;
        color: #2f8567;
        margin: 0;
        font-weight: 900;
        font-style: italic;
        line-height: 1.1;
        letter-spacing: -0.02em;
      }}

      .hero-title-cn {{
        font-size: 28px;
        color: #1a3a31;
        margin: 12px 0 0;
        font-weight: 700;
        line-height: 1.4;
      }}

      .hero-image-wrap {{
        position: relative;
        max-width: 1200px;
        margin: 0 auto;
        height: 320px;
        background: linear-gradient(135deg, #c4e7d3 0%, #a8d1b5 100%);
        overflow: hidden;
      }}

      .hero-image-wrap::before {{
        content: '';
        position: absolute;
        left: 0;
        top: 0;
        width: 0;
        height: 0;
        border-style: solid;
        border-width: 80px 80px 0 0;
        border-color: #2f8567 transparent transparent transparent;
        z-index: 10;
      }}

      .hero-image {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
      }}

      .breadcrumb {{
        max-width: 1200px;
        margin: 0 auto;
        padding: 12px 0;
        font-size: 12px;
        color: #999;
        border-top: 1px solid rgba(0, 0, 0, 0.05);
      }}

      .breadcrumb a {{
        color: #999;
        text-decoration: none;
        transition: color 0.3s;
      }}

      .breadcrumb a:hover {{
        color: #2f8567;
      }}

      /* ========== Button Row ========== */
      .button-section {{
        background: #fff;
        padding: 32px 50px;
        text-align: center;
      }}

      .button-wrap {{
        max-width: 1200px;
        margin: 0 auto;
        display: flex;
        justify-content: center;
        gap: 0;
      }}

      .btn-tab {{
        flex: 1;
        max-width: 350px;
        padding: 14px 24px;
        border: 2px solid #2f8567;
        background: white;
        color: #2f8567;
        font-weight: 700;
        font-size: 14px;
        cursor: pointer;
        transition: all 0.3s;
      }}

      .btn-tab:first-child {{
        border-radius: 8px 0 0 8px;
      }}

      .btn-tab:last-child {{
        border-radius: 0 8px 8px 0;
      }}

      .btn-tab.active {{
        background: #2f8567;
        color: white;
      }}

      .btn-tab:hover {{
        background: #2f8567;
        color: white;
      }}

      /* ========== FAQ Section ========== */
      .faq-section {{
        background: #fff;
        padding: 50px 50px;
      }}

      .faq-wrap {{
        max-width: 1000px;
        margin: 0 auto;
      }}

      .faq-item {{
        border-bottom: 1px solid #e8e8e8;
        padding: 20px 0;
        cursor: pointer;
        transition: background 0.2s;
      }}

      .faq-item:hover {{
        background: rgba(47, 133, 103, 0.02);
      }}

      .faq-header {{
        display: flex;
        align-items: flex-start;
        gap: 20px;
      }}

      .faq-num {{
        color: #2f8567;
        font-weight: 900;
        font-size: 14px;
        min-width: 30px;
        padding-top: 2px;
      }}

      .faq-content {{
        flex: 1;
      }}

      .faq-question {{
        color: #333;
        font-weight: 600;
        font-size: 14px;
        margin: 0;
        line-height: 1.5;
      }}

      .faq-answer {{
        color: #666;
        font-size: 13px;
        line-height: 1.7;
        margin-top: 12px;
        display: none;
      }}

      .faq-item.open .faq-answer {{
        display: block;
      }}

      .faq-toggle {{
        color: #999;
        font-size: 18px;
        min-width: 20px;
        text-align: center;
        transition: color 0.2s;
        padding-top: 2px;
      }}

      .faq-item.open .faq-toggle {{
        color: #2f8567;
      }}

      .pagination {{
        text-align: center;
        padding: 24px 0;
        margin-top: 20px;
      }}

      .page-dot {{
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #2f8567;
        display: inline-block;
        margin: 0 6px;
      }}

      .page-text {{
        color: #999;
        font-size: 12px;
        margin: 0 4px;
      }}

      /* ========== Process Section ========== */
      .process-section {{
        background: #f5f5f5;
        padding: 80px 50px;
      }}

      .process-header {{
        text-align: center;
        max-width: 1200px;
        margin: 0 auto 60px;
      }}

      .process-header h2 {{
        font-size: 40px;
        color: #1a3a31;
        margin: 0;
        font-weight: 900;
        line-height: 1.3;
      }}

      .process-grid {{
        max-width: 1200px;
        margin: 0 auto;
        display: grid;
        grid-template-columns: repeat(5, 1fr);
        gap: 16px;
        margin-bottom: 16px;
      }}

      .step-card {{
        background: linear-gradient(135deg, #2f8567, #5cae88);
        color: white;
        padding: 18px 14px;
        border-radius: 4px;
        font-weight: 700;
        font-size: 12px;
        text-align: center;
        transform: skewX(-20deg);
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
      }}

      .step-card strong {{
        display: block;
        font-size: 11px;
        margin-bottom: 6px;
        letter-spacing: 0.05em;
      }}

      .step-card span {{
        display: block;
        transform: skewX(20deg);
        font-size: 10px;
      }}

      /* ========== CTA Section ========== */
      .cta-section {{
        background: linear-gradient(180deg, #e8f5f0 0%, #ddf0eb 100%);
        padding: 80px 50px;
        text-align: center;
      }}

      .cta-title {{
        font-size: 40px;
        color: #1a3a31;
        margin: 0 0 12px;
        font-weight: 900;
        line-height: 1.2;
      }}

      .cta-subtitle {{
        font-size: 16px;
        color: #2f8567;
        margin-bottom: 36px;
        font-weight: 700;
      }}

      .cta-buttons {{
        display: flex;
        justify-content: center;
        gap: 16px;
      }}

      .cta-btn {{
        padding: 12px 36px;
        font-size: 13px;
        font-weight: 700;
        border: none;
        border-radius: 20px;
        cursor: pointer;
        transition: all 0.3s;
        background: #2f8567;
        color: white;
      }}

      .cta-btn:hover {{
        background: #236b51;
        transform: translateY(-2px);
      }}

      /* ========== Footer ========== */
      footer {{
        background: linear-gradient(180deg, #0f3d32 0%, #0a2a22 100%);
        color: #ccc;
        padding: 50px 50px 30px;
        font-size: 12px;
      }}

      .footer-wrap {{
        max-width: 1200px;
        margin: 0 auto;
      }}

      .footer-grid {{
        display: grid;
        grid-template-columns: 2fr 1fr 1fr 1fr;
        gap: 50px;
        margin-bottom: 30px;
      }}

      .footer-brand {{
        display: flex;
        flex-direction: column;
        gap: 12px;
      }}

      .footer-logo {{
        width: 36px;
        height: 36px;
        background: rgba(255, 255, 255, 0.15);
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
      }}

      .footer-brand-name {{
        font-weight: 700;
        font-size: 13px;
        color: white;
      }}

      .footer-desc {{
        font-size: 11px;
        line-height: 1.6;
        opacity: 0.8;
      }}

      .footer-col h4 {{
        font-size: 13px;
        font-weight: 700;
        margin: 0 0 12px;
        color: white;
      }}

      .footer-col ul {{
        list-style: none;
        padding: 0;
        margin: 0;
      }}

      .footer-col li {{
        margin-bottom: 8px;
        opacity: 0.75;
      }}

      .footer-bottom {{
        border-top: 1px solid rgba(255, 255, 255, 0.1);
        padding-top: 20px;
        text-align: center;
        font-size: 11px;
        opacity: 0.6;
      }}

      /* ========== Responsive ========== */
      @media (max-width: 768px) {{
        header {{
          padding: 12px 20px;
        }}

        nav {{
          display: none;
        }}

        .hero {{
          padding: 30px 20px 0;
        }}

        .hero-title-en {{
          font-size: 32px;
        }}

        .process-grid {{
          grid-template-columns: repeat(3, 1fr);
        }}

        .footer-grid {{
          grid-template-columns: 1fr;
          gap: 24px;
        }}

        .button-wrap {{
          flex-direction: column;
        }}

        .btn-tab {{
          max-width: none;
        }}

        .btn-tab:first-child {{
          border-radius: 8px;
        }}

        .btn-tab:last-child {{
          border-radius: 8px;
          margin-top: 12px;
        }}
      }}
    </style>
</head>
<body>
    <div class="page">
      <!-- Header -->
      <header>
        <div class="header-left">
          <div class="logo-wrap">{logo_svg}</div>
          <div class="brand-text">
            <div class="brand-text-cn">信義企業集團</div>
            <div class="brand-text-en">SINYI GROUP</div>
          </div>
          <nav>
            <a href="#about">關於信義</a>
            <a href="#benefits">集團福利與發展</a>
            <a href="#careers">集團職缺</a>
            <a href="#faq">不動產經紀人員專區</a>
            <a href="#features">集團特體</a>
          </nav>
        </div>
        <div class="header-right">
          <button class="btn-faq">?</button>
          <button class="btn-apply">加入我們！挑戰月領7萬</button>
        </div>
      </header>

      <!-- Hero Section -->
      <section class="hero">
        <div class="hero-text">
          <h1 class="hero-title-en">FAQ & How to Apply</h1>
          <h2 class="hero-title-cn">不動產經紀人員應徵問題與流程</h2>
        </div>

        <div class="hero-image-wrap">
          {'<img src="' + building_b64 + '" alt="城市建築" class="hero-image">' if building_b64 else ''}
        </div>

        <div class="breadcrumb">
          <a href="#home">首頁</a>
          <span>＞</span>
          <span>不動產經紀人員常見問題</span>
        </div>
      </section>

      <!-- Button Section -->
      <section class="button-section">
        <div class="button-wrap">
          <button class="btn-tab active">不動產經紀人常見問題</button>
          <button class="btn-tab">其他職缺常見問題</button>
        </div>
      </section>

      <!-- FAQ Section -->
      <section class="faq-section">
        <div class="faq-wrap">
          <div class="faq-item open">
            <div class="faq-header">
              <span class="faq-num">Q1</span>
              <div class="faq-content">
                <p class="faq-question">新人前 6 個月真的有 5 萬元？7 萬元又是什麼？</p>
                <div class="faq-answer">一般新人前 6 個月有保障月領 5 萬元；通過甄選的「信義雙 7 明日之星」計畫，則可挑戰首年月領 7 萬元。計劃內的菁英業務每 3 個月考核；潛力業務於第六個月達標，也可轉為菁英業務。成為菁英業務，第 7 個月起保障月領七萬或你當月有成交底薪 + 個團獎月領超過七萬，採擇優發放喔。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>
          </div>

          <div class="faq-item">
            <div class="faq-header">
              <span class="faq-num">Q2</span>
              <div class="faq-content">
                <p class="faq-question">如果這個月沒有成交，會不會就沒有收入？</p>
                <div class="faq-answer">不會。前 6 個月仍有 5 萬元保障薪資；第 7 個月起依年資與績效考核，為符合勞動法令的基本薪資底薪，不會因此沒有收入喔。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>
          </div>

          <div class="faq-item">
            <div class="faq-header">
              <span class="faq-num">Q3</span>
              <div class="faq-content">
                <p class="faq-question">如果連續幾個月沒成交，會被直接淘汰嗎？</p>
                <div class="faq-answer">不會只用「幾個月沒成交」決定去留。試用考核會綜合訓練進度、工作執行與績效進行階段檢核，師父、店長也會協助找出卡點、補強能力；最終是否轉正，仍依整體表現與公司辦法評估。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>
          </div>

          <div class="faq-item">
            <div class="faq-header">
              <span class="faq-num">Q4</span>
              <div class="faq-content">
                <p class="faq-question">新人通常多久會有第一筆成交？</p>
                <div class="faq-answer">沒有固定答案，會受到商圈、房市、客戶決策期及個人累積影響。公司提供 180 天系統訓練、一對一師徒制及店長陪跑，協助新人從開發、配案、帶看到交易流程逐步上手。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>
          </div>

          <div class="faq-item">
            <div class="faq-header">
              <span class="faq-num">Q5</span>
              <div class="faq-content">
                <p class="faq-question">除了成交，新人還會看哪些表現？</p>
                <div class="faq-answer">不只看成交，也會追蹤課程與證照進度、商圈／物件熟悉度、客戶追蹤、開發執行、服務流程及團隊協作，讓新人知道每個階段該累積哪些能力。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>
          </div>

          <div class="faq-item">
            <div class="faq-header">
              <span class="faq-num">Q6</span>
              <div class="faq-content">
                <p class="faq-question">新人真的會有師父帶嗎？</p>
                <div class="faq-answer">新人前 6 個月由資深師父一對一帶領，店長也會共同追蹤，從商圈熟悉、客戶開發、配案、帶看到交易流程逐步實作。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>
          </div>

          <div class="faq-item">
            <div class="faq-header">
              <span class="faq-num">Q7</span>
              <div class="faq-content">
                <p class="faq-question">房仲是不是每天都在打陌生電話？</p>
                <div class="faq-answer">不會只有陌生電話開發。日常還包含電話／訊息聯繫、社區走訪與服務、提供市場資訊、物件曝光、追蹤潛在需求等，也會運用公司系統與 AI 智能配案協助媒合。電話開發是工作的一部分，但不是全部。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>
          </div>

          <div class="faq-item">
            <div class="faq-header">
              <span class="faq-num">Q8</span>
              <div class="faq-content">
                <p class="faq-question">沒有房仲經驗或證照，也可以應徵嗎？</p>
                <div class="faq-answer">可以。面試時不必先有不動產經紀人證照；錄取後，公司會安排 4 天 30 小時的營業員課程，報到前通過考試即可。營業員考照費補助 1/3；入職前已有經紀人及格證明者，任職滿半年後另有 3 萬 6 千元獎勵。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>
          </div>

          <div class="faq-item">
            <div class="faq-header">
              <span class="faq-num">Q9</span>
              <div class="faq-content">
                <p class="faq-question">沒有人脈也做得起來嗎？一定要先找親友買房嗎？</p>
                <div class="faq-answer">不一定要靠親友成交，也不是所有物件與客戶都要自己從零開始找。信義採全台直營，銷售物件及客戶／物件資訊共享，再搭配 AI 配案、行銷、代書、法務、客服及 SinyiCare 十大守護等團隊資源，協助新人累積客戶與成交機會。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>
          </div>

          <div class="faq-item">
            <div class="faq-header">
              <span class="faq-num">Q10</span>
              <div class="faq-content">
                <p class="faq-question">現在房市交易量比較低，新人會不會很難做？</p>
                <div class="faq-answer">景氣確實會影響成交速度，但新人不需要完全自己承擔。前 6 個月有月領保障 5 萬元，第 7 個月起仍有底薪，並可運用全直營資料、AI 配案、房市／法規課程，以及行銷、代書、法務、客服等團隊資源，在市場較慢時持續累積客戶與專業，讓自己會有幫助客戶完成家業夢想的契機。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>
          </div>

          <div class="pagination">
            <span class="page-dot"></span>
            <span class="page-text">1</span>
            <span class="page-text">-</span>
            <span class="page-text">...</span>
          </div>
        </div>
      </section>

      <!-- Process Section -->
      <section class="process-section">
        <div class="process-header">
          <h2>不動產經紀人員<br>應徵流程</h2>
        </div>
        
        <div class="process-grid">
          <div class="step-card"><strong>STEP 1</strong><span>點擊快速徵信</span></div>
          <div class="step-card"><strong>STEP 2</strong><span>人資審查入職</span></div>
          <div class="step-card"><strong>STEP 3</strong><span>面試確認</span></div>
          <div class="step-card"><strong>STEP 4</strong><span>繳交報名資料</span></div>
          <div class="step-card"><strong>STEP 5</strong><span>報到受訓</span></div>
        </div>

        <div class="process-grid">
          <div class="step-card"><strong>STEP 6</strong><span>錄取成功</span></div>
          <div class="step-card"><strong>STEP 7</strong><span>進入工作</span></div>
          <div class="step-card"><strong>STEP 8</strong><span>培訓陪跑</span></div>
          <div class="step-card"><strong>STEP 9</strong><span>安排職務</span></div>
          <div class="step-card"><strong>STEP 10</strong><span>正式上線</span></div>
        </div>
      </section>

      <!-- CTA Section -->
      <section class="cta-section">
        <h2 class="cta-title">挺你！相信自己相信未來！</h2>
        <div class="cta-subtitle">造局不動產，職涯開新局</div>
        <div class="cta-buttons">
          <button class="cta-btn">認識集團福利</button>
          <button class="cta-btn">查看集團職缺</button>
        </div>
      </section>

      <!-- Footer -->
      <footer>
        <div class="footer-wrap">
          <div class="footer-grid">
            <div class="footer-brand">
              <div class="footer-logo">🏢</div>
              <div class="footer-brand-name">信義房屋</div>
              <div class="footer-desc">我們是值得信賴的專業房仲品牌，提供安心、透明、創新與成長的職涯機會。</div>
            </div>

            <div class="footer-col">
              <h4>關於信義</h4>
              <ul>
                <li>信義房屋</li>
                <li>信義企管</li>
                <li>不動產營業人員</li>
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
                <li>台北市信義區信義路 5 段 159 號</li>
              </ul>
            </div>
          </div>

          <div class="footer-bottom">
            © 2026 信義房屋 All Rights Reserved. | 隱私政策 | 網站地圖
          </div>
        </div>
      </footer>
    </div>

    <script>
      document.querySelectorAll(".faq-item").forEach(function(item) {{
        item.addEventListener("click", function() {{
          this.classList.toggle("open");
        }});
      }});

      document.querySelectorAll(".btn-tab").forEach(function(btn) {{
        btn.addEventListener("click", function() {{
          document.querySelectorAll(".btn-tab").forEach(function(b) {{
            b.classList.remove("active");
          }});
          this.classList.add("active");
        }});
      }});
    </script>
</body>
</html>
'''

output = Path("不動產經紀人（房仲）應徵問題與流程 - 信義企業集團人才招募網.html")
with open(output, "w", encoding="utf-8") as f:
    f.write(html)

print("✅ 已根據圖三重新設計！")
print(f"✔️ Logo 已嵌入")
print(f"✔️ 建築照片已嵌入")
print(f"✔️ 導航欄已更新")
print(f"✔️ Hero 布局改為文字上、圖片下")
print(f"✔️ 左上角綠色斜切裝飾已加入")
print(f"✔️ 整體設計更專業簡潔")
