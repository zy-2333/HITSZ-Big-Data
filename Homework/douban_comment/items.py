import scrapy

class DoubanCommentItem(scrapy.Item):
    movie = scrapy.Field()      # 电影名称
    content = scrapy.Field()     # 评论内容
    movie_url = scrapy.Field()  # 电影页面URL
    page = scrapy.Field()       # 评论页码
    comment_time = scrapy.Field() # 评论时间（如果可能获取）
    user_name = scrapy.Field()  # 用户名（如果可能获取）
    rating = scrapy.Field()     # 用户评分（如果可能获取）