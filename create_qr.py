import os, qrcode
from pathlib import Path
from git import Repo

FOLDER = r"G:\flyer"
GITEE_USER = "yuanyang"
REPO_NAME = "flyer"
TOKEN = "5334c8bc8a790ef8876e505061d62577"          # 在 Gitee 设置 -> 私人令牌 里生成
IMAGE_EXTS = {'.jpg','.jpeg','.png','.gif','.bmp','.webp'}

# 1. 生成 index.html
images = sorted([f.name for f in Path(FOLDER).iterdir() if f.suffix.lower() in IMAGE_EXTS])
html = '<!DOCTYPE html><html lang="zh"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>宣传册</title><style>body{margin:0;padding:10px}img{display:block;max-width:100%;height:auto;margin-bottom:10px}</style></head><body>'
html += ''.join(f'<img src="{img}" alt="">' for img in images)
html += '</body></html>'
with open(os.path.join(FOLDER, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(html)

# 2. 初始化仓库并推送
repo = Repo.init(FOLDER)
repo.git.checkout(b='main')
repo.index.add(['index.html'] + images)    # 或者 repo.index.add('*')
repo.index.commit('update flyer page')
remote_url = f'https://{GITEE_USER}:{TOKEN}@gitee.com/{GITEE_USER}/{REPO_NAME}.git'
if 'origin' in [r.name for r in repo.remotes]:
    repo.remotes.origin.set_url(remote_url)
else:
    repo.create_remote('origin', remote_url)
repo.remotes.origin.push('main')

# 3. 生成二维码（地址：https://用户名.gitee.io/仓库名）
page_url = f'https://{GITEE_USER}.gitee.io/{REPO_NAME}'
qr = qrcode.make(page_url)
qr.save('flyer_qrcode.png')
print(f'完成！二维码已生成，网页地址：{page_url}')