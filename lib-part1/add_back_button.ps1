# 批量添加返回主页按钮到所有文章文件

$buttonCode = @'
    <a href="../index.html" style="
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
'@

$files = Get-ChildItem -Path $PSScriptRoot -Filter "article_*.html"
$updatedCount = 0
$skippedCount = 0

foreach ($file in $files) {
    $content = Get-Content $file.FullName -Raw -Encoding UTF8
    
    # 检查是否已经包含返回主页按钮
    if ($content -match '返回主页') {
        Write-Host "跳过 (已有按钮): $($file.Name)" -ForegroundColor Yellow
        $skippedCount++
        continue
    }
    
    # 在 </body> 之前插入按钮
    $newContent = $content -replace '(</body>)', "`n$buttonCode`n`n`$1"
    
    # 保存文件
    [System.IO.File]::WriteAllText($file.FullName, $newContent, [System.Text.Encoding]::UTF8)
    Write-Host "已更新: $($file.Name)" -ForegroundColor Green
    $updatedCount++
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "处理完成！" -ForegroundColor Cyan
Write-Host "更新文件数: $updatedCount" -ForegroundColor Green
Write-Host "跳过文件数: $skippedCount" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
