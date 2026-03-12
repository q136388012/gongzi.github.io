#!/bin/bash
# 有分店博客 - 每日新闻更新脚本

echo "🌸 有分店博客 - 新闻更新中..."

cd "$(dirname "$0")"

# 抓取新闻
python3 scripts/fetch_news.py

# 重新构建博客
echo ""
echo "📦 重新构建博客..."
python3 -m mkdocs build

echo ""
echo "✅ 更新完成！"
echo "💡 运行 'python3 -m mkdocs serve' 预览博客"
echo "💡 运行 'git add . && git commit -m "更新新闻" && git push' 部署到 GitHub"
