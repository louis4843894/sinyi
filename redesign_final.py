#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path
import base64

# 讀取圖片
building_image_path = Path("building.jpg")
logo_path = Path("sinyi_logo.svg")

building_b64 = ""
if building_image_path.exists():
    with open(building_image_path, "rb") as f:
        building_b64 = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()

logo_content = ""
if logo_path.exists():
    with open(logo_path, "r", encoding="utf-8") as f:
        logo_content = f.read()
else:
    logo_content = '''<svg viewBox="0 0 200 140" xmlns="http://www.w3.org/2000/svg">
  <polygon points="60,20 100,70 20,70" fill="#E31C23"/>
  <path d="M 20 70 Q 40 90 80 85 L 60 70 Z" fill="#09A960"/>
  <path d="M 100 70 L 120 85 Q 160 90 180 70 Z" fill="#09A960"/>
  <text x="100" y="115" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#009960" text-anchor="middle">信義企業集團</text>
</svg>'''

html = f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>FAQ & How to Apply - 信義企業集團</title>
    <style>
      * {{ box-sizing: border-box; }}
      html, body {{ margin: 0; padding: 0; }}
      
      body {{
        font-family: "Microsoft JhengHei", "PingFang TC", Arial, sans-serif;
        background: #fafafa;
        color: #333;
        line-height: 1.6;
      }}

      .page {{ max-width: 100%; background: #fff; }}

      /* ========== Header ========== */
      header {{
        background: #fff;
        border-bottom: 1px solid #e8e8e8;
        padding: 12px 40px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        height: 72px;
        position: sticky;
        top: 0;
        z-index: 100;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
      }}

      .header-left {{
        display: flex;
        align-items: center;
        gap: 12px;
      }}

      .logo {{
        width: 42px;
        height: 42px;
        display: flex;
        align-items: center;
        justify-content: center;
      }}

      .logo svg {{
        width: 100%;
        height: 100%;
      }}

      .brand {{
        font-size: 13px;
        color: #666;
        font-weight: 600;
        white-space: nowrap;
      }}

      nav {{
        display: flex;
        gap: 28px;
        flex: 1;
        margin-left: 40px;
      }}

      nav a {{
        text-decoration: none;
        color: #666;
        font-size: 13px;
        font-weight: 600;
        transition: color 0.3s;
      }}

      nav a:hover {{
        color: #2f8567;
      }}

      .header-right {{
        display: flex;
        gap: 16px;
        align-items: center;
      }}

      .btn-apply {{
        padding: 10px 28px;
        border-radius: 20px;
        background: #2f8567;
        color: white;
        border: none;
        font-weight: 700;
        font-size: 13px;
        cursor: pointer;
        transition: all 0.3s;
        white-space: nowrap;
      }}

      .btn-apply:hover {{
        background: #236b51;
        box-shadow: 0 4px 12px rgba(47, 133, 103, 0.3);
      }}

      /* ========== Hero Section ========== */
      .hero {{
        background: linear-gradient(135deg, #e8f5f0 0%, #ddf0eb 100%);
        padding: 60px 40px;
      }}

      .hero-wrapper {{
        max-width: 1200px;
        margin: 0 auto;
        display: grid;
        grid-template-columns: 1fr 1.1fr;
        gap: 60px;
        align-items: center;
      }}

      .hero-text {{
        padding: 20px 0;
      }}

      .hero-label {{
        font-size: 13px;
        color: #2f8567;
        font-weight: 700;
        margin-bottom: 12px;
        letter-spacing: 0.05em;
      }}

      .hero-title {{
        font-size: 52px;
        line-height: 1.15;
        margin: 0 0 8px;
        color: #2f8567;
        font-weight: 900;
        letter-spacing: -0.02em;
      }}

      .hero-subtitle {{
        font-size: 24px;
        color: #1a3a31;
        font-weight: 700;
        margin: 0;
        line-height: 1.4;
      }}

      .hero-image {{
        position: relative;
        height: 380px;
        background: linear-gradient(135deg, #c4e7d3 0%, #a8d1b5 100%);
        border-radius: 12px;
        overflow: hidden;
      }}

      .hero-image img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
      }}

      .hero-badge {{
        position: absolute;
        right: 24px;
        top: 24px;
        width: 100px;
        height: 100px;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.85);
        border: 3px solid rgba(47, 133, 103, 0.25);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 12px;
        font-weight: 700;
        color: #1a3a31;
        text-align: center;
        line-height: 1.4;
      }}

      /* ========== Button Row ========== */
      .button-row {{
        background: #f5f5f5;
        padding: 32px 40px;
        text-align: center;
      }}

      .button-group {{
        display: flex;
        justify-content: center;
        gap: 16px;
        max-width: 1200px;
        margin: 0 auto;
      }}

      .btn {{
        padding: 12px 36px;
        border-radius: 20px;
        border: 2px solid #2f8567;
        background: white;
        color: #2f8567;
        font-weight: 700;
        font-size: 14px;
        cursor: pointer;
        transition: all 0.3s;
      }}

      .btn.primary {{
        background: #2f8567;
        color: white;
      }}

      .btn:hover {{
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(47, 133, 103, 0.2);
      }}

      /* ========== FAQ Section ========== */
      .faq-section {{
        background: #fff;
        padding: 50px 40px;
      }}

      .faq-wrapper {{
        max-width: 900px;
        margin: 0 auto;
      }}

      .faq-list {{
        border-top: 1px solid #e8e8e8;
      }}

      .faq-item {{
        border-bottom: 1px solid #e8e8e8;
        display: flex;
        align-items: flex-start;
        gap: 24px;
        padding: 20px 0;
        cursor: pointer;
        transition: background 0.2s;
      }}

      .faq-item:hover {{
        background: rgba(47, 133, 103, 0.02);
      }}

      .faq-num {{
        color: #2f8567;
        font-weight: 900;
        font-size: 14px;
        min-width: 32px;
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
        color: #ccc;
        font-size: 20px;
        font-weight: 300;
        min-width: 20px;
        text-align: right;
        transition: color 0.2s;
      }}

      .faq-item.open .faq-toggle {{
        color: #2f8567;
      }}

      /* ========== Pagination ========== */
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

      .page-num {{
        color: #666;
        font-size: 13px;
        margin: 0 4px;
      }}

      /* ========== Process Section ========== */
      .process-section {{
        background: #f5f5f5;
        padding: 80px 40px;
      }}

      .process-header {{
        text-align: center;
        max-width: 1200px;
        margin: 0 auto 60px;
      }}

      .process-header h2 {{
        font-size: 42px;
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

      .process-step {{
        background: linear-gradient(135deg, #2f8567, #5cae88);
        color: white;
        padding: 20px 16px;
        border-radius: 4px;
        font-weight: 700;
        font-size: 12px;
        text-align: center;
        transform: skewX(-20deg);
        position: relative;
        box-shadow: 0 2px 8px rgba(47, 133, 103, 0.15);
      }}

      .process-step strong {{
        display: block;
        font-size: 11px;
        margin-bottom: 4px;
        letter-spacing: 0.05em;
      }}

      .process-step span {{
        display: block;
        transform: skewX(20deg);
        font-size: 11px;
      }}

      /* ========== CTA Section ========== */
      .cta-section {{
        background: linear-gradient(135deg, #e8f5f0 0%, #ddf0eb 100%);
        padding: 80px 40px;
        text-align: center;
      }}

      .cta-title {{
        font-size: 44px;
        color: #1a3a31;
        margin: 0 0 12px;
        font-weight: 900;
        line-height: 1.2;
      }}

      .cta-subtitle {{
        font-size: 18px;
        color: #2f8567;
        margin-bottom: 40px;
        font-weight: 700;
      }}

      .cta-buttons {{
        display: flex;
        justify-content: center;
        gap: 20px;
      }}

      .cta-btn {{
        padding: 14px 40px;
        font-size: 14px;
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
        box-shadow: 0 6px 16px rgba(47, 133, 103, 0.3);
      }}

      /* ========== Footer ========== */
      footer {{
        background: linear-gradient(180deg, #0f3d32 0%, #0a2a22 100%);
        color: #ccc;
        padding: 50px 40px 30px;
        font-size: 12px;
      }}

      .footer-wrapper {{
        max-width: 1200px;
        margin: 0 auto;
      }}

      .footer-content {{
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

      .footer-socials {{
        display: flex;
        gap: 10px;
        margin-top: 12px;
      }}

      .social-icon {{
        width: 24px;
        height: 24px;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.15);
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        transition: all 0.3s;
        font-size: 10px;
      }}

      .social-icon:hover {{
        background: rgba(255, 255, 255, 0.3);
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

      .footer-col a {{
        color: #ccc;
        text-decoration: none;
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
        .hero-wrapper {{
          grid-template-columns: 1fr;
          gap: 30px;
        }}

        .hero-title {{
          font-size: 32px;
        }}

        nav {{
          display: none;
        }}

        .process-grid {{
          grid-template-columns: repeat(3, 1fr);
        }}

        .footer-content {{
          grid-template-columns: 1fr;
        }}

        .button-group {{
          flex-direction: column;
        }}
      }}
    </style>
</head>
<body>
    <div class="page">
      <!-- Header -->
      <header>
        <div class="header-left">
          <div class="logo">{logo_content}</div>
          <div class="brand">信義企業集團</div>
          <nav>
            <a href="#about">家族企業</a>
            <a href="#purchase">購屋資訊</a>
            <a href="#benefits">公司福利</a>
            <a href="#news">職場動態</a>
            <a href="#career">發展機會</a>
          </nav>
        </div>
        <div class="header-right">
          <button class="btn-apply">立即應徵</button>
        </div>
      </header>

      <!-- Hero Section -->
      <section class="hero">
        <div class="hero-wrapper">
          <div class="hero-text">
            <div class="hero-label">親切關鍵 · 誠心經營</div>
            <h1 class="hero-title">FAQ & How to Apply</h1>
            <h2 class="hero-subtitle">不動產經紀人員應徵問題與流程</h2>
          </div>
          
          <div class="hero-image">
            {'<img src="' + building_b64 + '" alt="城市建築">' if building_b64 else '<div style="width:100%; height:100%; background: linear-gradient(135deg, #c4e7d3, #a8d1b5);"></div>'}
            <div class="hero-badge">想了解<br>職涯挑戰</div>
          </div>
        </div>
      </section>

      <!-- Button Row -->
      <section class="button-row">
        <div class="button-group">
          <button class="btn primary">不動產經紀人常見問題</button>
          <button class="btn">其他職缺與應徵</button>
        </div>
      </section>

      <!-- FAQ Section -->
      <section class="faq-section">
        <div class="faq-wrapper">
          <div class="faq-list" id="faqList">
            <div class="faq-item">
              <span class="faq-num">Q1</span>
              <div class="faq-content">
                <p class="faq-question">新人前 6 個月真的有 5 萬元？7 萬元又是什麼？</p>
                <div class="faq-answer">一般新人前 6 個月有保障月領 5 萬元；通過甄選的「信義雙 7 明日之星」計畫，則可挑戰首年月領 7 萬元。計劃內的菁英業務每 3 個月考核；潛力業務於第六個月達標，也可轉為菁英業務。成為菁英業務，第 7 個月起保障月領七萬或你當月有成交底薪 + 個團獎月領超過七萬，採擇優發放喔。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>

            <div class="faq-item">
              <span class="faq-num">Q2</span>
              <div class="faq-content">
                <p class="faq-question">如果這個月沒有成交，會不會就沒有收入？</p>
                <div class="faq-answer">不會。前 6 個月仍有 5 萬元保障薪資；第 7 個月起依年資與績效考核，為符合勞動法令的基本薪資底薪，不會因此沒有收入喔。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>

            <div class="faq-item">
              <span class="faq-num">Q3</span>
              <div class="faq-content">
                <p class="faq-question">如果連續幾個月沒成交，會被直接淘汰嗎？</p>
                <div class="faq-answer">不會只用「幾個月沒成交」決定去留。試用考核會綜合訓練進度、工作執行與績效進行階段檢核，師父、店長也會協助找出卡點、補強能力；最終是否轉正，仍依整體表現與公司辦法評估。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>

            <div class="faq-item">
              <span class="faq-num">Q4</span>
              <div class="faq-content">
                <p class="faq-question">新人通常多久會有第一筆成交？</p>
                <div class="faq-answer">沒有固定答案，會受到商圈、房市、客戶決策期及個人累積影響。公司提供 180 天系統訓練、一對一師徒制及店長陪跑，協助新人從開發、配案、帶看到交易流程逐步上手。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>

            <div class="faq-item">
              <span class="faq-num">Q5</span>
              <div class="faq-content">
                <p class="faq-question">除了成交，新人還會看哪些表現？</p>
                <div class="faq-answer">不只看成交，也會追蹤課程與證照進度、商圈／物件熟悉度、客戶追蹤、開發執行、服務流程及團隊協作，讓新人知道每個階段該累積哪些能力。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>

            <div class="faq-item">
              <span class="faq-num">Q6</span>
              <div class="faq-content">
                <p class="faq-question">新人真的會有師父帶嗎？</p>
                <div class="faq-answer">新人前 6 個月由資深師父一對一帶領，店長也會共同追蹤，從商圈熟悉、客戶開發、配案、帶看到交易流程逐步實作。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>

            <div class="faq-item">
              <span class="faq-num">Q7</span>
              <div class="faq-content">
                <p class="faq-question">房仲是不是每天都在打陌生電話？</p>
                <div class="faq-answer">不會只有陌生電話開發。日常還包含電話／訊息聯繫、社區走訪與服務、提供市場資訊、物件曝光、追蹤潛在需求等，也會運用公司系統與 AI 智能配案協助媒合。電話開發是工作的一部分，但不是全部。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>

            <div class="faq-item">
              <span class="faq-num">Q8</span>
              <div class="faq-content">
                <p class="faq-question">沒有房仲經驗或證照，也可以應徵嗎？</p>
                <div class="faq-answer">可以。面試時不必先有不動產經紀人證照；錄取後，公司會安排 4 天 30 小時的營業員課程，報到前通過考試即可。營業員考照費補助 1/3；入職前已有經紀人及格證明者，任職滿半年後另有 3 萬 6 千元獎勵。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>

            <div class="faq-item">
              <span class="faq-num">Q9</span>
              <div class="faq-content">
                <p class="faq-question">沒有人脈也做得起來嗎？一定要先找親友買房嗎？</p>
                <div class="faq-answer">不一定要靠親友成交，也不是所有物件與客戶都要自己從零開始找。信義採全台直營，銷售物件及客戶／物件資訊共享，再搭配 AI 配案、行銷、代書、法務、客服及 SinyiCare 十大守護等團隊資源，協助新人累積客戶與成交機會。</div>
              </div>
              <span class="faq-toggle">+</span>
            </div>

            <div class="faq-item">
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
            <span class="page-num">1</span>
            <span class="page-num">-</span>
            <span class="page-num">...</span>
          </div>
        </div>
      </section>

      <!-- Process Section -->
      <section class="process-section">
        <div class="process-header">
          <h2>不動產經紀人員<br>應徵流程</h2>
        </div>
        
        <div class="process-grid">
          <div class="process-step"><strong>STEP 1</strong><span>點擊快速徵信</span></div>
          <div class="process-step"><strong>STEP 2</strong><span>人資審查入職</span></div>
          <div class="process-step"><strong>STEP 3</strong><span>面試確認</span></div>
          <div class="process-step"><strong>STEP 4</strong><span>繳交報名資料</span></div>
          <div class="process-step"><strong>STEP 5</strong><span>報到受訓</span></div>
        </div>

        <div class="process-grid">
          <div class="process-step"><strong>STEP 6</strong><span>錄取成功</span></div>
          <div class="process-step"><strong>STEP 7</strong><span>進入工作</span></div>
          <div class="process-step"><strong>STEP 8</strong><span>培訓陪跑</span></div>
          <div class="process-step"><strong>STEP 9</strong><span>安排職務</span></div>
          <div class="process-step"><strong>STEP 10</strong><span>正式上線</span></div>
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
        <div class="footer-wrapper">
          <div class="footer-content">
            <div class="footer-brand">
              <div class="footer-logo">🏢</div>
              <div class="footer-brand-name">信義房屋</div>
              <div class="footer-desc">我們是值得信賴的專業房仲品牌，提供安心、透明、創新與成長的職涯機會。</div>
              <div class="footer-socials">
                <div class="social-icon">f</div>
                <div class="social-icon">ig</div>
                <div class="social-icon">tw</div>
                <div class="social-icon">yt</div>
              </div>
            </div>

            <div class="footer-col">
              <h4>關於信義</h4>
              <ul>
                <li><a href="#">信義房屋</a></li>
                <li><a href="#">信義企管</a></li>
                <li><a href="#">不動產營業人員</a></li>
                <li><a href="#">加入我們</a></li>
              </ul>
            </div>

            <div class="footer-col">
              <h4>常見問題</h4>
              <ul>
                <li><a href="#">薪資制度</a></li>
                <li><a href="#">新人成長</a></li>
                <li><a href="#">職涯發展</a></li>
                <li><a href="#">應徵流程</a></li>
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
      // FAQ 展開/關閉
      document.querySelectorAll('.faq-item').forEach(item => {{
        item.addEventListener('click', function(e) {{
          if (e.target !== item && !item.contains(e.target.closest('.faq-item'))) return;
          this.classList.toggle('open');
        }});
      }});
    </script>
</body>
</html>
'''

output_path = Path("不動產經紀人（房仲）應徵問題與流程 - 信義企業集團人才招募網.html")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html)

print("✅ 已根據官方設計重新改造頁面！")
print(f"📁 {output_path.name}")
