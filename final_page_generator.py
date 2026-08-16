#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path
import base64

# 讀取圖片並轉為 base64（這樣就不用相對路徑）
building_image_path = Path("building.jpg")
logo_path = Path("sinyi_logo.svg")

# 如果有圖片就讀，沒有就用佔位符
building_b64 = ""
if building_image_path.exists():
    with open(building_image_path, "rb") as f:
        building_b64 = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()

logo_content = ""
if logo_path.exists():
    with open(logo_path, "r", encoding="utf-8") as f:
        logo_content = f.read()
else:
    # Fallback SVG logo
    logo_content = '''<svg viewBox="0 0 200 140" xmlns="http://www.w3.org/2000/svg">
  <polygon points="60,20 100,70 20,70" fill="#E31C23"/>
  <path d="M 20 70 Q 40 90 80 85 L 60 70 Z" fill="#09A960"/>
  <path d="M 100 70 L 120 85 Q 160 90 180 70 Z" fill="#09A960"/>
  <text x="100" y="115" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#009960" text-anchor="middle">信義企業集團</text>
  <text x="100" y="135" font-family="Arial, sans-serif" font-size="12" fill="#009960" text-anchor="middle">SINYI GROUP</text>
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
        background: #f5f5f5;
        color: #1e1e1e;
      }}

      .page {{ max-width: 100%; background: #fff; }}

      /* ========== Header/Topbar ========== */
      .topbar {{
        height: 80px;
        background: #fff;
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 40px;
        border-bottom: 1px solid rgba(0, 0, 0, 0.08);
        position: sticky;
        top: 0;
        z-index: 100;
      }}

      .brand-wrap {{
        display: flex;
        align-items: center;
        gap: 16px;
      }}

      .logo-box {{
        width: 50px;
        height: 50px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
      }}

      .logo-box svg {{
        width: 100%;
        height: 100%;
      }}

      .brand-name {{
        font-weight: 900;
        font-size: 16px;
        color: #0f3d32;
        letter-spacing: 0.04em;
      }}

      .nav {{
        display: flex;
        gap: 32px;
        align-items: center;
        font-size: 14px;
      }}

      .nav a {{
        text-decoration: none;
        color: #333;
        transition: color 0.3s;
      }}

      .nav a:hover {{ color: #2f8567; }}

      .cta-button-header {{
        padding: 10px 24px;
        border-radius: 999px;
        background: linear-gradient(135deg, #2f8567, #5cae88);
        color: white;
        border: none;
        font-weight: 700;
        cursor: pointer;
        text-decoration: none;
        display: inline-block;
        transition: all 0.3s;
      }}

      .cta-button-header:hover {{
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(47, 133, 103, 0.3);
      }}

      /* ========== Hero Section ========== */
      .hero {{
        background: linear-gradient(135deg, #e8f5f0 0%, #d8ede5 100%);
        padding: 40px 40px 0;
        overflow: hidden;
      }}

      .hero-content {{
        display: grid;
        grid-template-columns: 1fr 1.2fr;
        gap: 40px;
        align-items: flex-start;
      }}

      .hero-text {{
        padding: 20px 0;
      }}

      .hero-text-small {{
        font-size: 14px;
        color: #2f8567;
        font-weight: 700;
        margin-bottom: 8px;
      }}

      .hero-title {{
        font-size: 56px;
        line-height: 1.1;
        margin: 0 0 12px 0;
        color: #0f3d32;
        font-weight: 900;
        letter-spacing: -0.02em;
      }}

      .hero-title-en {{
        color: #2f8567;
        font-weight: 800;
      }}

      .hero-title-cn {{
        display: block;
        color: #0f3d32;
        margin-top: 8px;
        font-size: 0.95em;
      }}

      .hero-image {{
        position: relative;
        height: 380px;
        background: linear-gradient(135deg, #c4e7d3 0%, #a8d1b5 100%);
        border-radius: 16px 16px 0 0;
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
        right: 20px;
        top: 20px;
        width: 90px;
        height: 90px;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.75);
        border: 3px solid rgba(47, 133, 103, 0.3);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 13px;
        font-weight: 700;
        color: #0f3d32;
        text-align: center;
        line-height: 1.3;
      }}

      /* ========== Tab/Button Section ========== */
      .tab-section {{
        background: rgba(255, 255, 255, 0.4);
        padding: 28px 40px;
        text-align: center;
      }}

      .tab-group {{
        display: flex;
        justify-content: center;
        gap: 16px;
      }}

      .tab {{
        padding: 12px 32px;
        border-radius: 999px;
        border: 2px solid #2f8567;
        background: white;
        color: #2f8567;
        font-weight: 700;
        font-size: 14px;
        cursor: pointer;
        transition: all 0.3s;
      }}

      .tab.active {{
        background: #2f8567;
        color: white;
        border-color: #2f8567;
      }}

      .tab:hover {{
        transform: translateY(-2px);
      }}

      /* ========== FAQ Section ========== */
      .faq-section {{
        background: rgba(255, 255, 255, 0.2);
        padding: 20px 40px 60px;
      }}

      .faq-container {{
        max-width: 900px;
        margin: 0 auto;
        background: rgba(255, 255, 255, 0.8);
        border-radius: 12px;
        border: 1px solid rgba(47, 133, 103, 0.15);
        overflow: hidden;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
      }}

      .faq-item {{
        border-bottom: 1px solid rgba(47, 133, 103, 0.12);
      }}

      .faq-item:last-child {{
        border-bottom: none;
      }}

      details {{
        width: 100%;
        margin: 0;
      }}

      summary {{
        list-style: none;
        cursor: pointer;
        user-select: none;
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 22px 28px;
        font-weight: 700;
        color: #1e1e1e;
        font-size: 15px;
        transition: background 0.2s;
      }}

      summary:hover {{
        background: rgba(47, 133, 103, 0.03);
      }}

      summary::-webkit-details-marker {{
        display: none;
      }}

      .q-num {{
        color: #2f8567;
        font-weight: 900;
        font-size: 16px;
        min-width: 28px;
        text-align: center;
      }}

      .q-text {{
        flex: 1;
        text-align: left;
      }}

      .plus-icon {{
        width: 20px;
        height: 20px;
        position: relative;
        flex-shrink: 0;
        color: #2f8567;
        font-weight: 300;
        font-size: 24px;
        line-height: 1;
      }}

      .answer {{
        padding: 0 28px 20px 56px;
        font-size: 14px;
        color: #555;
        line-height: 1.7;
        background: rgba(232, 245, 240, 0.3);
      }}

      /* ========== Pagination ========== */
      .pagination {{
        text-align: center;
        padding: 30px 0;
        font-size: 14px;
        color: #666;
      }}

      .pagination .dot {{
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #2f8567;
        display: inline-block;
        margin: 0 4px;
      }}

      /* ========== Process Section ========== */
      .process-section {{
        background: linear-gradient(180deg, rgba(232, 245, 240, 0.4), rgba(255, 255, 255, 0.6));
        padding: 80px 40px;
      }}

      .process-header {{
        text-align: center;
        margin-bottom: 60px;
      }}

      .process-header h2 {{
        font-size: 42px;
        color: #0f3d32;
        margin: 0;
        font-weight: 900;
        line-height: 1.3;
      }}

      .process-grid {{
        max-width: 1100px;
        margin: 0 auto;
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
        gap: 30px;
        position: relative;
      }}

      .process-step {{
        background: linear-gradient(135deg, #2f8567, #5cae88);
        color: white;
        padding: 16px 20px;
        border-radius: 8px;
        font-weight: 700;
        font-size: 13px;
        text-align: center;
        transform: skewX(-15deg);
        position: relative;
        box-shadow: 0 4px 12px rgba(47, 133, 103, 0.2);
      }}

      .process-step span {{
        display: block;
        transform: skewX(15deg);
        margin-top: 6px;
      }}

      /* ========== CTA Section ========== */
      .cta-section {{
        background: linear-gradient(180deg, #e8f5f0 0%, #d8ede5 100%);
        padding: 80px 40px;
        text-align: center;
      }}

      .cta-title {{
        font-size: 48px;
        color: #0f3d32;
        margin: 0 0 16px;
        font-weight: 900;
        line-height: 1.2;
      }}

      .cta-subtitle {{
        font-size: 24px;
        color: #2f8567;
        margin-bottom: 40px;
        font-weight: 700;
      }}

      .cta-buttons {{
        display: flex;
        justify-content: center;
        gap: 24px;
        flex-wrap: wrap;
      }}

      .cta-btn {{
        padding: 18px 48px;
        font-size: 16px;
        font-weight: 700;
        border: none;
        border-radius: 8px;
        cursor: pointer;
        transition: all 0.3s;
        text-decoration: none;
        display: inline-block;
        transform: skewX(-15deg);
      }}

      .cta-btn-primary {{
        background: linear-gradient(135deg, #2f8567, #5cae88);
        color: white;
        box-shadow: 0 6px 20px rgba(47, 133, 103, 0.3);
      }}

      .cta-btn-primary:hover {{
        transform: skewX(-15deg) translateY(-4px);
        box-shadow: 0 10px 28px rgba(47, 133, 103, 0.4);
      }}

      .cta-btn-secondary {{
        background: linear-gradient(135deg, #5cae88, #7fd1a7);
        color: white;
      }}

      .cta-btn-secondary:hover {{
        transform: skewX(-15deg) translateY(-4px);
      }}

      .cta-btn span {{
        display: inline-block;
        transform: skewX(15deg);
      }}

      /* ========== Footer ========== */
      .footer {{
        background: linear-gradient(180deg, #0f3d32 0%, #0a2a22 100%);
        color: white;
        padding: 50px 40px 30px;
        font-size: 13px;
      }}

      .footer-content {{
        max-width: 1200px;
        margin: 0 auto;
        display: grid;
        grid-template-columns: 2fr 1fr 1fr 1fr;
        gap: 40px;
        margin-bottom: 30px;
      }}

      .footer-brand-col {{
        display: flex;
        flex-direction: column;
        gap: 16px;
      }}

      .footer-logo {{
        width: 44px;
        height: 44px;
        background: rgba(255, 255, 255, 0.2);
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 8px;
      }}

      .footer-brand-name {{
        font-weight: 700;
        font-size: 14px;
      }}

      .footer-desc {{
        font-size: 12px;
        line-height: 1.6;
        opacity: 0.9;
      }}

      .footer-socials {{
        display: flex;
        gap: 12px;
        margin-top: 12px;
      }}

      .footer-social {{
        width: 28px;
        height: 28px;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.2);
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        transition: all 0.3s;
      }}

      .footer-social:hover {{
        background: rgba(255, 255, 255, 0.4);
      }}

      .footer-col h4 {{
        font-size: 14px;
        font-weight: 700;
        margin: 0 0 12px;
      }}

      .footer-col ul {{
        list-style: none;
        padding: 0;
        margin: 0;
      }}

      .footer-col li {{
        margin-bottom: 8px;
        opacity: 0.85;
      }}

      .footer-bottom {{
        border-top: 1px solid rgba(255, 255, 255, 0.1);
        padding-top: 20px;
        text-align: center;
        opacity: 0.75;
        font-size: 12px;
      }}

      /* ========== Responsive ========== */
      @media (max-width: 768px) {{
        .hero-content {{
          grid-template-columns: 1fr;
        }}
        
        .topbar {{
          padding: 0 20px;
          height: 70px;
        }}

        .nav {{
          display: none;
        }}

        .hero {{
          padding: 20px 20px 0;
        }}

        .hero-title {{
          font-size: 32px;
        }}

        .footer-content {{
          grid-template-columns: 1fr;
          gap: 24px;
        }}

        .process-grid {{
          grid-template-columns: repeat(2, 1fr);
        }}

        .cta-buttons {{
          flex-direction: column;
        }}
      }}
    </style>
</head>
<body>
    <div class="page">
      <!-- Header -->
      <header class="topbar">
        <div class="brand-wrap">
          <div class="logo-box">
            {logo_content}
          </div>
          <div class="brand-name">信義企業集團</div>
        </div>
        
        <nav class="nav">
          <a href="#faq">常見問題</a>
          <a href="#apply">應徵流程</a>
          <a href="#benefits">公司福利</a>
          <a href="#jobs">職缺列表</a>
          <a href="#contact">聯絡我們</a>
          <a href="#" class="cta-button-header">立即應徵</a>
        </nav>
      </header>

      <!-- Hero Section -->
      <section class="hero">
        <div class="hero-content">
          <div class="hero-text">
            <div class="hero-text-small">常見問題＆應徵流程</div>
            <h1 class="hero-title">
              <span class="hero-title-en">FAQ & How to Apply</span>
              <span class="hero-title-cn">不動產經紀人員應徵問題與流程</span>
            </h1>
          </div>
          
          <div class="hero-image">
            {'<img src="' + building_b64 + '" alt="城市建築">' if building_b64 else '<div style="width:100%; height:100%; background: linear-gradient(135deg, #c4e7d3, #a8d1b5); display: flex; align-items: center; justify-content: center; color: rgba(0,0,0,0.2);">建築照片</div>'}
            <div class="hero-badge">想了解<br>職涯挑戰</div>
          </div>
        </div>
      </section>

      <!-- Tab Section -->
      <section class="tab-section">
        <div class="tab-group">
          <button class="tab active">不動產經紀人常見問題</button>
          <button class="tab">其他職缺與應徵</button>
        </div>
      </section>

      <!-- FAQ Section -->
      <section class="faq-section" id="faq">
        <div class="faq-container">
          <div class="faq-item">
            <details open>
              <summary>
                <span class="q-num">Q1</span>
                <span class="q-text">新人前 6 個月真的有 5 萬元？7 萬元又是什麼？</span>
                <span class="plus-icon">+</span>
              </summary>
              <div class="answer">一般新人前 6 個月有保障月領 5 萬元；通過甄選的「信義雙 7 明日之星」計畫，則可挑戰首年月領 7 萬元。計劃內的菁英業務每 3 個月考核；潛力業務於第六個月達標，也可轉為菁英業務。成為菁英業務，第 7 個月起保障月領七萬或你當月有成交底薪 + 個團獎月領超過七萬，採擇優發放喔。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <span class="q-num">Q2</span>
                <span class="q-text">如果這個月沒有成交，會不會就沒有收入？</span>
                <span class="plus-icon">+</span>
              </summary>
              <div class="answer">不會。前 6 個月仍有 5 萬元保障薪資；第 7 個月起依年資與績效考核，為符合勞動法令的基本薪資底薪，不會因此沒有收入喔。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <span class="q-num">Q3</span>
                <span class="q-text">如果連續幾個月沒成交，會被直接淘汰嗎？</span>
                <span class="plus-icon">+</span>
              </summary>
              <div class="answer">不會只用「幾個月沒成交」決定去留。試用考核會綜合訓練進度、工作執行與績效進行階段檢核，師父、店長也會協助找出卡點、補強能力；最終是否轉正，仍依整體表現與公司辦法評估。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <span class="q-num">Q4</span>
                <span class="q-text">新人通常多久會有第一筆成交？</span>
                <span class="plus-icon">+</span>
              </summary>
              <div class="answer">沒有固定答案，會受到商圈、房市、客戶決策期及個人累積影響。公司提供 180 天系統訓練、一對一師徒制及店長陪跑，協助新人從開發、配案、帶看到交易流程逐步上手。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <span class="q-num">Q5</span>
                <span class="q-text">除了成交，新人還會看哪些表現？</span>
                <span class="plus-icon">+</span>
              </summary>
              <div class="answer">不只看成交，也會追蹤課程與證照進度、商圈／物件熟悉度、客戶追蹤、開發執行、服務流程及團隊協作，讓新人知道每個階段該累積哪些能力。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <span class="q-num">Q6</span>
                <span class="q-text">新人真的會有師父帶嗎？</span>
                <span class="plus-icon">+</span>
              </summary>
              <div class="answer">新人前 6 個月由資深師父一對一帶領，店長也會共同追蹤，從商圈熟悉、客戶開發、配案、帶看到交易流程逐步實作。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <span class="q-num">Q7</span>
                <span class="q-text">房仲是不是每天都在打陌生電話？</span>
                <span class="plus-icon">+</span>
              </summary>
              <div class="answer">不會只有陌生電話開發。日常還包含電話／訊息聯繫、社區走訪與服務、提供市場資訊、物件曝光、追蹤潛在需求等，也會運用公司系統與 AI 智能配案協助媒合。電話開發是工作的一部分，但不是全部。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <span class="q-num">Q8</span>
                <span class="q-text">沒有房仲經驗或證照，也可以應徵嗎？</span>
                <span class="plus-icon">+</span>
              </summary>
              <div class="answer">可以。面試時不必先有不動產經紀人證照；錄取後，公司會安排 4 天 30 小時的營業員課程，報到前通過考試即可。營業員考照費補助 1/3；入職前已有經紀人及格證明者，任職滿半年後另有 3 萬 6 千元獎勵。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <span class="q-num">Q9</span>
                <span class="q-text">沒有人脈也做得起來嗎？一定要先找親友買房嗎？</span>
                <span class="plus-icon">+</span>
              </summary>
              <div class="answer">不一定要靠親友成交，也不是所有物件與客戶都要自己從零開始找。信義採全台直營，銷售物件及客戶／物件資訊共享，再搭配 AI 配案、行銷、代書、法務、客服及 SinyiCare 十大守護等團隊資源，協助新人累積客戶與成交機會。</div>
            </details>
          </div>

          <div class="faq-item">
            <details>
              <summary>
                <span class="q-num">Q10</span>
                <span class="q-text">現在房市交易量比較低，新人會不會很難做？</span>
                <span class="plus-icon">+</span>
              </summary>
              <div class="answer">景氣確實會影響成交速度，但新人不需要完全自己承擔。前 6 個月有月領保障 5 萬元，第 7 個月起仍有底薪，並可運用全直營資料、AI 配案、房市／法規課程，以及行銷、代書、法務、客服等團隊資源，在市場較慢時持續累積客戶與專業，讓自己會有幫助客戶完成家業夢想的契機。</div>
            </details>
          </div>
        </div>

        <div class="pagination">
          <span class="dot"></span>
          <span>1</span>
          <span style="margin: 0 8px;">-</span>
          <span>...</span>
        </div>
      </section>

      <!-- Process Section -->
      <section class="process-section" id="apply">
        <div class="process-header">
          <h2>不動產經紀人員<br>應徵流程</h2>
        </div>
        
        <div class="process-grid">
          <div class="process-step"><strong>STEP 1</strong><span>點擊快速徵信</span></div>
          <div class="process-step"><strong>STEP 2</strong><span>人資審查入職</span></div>
          <div class="process-step"><strong>STEP 3</strong><span>面試確認</span></div>
          <div class="process-step"><strong>STEP 4</strong><span>繳交報名資料</span></div>
          <div class="process-step"><strong>STEP 5</strong><span>報到受訓</span></div>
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
          <a href="#" class="cta-btn cta-btn-primary"><span>認識集團福利</span></a>
          <a href="#" class="cta-btn cta-btn-secondary"><span>查看集團職缺</span></a>
        </div>
      </section>

      <!-- Footer -->
      <footer class="footer">
        <div class="footer-content">
          <div class="footer-brand-col">
            <div class="footer-logo">📍</div>
            <div class="footer-brand-name">信義房屋</div>
            <div class="footer-desc">我們是值得信賴的專業房仲品牌，提供安心、透明、創新與成長的職涯機會。</div>
            <div class="footer-socials">
              <div class="footer-social">f</div>
              <div class="footer-social">📷</div>
              <div class="footer-social">🔗</div>
              <div class="footer-social">💬</div>
            </div>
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
      </footer>
    </div>
</body>
</html>
'''

# 寫入檔案
output_path = Path("不動產經紀人（房仲）應徵問題與流程 - 信義企業集團人才招募網.html")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html)

print(f"✅ 完整頁面已生成！")
print(f"📁 檔案：{output_path}")
print(f"🖼️ 建築照片：{'已嵌入' if building_b64 else '未找到 - 使用佔位圖'}")
print(f"🎨 Logo：{'已嵌入' if logo_content else '使用默認 SVG'}")
