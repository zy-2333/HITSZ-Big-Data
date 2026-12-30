# run.py 内容示例
import os
import sys
from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings

# 确保将项目目录添加到 Python 路径
project_path = os.path.dirname(os.path.abspath(__file__))
sys.path.append(project_path)

os.environ.setdefault('SCRAPY_SETTINGS_MODULE', 'douban_comment.settings')

if __name__ == "__main__":
    process = CrawlerProcess(get_project_settings())
    
    # 确保使用正确的爬虫名称
    process.crawl('douban_comment')  # 这里的名称必须与蜘蛛的name属性完全一致
    
    process.start()