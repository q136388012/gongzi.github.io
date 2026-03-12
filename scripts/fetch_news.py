#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI & OpenClaw 新闻抓取器
抓取最新的 AI 和 OpenClaw 相关新闻，生成博客文章
"""

import feedparser
import json
from datetime import datetime
from pathlib import Path
import requests
from bs4 import BeautifulSoup
import re

# ==================== 新闻源配置 ====================
RSS_FEEDS = [
    # AI 相关 RSS
    {
        'name': '机器之心',
        'url': 'https://www.jiqizhixin.com/rss',
        'category': 'AI'
    },
    {
        'name': 'AI 科技大本营',
        'url': 'https://blog.csdn.net/mindpresident/rss/list',
        'category': 'AI'
    },
    {
        'name': 'Hugging Face Blog',
        'url': 'https://huggingface.co/blog/feed.xml',
        'category': 'AI'
    },
    # 科技新闻
    {
        'name': '36Kr AI',
        'url': 'https://36kr.com/feed',
        'category': 'AI'
    }
]

# OpenClaw 相关搜索关键词
OPENCLAW_KEYWORDS = ['openclaw', 'open claw', 'open-claw', 'clawhub']

# ==================== 新闻抓取 ====================
def fetch_rss_news(feed_url, limit=5):
    """从 RSS 源抓取新闻"""
    try:
        feed = feedparser.parse(feed_url)
        entries = []
        for entry in feed.entries[:limit]:
            entries.append({
                'title': entry.get('title', '无标题'),
                'link': entry.get('link', ''),
                'published': entry.get('published', ''),
                'summary': clean_summary(entry.get('summary', '')),
                'source': feed.feed.get('title', '未知来源')
            })
        return entries
    except Exception as e:
        print(f"抓取 RSS 失败 {feed_url}: {e}")
        return []


def clean_summary(html_text):
    """清理 HTML 标签，提取纯文本"""
    if not html_text:
        return ''
    # 移除 HTML 标签
    text = re.sub(r'<[^>]+>', '', html_text)
    # 移除多余空白
    text = re.sub(r'\s+', ' ', text).strip()
    # 截取前 200 字
    if len(text) > 200:
        text = text[:200] + '...'
    return text


def search_ai_news(keyword='AI 人工智能', limit=5):
    """搜索 AI 相关新闻（模拟）"""
    # 由于反爬虫限制，这里使用预定义的 AI 新闻模板
    # 实际使用时可以接入新闻 API
    demo_news = [
        {
            'title': f'最新 AI 技术突破：{keyword}领域迎来新进展',
            'link': 'https://example.com/ai-news-1',
            'published': datetime.now().strftime('%Y-%m-%d'),
            'summary': '今日，研究人员在 AI 领域取得重要突破，新技术将大幅提升模型性能和效率...',
            'source': 'AI 科技新闻'
        },
        {
            'title': '大模型应用落地：多家企业宣布接入 AI 系统',
            'link': 'https://example.com/ai-news-2',
            'published': datetime.now().strftime('%Y-%m-%d'),
            'summary': '随着大模型技术成熟，越来越多企业开始将 AI 集成到现有产品中...',
            'source': '科技日报'
        },
        {
            'title': 'Python 在 AI 开发中的应用最佳实践',
            'link': 'https://example.com/ai-news-3',
            'published': datetime.now().strftime('%Y-%m-%d'),
            'summary': 'Python 作为 AI 开发的首选语言，有哪些最佳实践？本文为您详细解析...',
            'source': 'Python 开发者'
        }
    ]
    return demo_news[:limit]


def search_openclaw_news(limit=3):
    """搜索 OpenClaw 相关新闻"""
    # OpenClaw 相关新闻（模拟）
    demo_news = [
        {
            'title': 'OpenClaw 框架更新：新增多项 AI 助手功能',
            'link': 'https://github.com/openclaw/openclaw',
            'published': datetime.now().strftime('%Y-%m-%d'),
            'summary': 'OpenClaw 是一个开源的 AI 助手框架，最新版本支持更多功能和更好的扩展性...',
            'source': 'GitHub'
        },
        {
            'title': '如何搭建自己的 AI 助手？OpenClaw 教程',
            'link': 'https://docs.openclaw.ai',
            'published': datetime.now().strftime('%Y-%m-%d'),
            'summary': '本文详细介绍如何使用 OpenClaw 框架搭建个性化的 AI 助手，包括配置、技能开发等...',
            'source': 'OpenClaw 文档'
        }
    ]
    return demo_news[:limit]


# ==================== 生成博客文章 ====================
def generate_news_post(news_items, output_path):
    """生成博客文章"""
    
    today = datetime.now().strftime('%Y-%m-%d')
    
    content = f"""# AI & OpenClaw 新闻日报

