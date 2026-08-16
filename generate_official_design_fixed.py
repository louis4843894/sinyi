#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import base64
from pathlib import Path


def img_to_b64(fname: str) -> str:
    path = Path(fname)
    if not path.exists():
        return ""
    return base64.b64encode(path.read_bytes()).decode("utf-8")


logo_b64 = img_to_b64("LOGO.png")
building_b64 = img_to_b64("大樓圖片.png")

if not logo_b64:
    raise FileNotFoundError("LOGO.png not found")
if not building_b64:
    raise FileNotFoundError("大樓圖片.png not found")

html = f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>不動產經紀人（房仲）應徵問題與流程 - 信義企業集團人才招募網</title>
    <style>
        * {{ box-sizing: border-box; }}
        html, body {{ margin: 0; padding: 0; }}
        body {{
            font-family: "Microsoft JhengHei", "PingFang TC", Arial, sans-serif;
            background: #fff;
            color: #1a1a1a;
            line-height: 1.4;
        }}

        .site-header {{
            background: #fff;
            border-bottom: 1px solid #edf2ee;
            min-height: 82px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 8px 20px 8px 24px;
            position: sticky;
            top: 0;
            z-index: 1000;
        }}

        .brand-wrap {{
            display: flex;
            align-items: center;
            gap: 10px;
        }}

        .logo-box {{
            width: 42px;
            height: 42px;
            flex-shrink: 0;
            display: flex;
            align-items: center;
            justify-content: center;
        }}

        .logo-box img {{
            width: 100%;
            height: 100%;
            object-fit: contain;
            display: block;
        }}

        .brand-text {{
            display: flex;
            align-items: flex-end;
            gap: 10px;
            line-height: 1.1;
            white-space: nowrap;
        }}

        .brand-cn {{
            color: #1a6c50;
            font-size: 20px;
            font-weight: 700;
            letter-spacing: 0.02em;
        }}

        .brand-en {{
            color: #1a6c50;
            font-size: 11px;
            font-weight: 600;
            letter-spacing: 0.08em;
            padding-bottom: 2px;
        }}

        .main-nav {{
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 44px;
            flex: 1;
            min-width: 0;
        }}

        .main-nav a {{
            text-decoration: none;
            color: #171717;
            font-size: 17px;
            font-weight: 600;
            white-space: nowrap;
        }}

        .cta-button {{
            background: linear-gradient(135deg, #73c98a 0%, #2f8567 100%);
            color: #fff;
            border: none;
            border-radius: 20px;
            font-size: 17px;
            font-weight: 700;
            padding: 14px 26px 14px 28px;
            display: inline-flex;
            align-items: center;
            gap: 12px;
            cursor: pointer;
            box-shadow: 0 8px 18px rgba(47, 133, 103, 0.16);
        }}

        .cta-button::after {{
            content: "→";
            font-size: 30px;
            line-height: 1;
            transform: translateY(-1px);
            display: inline-block;
        }}

        .hero-section {{
            background: #dfeee5;
            padding: 0;
            min-height: 540px;
            position: relative;
        }}

        .hero-inner {{
            max-width: 1500px;
            margin: 0 auto;
            padding: 18px 0 0;
        }}

        .hero-text {{
            padding: 10px 0 0 30px;
        }}

        .eyebrow {{
            font-size: 28px;
            color: #1a6c50;
            font-weight: 600;
            margin: 0 0 12px;
        }}

        .big-title {{
            margin: 0;
            line-height: 0.8;
            font-size: clamp(110px, 9vw, 410px);
            font-weight: 900;
            font-style: italic;
            letter-spacing: -0.08em;
            color: rgba(51, 155, 123, 0.88);
        }}

        .subtitle {{
            margin-top: 16px;
            font-size: clamp(34px, 3.2vw, 62px);
            font-weight: 700;
            line-height: 1.1;
            letter-spacing: 0.01em;
            color: #111;
        }}

        .hero-photo {{
            margin-top: 18px;
            width: 100%;
            height: 360px;
            overflow: hidden;
            background: #dfeee5;
        }}

        .hero-photo img {{
            display: block;
            width: 100%;
            height: 100%;
            object-fit: cover;
            object-position: center;
        }}

        .scroll-rail {{
            position: fixed;
            right: 10px;
            top: 0;
            width: 10px;
            height: 100vh;
            background: transparent;
            z-index: 10;
            pointer-events: none;
        }}

        .scroll-rail::before {{
            content: "";
            position: absolute;
            right: 0;
            top: 0;
            width: 4px;
            height: 100%;
            background: rgba(0,0,0,0.06);
            border-radius: 4px;
        }}

        .scroll-rail::after {{
            content: "";
            position: absolute;
            right: 0;
            top: 75%;
            width: 8px;
            height: 80px;
            background: rgba(0,0,0,0.18);
            border-radius: 8px;
        }}

        @media (max-width: 1024px) {{
            .main-nav {{
                gap: 20px;
            }}
            .main-nav a {{
                font-size: 14px;
            }}
            .cta-button {{
                font-size: 15px;
                padding: 12px 18px;
            }}
            .big-title {{
                font-size: 96px;
            }}
            .subtitle {{
                font-size: 32px;
            }}
        }}

        @media (max-width: 768px) {{
            .site-header {{
                flex-wrap: wrap;
                gap: 12px;
                padding: 12px 16px;
            }}
            .brand-text {{
                gap: 8px;
            }}
            .brand-cn {{
                font-size: 16px;
            }}
            .main-nav {{
                justify-content: flex-start;
                flex-wrap: wrap;
                gap: 12px 18px;
            }}
            .main-nav a {{
                font-size: 12px;
            }}
            .cta-button {{
                font-size: 14px;
                padding: 10px 16px;
            }}
            .hero-text {{
                padding-left: 18px;
            }}
            .eyebrow {{
                font-size: 20px;
            }}
            .big-title {{
                font-size: 72px;
            }}
            .subtitle {{
                font-size: 24px;
            }}
            .hero-photo {{
                height: 260px;
            }}
        }}
    </style>
</head>
<body>
    <header class="site-header">
        <div class="brand-wrap">
            <div class="logo-box">
                <img src="data:image/png;base64,{logo_b64}" alt="信義企業集團" />
            </div>
            <div class="brand-text">
                <div class="brand-cn">信義企業集團</div>
                <div class="brand-en">SINYI GROUP</div>
            </div>
        </div>

        <nav class="main-nav" aria-label="Main navigation">
            <a href="#about">關於信義</a>
            <a href="#benefits">集團福利與發展</a>
            <a href="#jobs">集團職缺</a>
            <a href="#faq">不動產經紀人員專區</a>
            <a href="#news">集團特報</a>
        </nav>

        <button class="cta-button">加入我們！挑戰月領7萬</button>
    </header>

    <main class="hero-section">
        <div class="hero-inner">
            <div class="hero-text">
                <div class="eyebrow">FAQ &amp; How to Apply</div>
                <h1 class="big-title">FAQ &amp; How to<br />Apply</h1>
                <div class="subtitle">不動產經紀人（房仲）應徵問題與流程</div>
            </div>
            <div class="hero-photo">
                <img src="data:image/png;base64,{building_b64}" alt="不動產經紀人員應徵問題與流程" />
            </div>
        </div>
    </main>

    <div class="scroll-rail" aria-hidden="true"></div>
</body>
</html>
'''

out_path = Path("不動產經紀人（房仲）應徵問題與流程 - 信義企業集團人才招募網.html")
out_path.write_text(html, encoding="utf-8")
print(f"✅ HTML 已生成：{out_path.name}")
