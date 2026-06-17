import os
from pathlib import Path

folder = r"G:\flyer"
image_exts = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'}

# 获取所有图片并按文件名排序
images = sorted(
    [f.name for f in Path(folder).iterdir() if f.suffix.lower() in image_exts]
)

# 教育风格 HTML 模板
html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>教育宣传资料</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: "PingFang SC", "Microsoft YaHei", "Helvetica Neue", sans-serif;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            min-height: 100vh;
            padding: 20px 10px 40px;
        }}
        .header {{
            text-align: center;
            padding: 30px 0 20px;
            background: rgba(255,255,255,0.7);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            margin-bottom: 30px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.05);
        }}
        .header h1 {{
            font-size: 2.2em;
            color: #2c3e50;
            font-weight: 700;
            letter-spacing: 2px;
        }}
        .header p {{
            color: #7f8c8d;
            margin-top: 8px;
            font-size: 1.1em;
        }}
        .gallery {{
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 25px;
            max-width: 600px;
            margin: 0 auto;
        }}
        .card {{
            width: 100%;
            background: white;
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0,0,0,0.08);
            transition: transform 0.2s, box-shadow 0.2s;
            cursor: pointer;
        }}
        .card:hover {{
            transform: translateY(-3px);
            box-shadow: 0 15px 40px rgba(0,0,0,0.12);
        }}
        .card img {{
            display: block;
            width: 100%;
            height: auto;
            border-bottom: 1px solid #ecf0f1;
        }}
        .card .label {{
            padding: 12px 18px;
            background: #f8f9fa;
            color: #2c3e50;
            font-size: 0.95em;
            display: flex;
            align-items: center;
            gap: 8px;
        }}
        .label::before {{
            content: "📘";
            font-size: 1.2em;
        }}
        /* 图片放大遮罩 */
        .lightbox {{
            display: none;
            position: fixed;
            top: 0; left: 0; right: 0; bottom: 0;
            background: rgba(0,0,0,0.9);
            z-index: 1000;
            justify-content: center;
            align-items: center;
        }}
        .lightbox img {{
            max-width: 95%;
            max-height: 90%;
            border-radius: 8px;
        }}
        .lightbox.show {{
            display: flex;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>📚 教育宣传图册</h1>
        <p>点击图片可放大查看 · 共 {len(images)} 张</p>
    </div>
    <div class="gallery">
'''

for i, img in enumerate(images, 1):
    html += f'''
        <div class="card" onclick="openLightbox('{img}')">
            <img src="{img}" alt="宣传图 {i}">
            <div class="label">第 {i} 页</div>
        </div>
'''

html += '''
    </div>

    <!-- 放大遮罩层 -->
    <div class="lightbox" id="lightbox" onclick="closeLightbox()">
        <img id="lightbox-img" src="" alt="">
    </div>

    <script>
        function openLightbox(src) {
            document.getElementById('lightbox-img').src = src;
            document.getElementById('lightbox').classList.add('show');
        }
        function closeLightbox() {
            document.getElementById('lightbox').classList.remove('show');
        }
    </script>
</body>
</html>
'''

# 写入文件
with open(os.path.join(folder, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(html)

print(f"✅ 已生成 index.html，包含 {len(images)} 张图片。")