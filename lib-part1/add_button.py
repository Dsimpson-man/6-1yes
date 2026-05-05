import os
import glob

button_html = '''    <a href="../index.html" style="
        position: fixed;
        right: 20px;
        bottom: 30px;
        background: #5e4a34;
        color: #fffef9;
        padding: 0.6rem 1.2rem;
        border-radius: 3rem;
        font-family: 'Georgia', serif;
        font-size: 0.95rem;
        font-weight: 600;
        text-decoration: none;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        z-index: 999;
        transition: 0.2s;
        border: 1px solid #b3966f;
    " onmouseover="this.style.background='#8b6942'" onmouseout="this.style.background='#5e4a34'">
        🏠 返回主页
    </a>
'''

# 获取所有article_*.html文件
files = glob.glob('article_*.html')
updated = 0
skipped = 0

for file in files:
    # 读取文件
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查是否已有按钮
    if '返回主页' in content:
        print(f"跳过 (已有按钮): {file}")
        skipped += 1
        continue
    
    # 在</body>之前插入按钮
    new_content = content.replace('</body>', f'\n{button_html}\n\n</body>')
    
    # 写回文件
    with open(file, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"已更新: {file}")
    updated += 1

print(f"\n{'='*40}")
print(f"处理完成！")
print(f"更新文件数: {updated}")
print(f"跳过文件数: {skipped}")
print(f"{'='*40}")
