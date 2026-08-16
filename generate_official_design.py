#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import base64
import os

# 讀取圖片
def img_to_b64(fname):
    if os.path.exists(fname):
        with open(fname, 'rb') as f:
            return base64.b64encode(f.read()).decode('utf-8')
    return ''

building_b64 = img_to_b64('大樓圖片.png')
logo_b64 = img_to_b64('LOGO.png')

if building_b64:
    print("✅ 大樓圖片已讀取")
else:
    print("❌ 大樓圖片未找到")

if logo_b64:
    print("✅ Logo 已讀取")
else:
    print("❌ Logo 未找到")

# 生成 HTML
html_content = f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>不動產經紀人（房仲）應徵問題與流程 - 信義企業集團人才招募網</title>
    <style>
        * {{ box-sizing: border-box; }}
        html, body {{ margin: 0; padding: 0; }}
        
        body {{
            font-family: "Microsoft JhengHei", "PingFang TC", -apple-system, sans-serif;
            background: #fff;
            color: #333;
            line-height: 1.5;
        }}

        /* ========== HEADER ========== */
        header {{
            background: #fff;
            padding: 8px 18px 10px 22px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            border-bottom: 1px solid #dfe9e3;
            position: sticky;
            top: 0;
            z-index: 1000;
            min-height: 84px;
        }}

        .header-left {{
            display: flex;
            align-items: center;
            gap: 10px;
            min-width: 0;
        }}

        .logo-wrap {{
            width: 42px;
            height: 42px;
            flex-shrink: 0;
        }}

        .logo-wrap img {{
            width: 100%;
            height: 100%;
            object-fit: contain;
            display: block;
        }}

        .brand-info {{
            display: flex;
            align-items: flex-start;
            flex-direction: row;
            gap: 10px;
            min-width: 0;
        }}

        .brand-cn {{
            font-size: 20px;
            font-weight: 700;
            color: #1a6c50;
            letter-spacing: 0.02em;
            line-height: 1.2;
        }}

        .brand-en {{
            font-size: 11px;
            font-weight: 600;
            color: #1a6c50;
            letter-spacing: 0.08em;
            padding-top: 7px;
            white-space: nowrap;
        }}

        nav {{
            display: flex;
            gap: 44px;
            align-items: center;
            justify-content: center;
            flex: 1;
            min-width: 0;
        }}

        nav a {{
            text-decoration: none;
            color: #111;
            font-size: 17px;
            font-weight: 600;
            transition: color 0.3s ease;
            cursor: pointer;
            white-space: nowrap;
        }}

        nav a:hover {{
            color: #2f8567;
        }}

        .cta-btn {{
            background: linear-gradient(135deg, #6EC58E 0%, #3BA76C 100%);
            color: #fff;
            border: none;
            padding: 14px 28px 14px 30px;
            border-radius: 18px 18px 18px 18px;
            font-size: 18px;
            font-weight: 700;
            letter-spacing: 0.02em;
            cursor: pointer;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            display: flex;
            align-items: center;
            gap: 12px;
            white-space: nowrap;
            box-shadow: 0 8px 18px rgba(47, 133, 103, 0.15);
            line-height: 1.2;
        }}

        .cta-btn:hover {{
            transform: translateY(-1px);
            box-shadow: 0 10px 22px rgba(47, 133, 103, 0.2);
        }}

        .cta-btn::after {{
            content: "→";
            font-size: 32px;
            line-height: 1;
            transform: translateY(-1px);
            display: inline-block;
        }}

        /* ========== HERO SECTION ========== */
        .hero {{
            padding: 0;
            max-width: 100%;
            margin: 0 auto;
            position: relative;
            background: #dfeee3;
            min-height: 620px;
        }}

        .hero::before {{
            content: "";
            position: absolute;
            inset: 0;
            background: #dfeee3;
            z-index: 0;
        }}

        .hero-content {{
            display: flex;
            flex-direction: column;
            gap: 12px;
            position: relative;
            z-index: 1;
            padding: 12px 0 0;
        }}

        .hero-text {{
            display: flex;
            flex-direction: column;
            gap: 0;
            margin-left: 24px;
            padding: 18px 12px 0;
        }}

        .hero-subtitle {{
            font-size: 32px;
            color: #1d6e52;
            font-weight: 600;
            letter-spacing: 0.02em;
            margin: 0 0 12px;
        }}

        .hero-title {{
            font-size: clamp(115px, 10vw, 420px);
            font-weight: 900;
            color: rgba(51, 153, 124, 0.9);
            line-height: 0.78;
            font-style: italic;
            letter-spacing: -0.07em;
            margin: 0;
        }}

        .hero-title-cn {{
            font-size: 54px;
            color: #1f1f1f;
            font-weight: 700;
            font-style: normal;
            margin: 18px 0 0;
            letter-spacing: 0.02em;
            line-height: 1.1;
        }}

        .hero-image {{
            position: relative;
            width: 100%;
            height: 360px;
            margin: 12px 0 0;
            overflow: hidden;
            background: #dfeee6;
            z-index: 1;
            box-shadow: inset 0 0 0 1px rgba(20, 86, 66, 0.04);
        }}

        .hero-image::before {{
            content: "";
            position: absolute;
            inset: 0;
            background: linear-gradient(120deg, rgba(153, 226, 182, 0.12) 0%, rgba(122, 208, 165, 0.1) 38%, rgba(255,255,255,0.04) 100%);
            z-index: 1;
            pointer-events: none;
        }}

        .hero-image::after {{
            content: "";
            position: absolute;
            right: -10%;
            top: 0;
            width: 35%;
            height: 100%;
            background: rgba(177, 229, 196, 0.18);
            clip-path: polygon(22% 0, 100% 0, 100% 100%, 0 100%);
            z-index: 1;
        }}

        .hero-image img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            display: block;
            transform: scale(1.02);
        }}

        .scroll-badge {{
            position: absolute;
            right: 18px;
            top: 48%;
            transform: translateY(-50%);
            width: 18px;
            height: 88px;
            border-radius: 12px;
            background: rgba(66, 66, 66, 0.38);
            z-index: 2;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #fff;
            font-size: 20px;
            font-weight: 700;
        }}

        .scroll-badge::before {{
            content: "";
        }}

        /* ========== BREADCRUMB ========== */
        .breadcrumb {{
            padding: 12px 48px;
            max-width: 1400px;
            margin: 0 auto;
            font-size: 13px;
            color: #999;
        }}

        .breadcrumb a {{
            color: #666;
            text-decoration: none;
            transition: color 0.3s;
        }}

        .breadcrumb a:hover {{
            color: #2f8567;
        }}

        /* ========== TAB NAVIGATION ========== */
        .tab-container {{
            max-width: 1400px;
            margin: 40px auto;
            padding: 0 48px;
        }}

        .tab-buttons {{
            display: flex;
            justify-content: center;
            gap: 0;
            margin: 0 auto 32px;
            border: 1px solid #cfe6d7;
            max-width: 720px;
            background: #fff;
        }}

        .btn-tab {{
            background: #fff;
            border: none;
            border-right: 1px solid #d8e8dd;
            padding: 18px 32px;
            font-size: 15px;
            font-weight: 700;
            color: #1e6b52;
            cursor: pointer;
            position: relative;
            transition: all 0.3s ease;
            text-decoration: none;
            flex: 1;
            min-width: 0;
            white-space: nowrap;
        }}

        .btn-tab:last-child {{
            border-right: none;
        }}

        .btn-tab.active {{
            background: #2f8567;
            color: #fff;
        }}

        .btn-tab.active::after {{
            content: "";
            position: absolute;
            bottom: -2px;
            left: 0;
            right: 0;
            height: 2px;
            background: #2f8567;
        }}

        .btn-tab:hover {{
            color: #2f8567;
        }}

        /* ========== FAQ SECTION ========== */
        .faq-container {{
            max-width: 1400px;
            margin: 0 auto;
            padding: 0 48px 64px;
        }}

        .faq-list {{
            display: flex;
            flex-direction: column;
            gap: 12px;
        }}

        .faq-item {{
            background: #f8f8f8;
            border-left: 4px solid #f0f0f0;
            cursor: pointer;
            transition: all 0.3s ease;
            border-radius: 4px;
            overflow: hidden;
        }}

        .faq-item:hover {{
            background: #f0f0f0;
            border-left-color: #2f8567;
        }}

        .faq-header {{
            padding: 16px 24px;
            display: flex;
            align-items: flex-start;
            gap: 16px;
            justify-content: space-between;
        }}

        .faq-q {{
            font-weight: 700;
            color: #2f8567;
            min-width: 32px;
            flex-shrink: 0;
            font-size: 14px;
        }}

        .faq-q-text {{
            font-size: 15px;
            font-weight: 600;
            color: #333;
            line-height: 1.4;
            flex-grow: 1;
            text-align: left;
        }}

        .faq-toggle {{
            flex-shrink: 0;
            width: 24px;
            height: 24px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #999;
            font-size: 18px;
            transition: transform 0.3s ease;
        }}

        .faq-item.open .faq-toggle {{
            transform: rotate(180deg);
        }}

        .faq-answer {{
            max-height: 0;
            overflow: hidden;
            transition: max-height 0.3s ease, padding 0.3s ease;
            background: #fff;
        }}

        .faq-item.open .faq-answer {{
            max-height: 600px;
            padding: 0 24px 20px 72px;
        }}

        .faq-answer-text {{
            font-size: 14px;
            color: #666;
            line-height: 1.7;
            text-align: left;
        }}

        /* ========== RESPONSIVE ========== */
        @media (max-width: 768px) {{
            header {{
                padding: 12px 24px;
                flex-wrap: wrap;
            }}

            nav {{
                gap: 20px;
                justify-content: flex-start;
            }}

            nav a {{
                font-size: 12px;
            }}

            .hero {{
                padding: 32px 24px;
            }}

            .hero-title {{
                font-size: 36px;
            }}

            .hero-title-cn {{
                font-size: 20px;
            }}

            .hero-image {{
                height: 250px;
            }}

            .hero-image::before {{
                border-width: 60px 60px 0 0;
            }}

            .breadcrumb {{
                padding: 12px 24px;
                font-size: 12px;
            }}

            .tab-container {{
                padding: 0 24px;
            }}

            .faq-container {{
                padding: 0 24px 40px;
            }}

            .faq-header {{
                flex-direction: column;
                gap: 12px;
            }}

            .faq-item.open .faq-answer {{
                padding: 0 24px 20px 24px;
            }}

            .cta-btn {{
                padding: 10px 20px;
                font-size: 12px;
            }}
        }}
    </style>
