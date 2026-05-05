import glob
import re
import os

# 获取所有文章文件
files = glob.glob('article_*.html')
files.sort()

updated_count = 0

for file in files:
    # 提取文件编号
    match = re.search(r'article_(\d+)\.html', file)
    if not match:
        continue
    
    number = int(match.group(1))
    
    # 根据编号判断属于哪个 Part
    # 目前所有文件都是 Part 1，后续可以根据实际情况调整
    if number <= 1000:  # 假设 1000 以内都是 Part 1
        part = 'part1'
    elif number <= 2000:
        part = 'part2'
    else:
        part = 'part3'
    
    # 读取文件
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查是否已经有返回按钮
    if '返回主页' not in content:
        print(f"跳过 (无按钮): {file}")
        continue
    
    # 替换返回链接，添加 part 参数
    # 查找所有 href="../index.html" 或 href="../index.html?part=..."
    content = re.sub(
        r'href="\.\./index\.html(\?part=\w+)?\"',
        f'href="../index.html?part={part}"',
        content
    )
    
    # 写回文件
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"已更新 {file} -> 返回 {part}")
    updated_count += 1

print(f"\n总共更新了 {updated_count} 个文件")
