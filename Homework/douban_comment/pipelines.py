import os
import re
from datetime import datetime
from itemadapter import ItemAdapter
from scrapy.exporters import CsvItemExporter, JsonItemExporter

class DoubanMovieCommentPipeline:
    def open_spider(self, spider):
        """爬虫启动时初始化"""
        # 创建总数据目录
        os.makedirs('data', exist_ok=True)
        
        # 初始化统计变量
        self.comment_count = 0
        self.movie_exporters = {}  # 存储每部电影的导出器
        
        spider.logger.info("初始化按电影分目录存储Pipeline...")

    def close_spider(self, spider):
        """爬虫关闭时完成所有操作"""
        # 关闭所有导出器
        for movie_name, exporters in self.movie_exporters.items():
            exporters['csv_exporter'].finish_exporting()
            exporters['json_exporter'].finish_exporting()
            exporters['csv_file'].close()
            exporters['json_file'].close()
        
        # 输出统计信息
        spider.logger.info("=" * 60)
        spider.logger.info(f"总共抓取评论数: {self.comment_count}")
        spider.logger.info(f"涉及电影数量: {len(self.movie_exporters)}")
        spider.logger.info("=" * 60)

    def process_item(self, item, spider):
        """处理每个项目"""
        try:
            adapter = ItemAdapter(item)
            movie_name = adapter.get('movie', '未知电影')
            
            # 清理电影名称中的非法字符
            safe_movie_name = self._sanitize_filename(movie_name)
            
            # 为每部电影创建单独的导出器（如果尚未创建）
            if safe_movie_name not in self.movie_exporters:
                self._create_movie_exporters(safe_movie_name, spider)
            
            # 获取该电影的导出器
            exporters = self.movie_exporters[safe_movie_name]
            
            # 导出到CSV和JSON
            exporters['csv_exporter'].export_item(item)
            exporters['json_exporter'].export_item(item)
            
            # 统计评论数
            self.comment_count += 1
            
            # 每100条评论输出一次进度
            if self.comment_count % 100 == 0:
                spider.logger.info(f"已处理 {self.comment_count} 条评论")
                
        except Exception as e:
            spider.logger.error(f"处理数据时出错: {e}")
            spider.logger.error(f"问题电影名称: '{movie_name}'")
        
        return item

    def _sanitize_filename(self, filename):
        """清理文件名中的非法字符"""
        if not filename:
            return "未知电影"
        
        # 移除首尾空白符
        filename = filename.strip()
        
        # 使用正则表达式替换非法字符
        safe_name = re.sub(r'[<>:"/\\|?*\n\r\t]', '_', filename)
        
        # 确保文件名不以点或空格结尾
        safe_name = safe_name.rstrip('. ')
        
        # 限制文件名长度
        if len(safe_name) > 50:
            safe_name = safe_name[:50]
        
        # 如果清理后文件名为空，使用默认值
        if not safe_name:
            safe_name = "未知电影"
        
        return safe_name

    def _create_movie_exporters(self, movie_name, spider):
        """为每部电影创建单独的导出器"""
        try:
            # 创建电影专属目录
            movie_dir = os.path.join('data', movie_name)
            os.makedirs(movie_dir, exist_ok=True)
            
            # 创建固定名称的文件（不包含时间戳）
            csv_filename = os.path.join(movie_dir, f'{movie_name}_comments.csv')
            json_filename = os.path.join(movie_dir, f'{movie_name}_comments.json')
            
            # 创建CSV导出器（使用追加模式）
            csv_file = open(csv_filename, 'ab')  # 二进制追加模式
            csv_exporter = CsvItemExporter(
                csv_file,
                encoding='utf-8-sig',
                fields_to_export=['movie', 'content', 'comment_time', 'user_name', 'rating', 'movie_url', 'page'],
                include_headers_line=True
            )
            
            # 如果是新文件，添加表头；如果是追加模式，不添加表头
            if os.path.getsize(csv_filename) == 0:
                csv_exporter.start_exporting()
            else:
                # 对于已存在的文件，我们不需要再次调用start_exporting
                # 因为这会导致重复的表头
                csv_exporter.headers = False
                csv_exporter.start_exporting()
            
            # 创建JSON导出器（使用追加模式需要特殊处理）
            json_file = open(json_filename, 'ab')
            # JSON文件需要特殊处理，因为标准的JSON需要完整的数组结构
            # 我们使用JSON Lines格式，每行一个完整的JSON对象
            json_exporter = JsonItemExporter(
                json_file,
                encoding='utf-8',
                ensure_ascii=False,
                indent=0  # 无缩进，每行一个JSON对象
            )
            
            # 对于JSON文件，我们使用JSON Lines格式
            if os.path.getsize(json_filename) == 0:
                json_exporter.start_exporting()
            else:
                # 对于已存在的文件，我们需要特殊处理
                # JSON Lines格式不需要特殊的开始/结束标记
                json_exporter.start_exporting()
            
            # 存储导出器和文件对象
            self.movie_exporters[movie_name] = {
                'csv_file': csv_file,
                'json_file': json_file,
                'csv_exporter': csv_exporter,
                'json_exporter': json_exporter
            }
            
            spider.logger.info(f"为电影《{movie_name}》创建输出文件: {csv_filename}, {json_filename}")
            
        except Exception as e:
            spider.logger.error(f"创建电影导出器时出错: {e}")
            spider.logger.error(f"问题电影名称: '{movie_name}'")
            # 这里可以添加回退逻辑
            raise

    def _create_fallback_exporters(self, movie_name, spider):
        """创建安全回退导出器（当主要方法失败时使用）"""
        try:
            # 使用更严格的清理
            safe_name = re.sub(r'[^a-zA-Z0-9_\-]', '_', movie_name)
            safe_name = safe_name[:30]  # 进一步限制长度
            
            # 使用默认数据目录
            fallback_dir = os.path.join('data', 'fallback')
            os.makedirs(fallback_dir, exist_ok=True)
            
            # 创建导出器
            csv_filename = os.path.join(fallback_dir, f'{safe_name}_comments.csv')
            json_filename = os.path.join(fallback_dir, f'{safe_name}_comments.json')
            
            csv_file = open(csv_filename, 'ab')
            csv_exporter = CsvItemExporter(
                csv_file,
                encoding='utf-8-sig',
                fields_to_export=['movie', 'content', 'comment_time', 'user_name', 'rating', 'movie_url', 'page'],
                include_headers_line=True
            )
            
            if os.path.getsize(csv_filename) == 0:
                csv_exporter.start_exporting()
            else:
                csv_exporter.headers = False
                csv_exporter.start_exporting()
            
            json_file = open(json_filename, 'ab')
            json_exporter = JsonItemExporter(
                json_file,
                encoding='utf-8',
                ensure_ascii=False,
                indent=0
            )
            
            if os.path.getsize(json_filename) == 0:
                json_exporter.start_exporting()
            else:
                json_exporter.start_exporting()
            
            self.movie_exporters[movie_name] = {
                'csv_file': csv_file,
                'json_file': json_file,
                'csv_exporter': csv_exporter,
                'json_exporter': json_exporter
            }
            
            spider.logger.warning(f"使用回退方案为电影《{movie_name}》创建输出文件")
            
        except Exception as e:
            spider.logger.error(f"回退方案也失败: {e}")
            raise