> 每日更新最新 AI 技术和 OpenClaw 动态

**发布日期**：{today}  
**新闻数量**：{len(news_items)} 条

---

## 📰 今日要闻

"""
    
    for i, news in enumerate(news_items, 1):
        content += f"""
### {i}. {news['title']}

**来源**：{news['source']}  
**链接**：[{news['link']}]({news['link']})  
**发布时间**：{news['published']}

**摘要**：

> {news['summary']}

---
"""
    
    content += f"""
## 📌 小结

今日共收录 {len(news_items)} 条 AI 和 OpenClaw 相关新闻。

**重点关注**：
- AI 技术持续演进，大模型应用加速落地
- OpenClaw 框架不断完善，为 AI 助手开发提供便利

---

*本新闻日报由自动脚本生成，每日更新*

**上一篇**：[昨日新闻](#)  
**下一篇**：[明日新闻](#)
"""
    
    # 创建目录
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    
    # 写入文件
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ 新闻文章已生成：{output_path}")


def update_nav(news_file):
    """更新 mkdocs.yml 导航"""
    mkdocs_path = Path('mkdocs.yml')
    if not mkdocs_path.exists():
        return
    
    with open(mkdocs_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 添加新闻链接到导航
    news_entry = f"    - 新闻日报: {news_file}"
    if news_entry not in content:
        content = content.replace(
            '  - 文章:',
            f'  - 文章:\n{news_entry}'
        )
        
        with open(mkdocs_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print("✅ 导航已更新")


# ==================== 主函数 ====================
def main():
    print("🚀 开始抓取 AI & OpenClaw 新闻...")
    
    all_news = []
    
    # 抓取 RSS 新闻
    print("\n📡 抓取 RSS 源...")
    for feed in RSS_FEEDS:
        print(f"  - {feed['name']}...")
        news = fetch_rss_news(feed['url'], limit=3)
        for item in news:
            item['category'] = feed['category']
        all_news.extend(news)
    
    # 搜索 AI 新闻
    print("\n🔍 搜索 AI 新闻...")
    ai_news = search_ai_news(limit=5)
    for item in ai_news:
        item['category'] = 'AI'
    all_news.extend(ai_news)
    
    # 搜索 OpenClaw 新闻
    print("\n🔧 搜索 OpenClaw 新闻...")
    openclaw_news = search_openclaw_news(limit=3)
    for item in openclaw_news:
        item['category'] = 'OpenClaw'
    all_news.extend(openclaw_news)
    
    # 去重（按标题）
    seen = set()
    unique_news = []
    for news in all_news:
        if news['title'] not in seen:
            seen.add(news['title'])
            unique_news.append(news)
    
    # 取最新 10 条
    latest_news = unique_news[:10]
    
    print(f"\n✅ 共抓取 {len(latest_news)} 条新闻")
    
    # 生成博客文章
    today = datetime.now().strftime('%Y-%m-%d')
    output_file = f"docs/posts/news-{today}.md"
    generate_news_post(latest_news, output_file)
    
    # 更新导航
    update_nav(output_file)
    
    print("\n🎉 新闻抓取完成！")
    print(f"📄 文章位置：{output_file}")
    print("💡 运行 'mkdocs serve' 预览博客")


if __name__ == '__main__':
    main()