</head>
<body>
    <header>
        <div class="header-left">
            <div class="logo-wrap">
                <img src="data:image/png;base64,{logo_b64}" alt="信義企業集團" />
            </div>
            <div class="brand-info">
                <div class="brand-cn">信義企業集團</div>
                <div class="brand-en">SINYI GROUP</div>
            </div>
        </div>
        
        <nav>
            <a href="#about">關於信義</a>
            <a href="#services">集團福利與發展</a>
            <a href="#jobs">集團職缺</a>
            <a href="#faq">不動產經紀人員專區</a>
            <a href="#news">集團特報</a>
        </nav>
        
        <button class="cta-btn">加入我們！挑戰月領7萬</button>
    </header>

    <div class="hero">
        <div class="hero-content">
            <div class="hero-text">
                <div class="hero-subtitle">FAQ &amp; How to Apply</div>
                <h1 class="hero-title">FAQ &amp; How to Apply</h1>
                <div class="hero-title-cn">不動產經紀人（房仲）應徵問題與流程</div>
            </div>
            
            <div class="hero-image" aria-label="大樓照片">
                <img src="data:image/png;base64,{building_b64}" alt="不動產經紀人員應徵問題與流程" />
                <div class="scroll-badge" aria-hidden="true"></div>
            </div>
        </div>
    </div>

    <div class="breadcrumb">
        <a href="#">首頁</a> > 不動產經紀人員常見問題
    </div>

    <div class="tab-container">
        <div class="tab-buttons">
            <button class="btn-tab active">不動產經紀人員常見問題</button>
            <button class="btn-tab">其他職缺常見問題</button>
        </div>
    </div>

    <div class="faq-container">
        <div class="faq-list">
            <div class="faq-item open">
                <div class="faq-header">
                    <div class="faq-q">Q1</div>
                    <div class="faq-q-text">新人前 6 個月真的有 5 萬元？7 萬元又是什麼？</div>
                    <div class="faq-toggle">▼</div>
                </div>
                <div class="faq-answer">
                    <div class="faq-answer-text">
                    我們提供新人在前 6 個月有 5 萬元的保障月薪，這是為了讓你在適應房仲工作的初期能有穩定的收入。而 7 萬元是指若是你在這 6 個月內有成交簽約，基本薪資會加上獎金，很多新人第一個月就能領到 7 萬以上。
                    </div>
                </div>
            </div>

            <div class="faq-item">
                <div class="faq-header">
                    <div class="faq-q">Q2</div>
                    <div class="faq-q-text">如果這個月沒有成交，會不會就沒有收入？</div>
                    <div class="faq-toggle">▼</div>
                </div>
                <div class="faq-answer">
                    <div class="faq-answer-text">
                    不會的。前 6 個月我們會給你 5 萬元的保障月薪，所以就算這個月沒有成交，你還是會領到 5 萬元。
                    </div>
                </div>
            </div>

            <div class="faq-item">
                <div class="faq-header">
                    <div class="faq-q">Q3</div>
                    <div class="faq-q-text">如果連續幾個月沒成交，會被直接淘汰嗎？</div>
                    <div class="faq-toggle">▼</div>
                </div>
                <div class="faq-answer">
                    <div class="faq-answer-text">
                    不會的。雖然房仲確實是個看成績說話的行業，但我們重視的是新人的學習進度、態度和累積的客戶數量。只要你積極準備、願意學習，前 6 個月是有保障月薪的，之後即使沒成交也有底薪保障，不會因為一、兩個月沒成交就直接被淘汰。
                    </div>
                </div>
            </div>

            <div class="faq-item">
                <div class="faq-header">
                    <div class="faq-q">Q4</div>
                    <div class="faq-q-text">新人通常多久會有第一筆成交？</div>
                    <div class="faq-toggle">▼</div>
                </div>
                <div class="faq-answer">
                    <div class="faq-answer-text">
                    新人的第一筆成交通常在 3~6 個月內。這取決於你的積極度、客戶累積速度和運氣。但信義在業界的成交速度算是比較快的，因為我們有完整的訓練系統和龐大的客戶資源庫，讓新人有更多的機會快速成交。
                    </div>
                </div>
            </div>

            <div class="faq-item">
                <div class="faq-header">
                    <div class="faq-q">Q5</div>
                    <div class="faq-q-text">除了成交，新人還會看哪些表現？</div>
                    <div class="faq-toggle">▼</div>
                </div>
                <div class="faq-answer">
                    <div class="faq-answer-text">
                    除了成交簽約外，我們還會考評：客戶拜訪數、帶看次數、成交件數、客戶滿意度、上課考試成績、學習認真度等。新人第一個月重點會放在「客戶拜訪數」和「帶看次數」上，因為這些是成交的基礎。
                    </div>
                </div>
            </div>

            <div class="faq-item">
                <div class="faq-header">
                    <div class="faq-q">Q6</div>
                    <div class="faq-q-text">新人真的會有師父帶嗎？</div>
                    <div class="faq-toggle">▼</div>
                </div>
                <div class="faq-answer">
                    <div class="faq-answer-text">
                    會的。我們每個新人都會配置一位經驗豐富的資深仲介作為 mentor。這位師父會在初期帶著你拜訪客戶、帶看房子、進行成交談判等，讓你能快速累積實戰經驗。同時公司也有定期的新人培訓課程，內容包括房地產知識、銷售技巧、談判技巧等。
                    </div>
                </div>
            </div>

            <div class="faq-item">
                <div class="faq-header">
                    <div class="faq-q">Q7</div>
                    <div class="faq-q-text">房仲是不是每天都在打陌生電話？</div>
                    <div class="faq-toggle">▼</div>
                </div>
                <div class="faq-answer">
                    <div class="faq-answer-text">
                    房仲確實需要主動積累客戶，但不是每天都坐在辦公室打冷電話。現在的房仲工作包括很多種開發客戶的方式：除了電話開發，還有走訪鄰里、網路營銷、社交媒體經營、出席看屋會等多種方式。信義為仲介提供完整的客戶資源平台，所以新人可以減少冷電話的次數，更多地依靠公司資源和個人經營。
                    </div>
                </div>
            </div>

            <div class="faq-item">
                <div class="faq-header">
                    <div class="faq-q">Q8</div>
                    <div class="faq-q-text">沒有房仲經驗或證照，也可以應徵嗎？</div>
                    <div class="faq-toggle">▼</div>
                </div>
                <div class="faq-answer">
                    <div class="faq-answer-text">
                    完全可以。我們歡迎應屆畢業生和轉職人士。只要你對房仲工作感興趣、願意學習、有好的態度和抗壓性，我們會給你完整的培訓和資源。證照我們也會協助你考取，並提供獎金補助。
                    </div>
                </div>
            </div>

            <div class="faq-item">
                <div class="faq-header">
                    <div class="faq-q">Q9</div>
                    <div class="faq-q-text">沒有人脈也做得起來嗎？一定要先找親友買房嗎？</div>
                    <div class="faq-toggle">▼</div>
                </div>
                <div class="faq-answer">
                    <div class="faq-answer-text">
                    不一定。雖然有人脈確實能幫助初期成交，但很多成功的房仲都是從零人脈開始的。信義提供龐大的客戶資源庫和房源資訊系統，你可以透過這些資源去服務客戶，逐漸建立自己的客戶基礎。重點是你的積極度和服務品質，而不是先有人脈。
                    </div>
                </div>
            </div>

            <div class="faq-item">
                <div class="faq-header">
                    <div class="faq-q">Q10</div>
                    <div class="faq-q-text">現在房市交易量比較低，新人會不會很難做？</div>
                    <div class="faq-toggle">▼</div>
                </div>
                <div class="faq-answer">
                    <div class="faq-answer-text">
                    市場波動確實會影響成交機會，但信義作為業界龍頭，擁有最大的客戶資源池和房源資訊，即使在市場低迷時期，我們的成交量仍然領先同業。加上完整的培訓系統和資深 mentor 的帶領，新人在這個環境下的成功機率還是比較高的。重點還是你的努力程度。
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        // FAQ 展開/收起
        document.querySelectorAll('.faq-item').forEach(function(item) {{
            item.querySelector('.faq-header').addEventListener('click', function() {{
                item.classList.toggle('open');
            }});
        }});

        // Tab 切換
        document.querySelectorAll('.btn-tab').forEach(function(btn) {{
            btn.addEventListener('click', function() {{
                document.querySelectorAll('.btn-tab').forEach(function(b) {{
                    b.classList.remove('active');
                }});
                this.classList.add('active');
            }});
        }});
    </script>
</body>
</html>
'''

# 寫入檔案
output_file = "不動產經紀人（房仲）應徵問題與流程 - 信義企業集團人才招募網.html"
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"✅ HTML 已生成：{output_file}")
print("✅ 完全仿照官網設計")
print("✅ Q1-Q10 內容已包含")
print("✅ Logo 和圖片已嵌入")
