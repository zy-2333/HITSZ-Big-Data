# Scrapy settings for douban_comment project

BOT_NAME = "douban_comment"

SPIDER_MODULES = ["douban_comment.spiders"]
NEWSPIDER_MODULE = "douban_comment.spiders"
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'

# Obey robots.txt rules
ROBOTSTXT_OBEY = True

# Configure concurrent requests and delay
CONCURRENT_REQUESTS_PER_DOMAIN = 2
DOWNLOAD_DELAY = 2

# Enable cookies
COOKIES_ENABLED = True
COOKIES_DEBUG = False

# 豆瓣Cookie配置
DOUBAN_COOKIES = {}

# 使用Scrapy内置的Feed导出功能（推荐）
FEEDS = {
    'data/%(name)s_%(time)s.csv': {
        'format': 'csv',
        'encoding': 'utf-8-sig',  # 使用-sig确保Excel正确识别UTF-8编码
        'fields': ['movie', 'content', 'comment_time', 'user_name', 'rating', 'movie_url', 'page'],
        'overwrite': True,
    },
    'data/%(name)s_%(time)s.json': {
        'format': 'json',
        'encoding': 'utf-8',
        'ensure_ascii': False,  # 确保中文字符正常显示
        'indent': 4,
        'overwrite': True,
    }
}

# 确保导出目录存在
import os
os.makedirs('data', exist_ok=True)

# 编码设置
FEED_EXPORT_ENCODING = 'utf-8'

# 禁用自定义Pipeline，使用Scrapy内置的Feed导出
ITEM_PIPELINES = {
    # "douban_comment.pipelines.DoubanCommentPipeline": 300,  # 注释或移除自定义Pipeline
    'douban_comment.pipelines.DoubanMovieCommentPipeline': 300,
}

# 日志设置
LOG_LEVEL = 'INFO'