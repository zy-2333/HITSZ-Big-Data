import scrapy
from scrapy import signals
from douban_comment.items import DoubanCommentItem
from scrapy.utils.project import get_project_settings

class DoubanCommentSpider(scrapy.Spider):
    name = "douban_comment"
    allowed_domains = ["movie.douban.com"]


    start_urls = [
        # # 华语电影
        # "https://movie.douban.com/subject/1293908/",  # 《[城市之光](@replace=10002)》（注：原表误标，实际为卓别林作品）
        # "https://movie.douban.com/subject/1306249/",  # 《[唐伯虎点秋香](@replace=10004)》
        # "https://movie.douban.com/subject/1295409/",  # 《[纵横四海](@replace=10005)》
        # "https://movie.douban.com/subject/1304447/",  # 《[记忆碎片](@replace=10006)》（诺兰未重复）

        # # 日本电影
        # "https://movie.douban.com/subject/1292281/",  # 《[情书](@replace=10007)》
        # "https://movie.douban.com/subject/1293350/",  # 《[菊次郎的夏天](@replace=10008)》
        # "https://movie.douban.com/subject/1300299/",  # 《杀人回忆[](@replace=10009)》
        # "https://movie.douban.com/subject/1293359/",  # 《萤火虫之墓[](@replace=10010)》

        # # 韩国电影
        # "https://movie.douban.com/subject/21937445/",  # 《素媛[](@replace=10011)》
        # "https://movie.douban.com/subject/3072086/",  # 《熔炉[](@replace=10012)》
        # # 欧洲电影
        # "https://movie.douban.com/subject/1291838/",  # 《[低俗小说](@replace=10015)》
        # "https://movie.douban.com/subject/1292220/",  # 《[海上钢琴师](@replace=10016)》
        # "https://movie.douban.com/subject/1297052/",  # 《侧耳倾听[](@replace=10017)》

        # # 动画电影
        # "https://movie.douban.com/subject/1291583/",  # 《风之谷[](@replace=10019)》
        # "https://movie.douban.com/subject/1291584/",  # 《[天空之城](@replace=10020)》
        # "https://movie.douban.com/subject/11026735/",  # 《[超能陆战队](@replace=10021)》

        # # 经典剧情片
        # "https://movie.douban.com/subject/1292365/",  # 《[活着](@replace=10022)》
        # "https://movie.douban.com/subject/1292370/",  # 《[剪刀手爱德华](@replace=10023)》
        # "https://movie.douban.com/subject/1291828/",  # 《[天堂电影院](@replace=10025)》

        # # 其他地区
        # "https://movie.douban.com/subject/1292063/",  # 《[美丽人生](@replace=10026)》
        # "https://movie.douban.com/subject/1308817/",  # 《[小鞋子](@replace=10027)》（伊朗）
        # "https://movie.douban.com/subject/1302467/",  # 《黑客帝国[](@replace=10028)》（系列首部）

        # # 其他经典"https://movie.douban.com/subject/1292052/",  # 霸王别姬
        # "https://movie.douban.com/subject/1291546/",  # 活着
        # "https://movie.douban.com/subject/1295644/",  # 无间道
        # "https://movie.douban.com/subject/1292365/",  # 东邪西毒
        # "https://movie.douban.com/subject/1292220/",  # 甜蜜蜜
        # "https://movie.douban.com/subject/1292679/",  # 大闹天宫
        # "https://movie.douban.com/subject/1305164/",  # 花样年华
        # "https://movie.douban.com/subject/1291549/",  # 少林寺
        # "https://movie.douban.com/subject/1291560/",  # 阿飞正传
        # "https://movie.douban.com/subject/1303037/",  # 喜宴
        # "https://movie.douban.com/subject/1297359/",  # 饮食男女
        # "https://movie.douban.com/subject/1291543/",  # 英雄本色
        # "https://movie.douban.com/subject/1304447/",  # 暖暖内含光
        # "https://movie.douban.com/subject/1292434/",  # 一代宗师
        # "https://movie.douban.com/subject/1291999/",  # 重庆森林
        # "https://movie.douban.com/subject/1291557/",  # 花样年华
        # "https://movie.douban.com/subject/1291561/",  # 2046
        # "https://movie.douban.com/subject/1293350/",  # 赌神
        # "https://movie.douban.com/subject/1297052/",  # 狮子王之风云再起
        # "https://movie.douban.com/subject/1292000/",  # 狮子王之再起
        # "https://movie.douban.com/subject/1291583/",  # 纵横四海
        # "https://movie.douban.com/subject/1291585/",  # 黄飞鸿
        # "https://movie.douban.com/subject/1300117/",  # 无双
        # "https://movie.douban.com/subject/1295642/",  # 让子弹飞
        # "https://movie.douban.com/subject/1296753/",  # 投名状
        # "https://movie.douban.com/subject/1295399/",  # 狂蟒之灾
        # "https://movie.douban.com/subject/1293460/",  # 芙蓉镇
        # "https://movie.douban.com/subject/1300299/",  # 牯岭街少年杀人事件
        # "https://movie.douban.com/subject/1292233/",  # 狮子山下
        # "https://movie.douban.com/subject/1298624/",  # 新龙门客栈
        # "https://movie.douban.com/subject/1298250/",  # 英雄
        # "https://movie.douban.com/subject/1291572/",  # 大话西游之大圣娶亲
        # "https://movie.douban.com/subject/1299398/",  # 大话西游之月光宝盒
        # "https://movie.douban.com/subject/1292213/",  # 西游降魔篇
        # "https://movie.douban.com/subject/1303394/",  # 功夫
        # "https://movie.douban.com/subject/1291990/",  # 一一
        # "https://movie.douban.com/subject/1291875/",  # 站台
        # "https://movie.douban.com/subject/1293167/",  # 小武
        # "https://movie.douban.com/subject/1298638/",  # 青蛇
        # "https://movie.douban.com/subject/1292226/",  # 恋恋风尘
        # "https://movie.douban.com/subject/1293139/",  # 狮王争霸
        # "https://movie.douban.com/subject/1292889/",  # 黑炮事件
        # "https://movie.douban.com/subject/1300528/",  # 苏州河
        # "https://movie.douban.com/subject/1297941/",  # 冬冬的假期
        # "https://movie.douban.com/subject/1291555/",  # 2046
        # "https://movie.douban.com/subject/1292238/",  # 吾土吾民
        # "https://movie.douban.com/subject/1292371/",  # 妈妈再爱我一次
        # "https://movie.douban.com/subject/1305160/",  # 阳光灿烂的日子
        # "https://movie.douban.com/subject/1291828/",  # 人在囧途
        # "https://movie.douban.com/subject/1293929/",  # 狮子王争霸
        # "https://movie.douban.com/subject/1291998/",  # 倩女幽魂
        
        # "https://movie.douban.com/subject/1292052/",  # 肖申克的救赎
        # "https://movie.douban.com/subject/1291546/",  # 霸王别姬
        # "https://movie.douban.com/subject/1292722/",  # 阿甘正传
        # "https://movie.douban.com/subject/1295644/",  # 这个杀手不太冷
        # "https://movie.douban.com/subject/1292720/",  # 泰坦尼克号
        # "https://movie.douban.com/subject/1291841/",  # 教父
        # "https://movie.douban.com/subject/1293172/",  # 末代皇帝
        # "https://movie.douban.com/subject/1291832/",  # 低俗小说
        # "https://movie.douban.com/subject/1291560/",  # 龙猫
        # "https://movie.douban.com/subject/1291561/",  # 千与千寻
        # # 欧洲电影
        # "https://movie.douban.com/subject/1292215/",  # 美丽人生
        # "https://movie.douban.com/subject/1292217/",  # 天堂电影院
        # "https://movie.douban.com/subject/1291552/",  # 海上钢琴师
        # "https://movie.douban.com/subject/1292214/",  # 触不可及
        # "https://movie.douban.com/subject/1292218/",  # 放牛班的春天
        # "https://movie.douban.com/subject/1292216/",  # 天使爱美丽
        # "https://movie.douban.com/subject/1292219/",  # 窃听风暴
        # "https://movie.douban.com/subject/1292221/",  # 罗拉快跑
        # "https://movie.douban.com/subject/1292223/",  # 再见列宁
        # "https://movie.douban.com/subject/1292224/",  # 勇往直前
        # # 亚洲电影
        # "https://movie.douban.com/subject/1292225/",  # 七武士
        # "https://movie.douban.com/subject/1292226/",  # 东京物语
        # "https://movie.douban.com/subject/1292227/",  # 情书
        # "https://movie.douban.com/subject/1292228/",  # 无人知晓
        # "https://movie.douban.com/subject/1292229/",  # 小偷家族
        # "https://movie.douban.com/subject/1292230/",  # 寄生虫
        # "https://movie.douban.com/subject/1292231/",  # 杀人回忆
        # "https://movie.douban.com/subject/1292232/",  # 老男孩
        # "https://movie.douban.com/subject/1292233/",  # 燃烧
        # "https://movie.douban.com/subject/1292234/",  # 素媛
        # # 印度电影
        # "https://movie.douban.com/subject/1292235/",  # 三傻大闹宝莱坞
        # "https://movie.douban.com/subject/1292236/",  # 摔跤吧！爸爸
        # "https://movie.douban.com/subject/1292237/",  # 地球上的星星
        # "https://movie.douban.com/subject/1292238/",  # 我的个神啊
        # "https://movie.douban.com/subject/1292239/",  # 午餐盒
        # # 其他地区电影
        # "https://movie.douban.com/subject/1292240/",  # 上帝之城
        # "https://movie.douban.com/subject/1292241/",  # 中央车站
        # "https://movie.douban.com/subject/1292242/",  # 精英部队
        # "https://movie.douban.com/subject/1292243/",  # 谜一样的双眼
        # "https://movie.douban.com/subject/1292244/",  # 荒蛮故事
        # "https://movie.douban.com/subject/1292245/",  # 深海长眠
        # "https://movie.douban.com/subject/1292246/",  # 崩溃边缘的女人
        # "https://movie.douban.com/subject/1292247/",  # 关于我母亲的一切
        # "https://movie.douban.com/subject/1292248/",  # 活埋
        # # 经典电影
        # "https://movie.douban.com/subject/1292249/",  # 卡萨布兰卡
        # "https://movie.douban.com/subject/1292250/",  # 音乐之声
        # "https://movie.douban.com/subject/1292251/",  # 飞越疯人院
        # "https://movie.douban.com/subject/1292252/",  # 沉默的羔羊
        # "https://movie.douban.com/subject/1292253/",  # 拯救大兵瑞恩
        # "https://movie.douban.com/subject/1292254/",  # 黑客帝国
        
        # "https://movie.douban.com/subject/1291549/",  # 《阿飞正传》
        # "https://movie.douban.com/subject/1305690/",  # 《阿凡达》
        # "https://movie.douban.com/subject/1294638/",  # 《勇敢的心》
        # "https://movie.douban.com/subject/1305487/",  # 《猫妖传》
        # "https://movie.douban.com/subject/1316510/",  # 《射雕英雄传之东成西就》
        # "https://movie.douban.com/subject/1428175/",  # 《血战钢锯岭》
        # "https://movie.douban.com/subject/1787291/",  # 《被嫌弃的松子的一生》
        # "https://movie.douban.com/subject/20495023/",  # 《寻梦环游记》
        # "https://movie.douban.com/subject/27000084/",  # 《请以你的名字呼唤我》
        # "https://movie.douban.com/subject/3072086/",  # 《熔炉》
        # "https://movie.douban.com/subject/6786002/",  # 《触不可及》
        # "https://movie.douban.com/subject/30166972/",  # 《少年的你》
        # "https://movie.douban.com/subject/30402296/",  # 《天气之子》
        # "https://movie.douban.com/subject/26683290/",  # 《你的名字。》
        # "https://movie.douban.com/subject/5322596/",  # 《超脱》
        # "https://movie.douban.com/subject/3742360/",  # 《让子弹飞》
        # "https://movie.douban.com/subject/334115极6/",  # 《飞屋环游记》
        # "https://movie.douban.com/subject/34805219/",  # 《心灵奇旅》
        # "https://movie.douban.com/subject/26794435/",  # 《哪吒之魔童降世》
        # "https://movie.douban.com/subject/4739952/",  # 《初恋这件小事》
        # "https://movie.douban.com/subject/4915857/",  # 《国王的演讲》
        # "https://movie.douban.com/subject/1304447/",  # 《记忆碎片》
        # "https://movie.douban.com/subject/1291579/",  # 《机器人总动员》
        # "https://movie.douban.com/subject/1865703/",  # 《红辣椒》
        # "https://movie.douban.com/subject/25894431/",  # 《昼颜》
        # "https://movie.douban.com/subject/30402296/",  # 《想哭的我戴上了猫的面具》
        # "https://movie.douban.com/subject/1300992/",  # 《完美蓝色》
        # "https://movie.douban.com/subject/1291572/",  # 《怪兽大学》
        # "https://movie.douban.com/subject/1291569/",  # 《玩具总动员》
        # "https://movie.douban.com/subject/1291568/",  # 《玩具总动员2》
        # "https://movie.douban.com/subject/1291567/"   # 《玩具总动员3》
        # "https://movie.douban.com/subject/1307811/",  # 《魔女宅急便[](@replace=10007)》
        # "https://movie.douban.com/subject/1959877/",  # 《悬崖上的金鱼姬[](@replace=10009)》
        # "https://movie.douban.com/subject/25870084/",  # 《怪物之子[](@replace=10017)》
        # "https://movie.douban.com/subject/20495023/",  # 《[言叶之庭](@replace=10020)》
        # "https://movie.douban.com/subject/30479644/",  # 《[铃芽之旅](@replace=10023)》
        # "https://movie.douban.com/subject/27166443/",  # 《[春宵苦短，少女前进吧！](@replace=10025)》
        # "https://movie.douban.com/subject/26649604/",  # 《[大鱼海棠](@replace=10034)》
        # "https://movie.douban.com/subject/26935251/",  # 《[罗小黑战记](@replace=10030)》
        # "https://movie.douban.com/subject/30479645/",  # 《浪浪山小妖怪[](@replace=10031)》[6](@ref)
        # "https://movie.douban.com/subject/1291656/",  # 《我的邻居山田君[](@replace=10164)》
        
        
        "https://movie.douban.com/subject/1301753/",  # 《[狮子王](@replace=10037)》（日本制作）
        "https://movie.douban.com/subject/1291587/",  # 《萤火虫之墓[](@replace=10038)》
        "https://movie.douban.com/subject/1303021/",  # 《[小鬼当家](@replace=10039)》（日本制作）
        "https://movie.douban.com/subject/1307317/",  # 《[海底总动员](@replace=10040)》（日本制作）
        "https://movie.douban.com/subject/1291579/",  # 《[机器人总动员](@replace=10041)》（日本制作）
        "https://movie.douban.com/subject/1291578/",  # 《[怪兽电力公司](@replace=10042)》（日本制作）
        "https://movie.douban.com/subject/1309199/",  # 《[驯龙高手](@replace=10043)》（日本制作）
        "https://movie.douban.com/subject/1291577/",  # 《[飞屋环游记](@replace=10044)》（日本制作）
        "https://movie.douban.com/subject/1291576/",  # 《[美食总动员](@replace=10045)》（日本制作）
        "https://movie.douban.com/subject/1291575/",  # 《[超人总动员](@replace=10046)》（日本制作）
        "https://movie.douban.com/subject/1291574/",  # 《[海底总动员2](@replace=10047)》（日本制作）
        "https://movie.douban.com/subject/1291573/",  # 《[怪兽大学](@replace=10048)》（日本制作）
        "https://movie.douban.com/subject/1291572/",  # 《[汽车总动员](@replace=10049)》（日本制作）
        "https://movie.douban.com/subject/1291571/",  # 《[虫虫危机](@replace=10050)》（日本制作）
        "https://movie.douban.com/subject/1291707/",  # 《星际牛仔：天国之门[](@replace=10215)》
        "https://movie.douban.com/subject/1291708/",  # 《混沌武士[](@replace=10216)》
        "https://movie.douban.com/subject/1291709/",  # 《[太空丹迪](@replace=10217)》
        "https://movie.douban.com/subject/1291710/",  # 《恶童[](@replace=10218)》
        "https://movie.douban.com/subject/1291711/",  # 《心理测量者剧场版[](@replace=10219)》
        "https://movie.douban.com/subject/1291712/",  # 《[普罗米亚](@replace=10220)》
        "https://movie.douban.com/subject/1291713/",  # 《[天元突破红莲螺岩](@replace=10221)》
        "https://movie.douban.com/subject/1291714/",  # 《KLK[](@replace=10222)》
        "https://movie.douban.com/subject/1291715/",  # 《乐园追放[](@replace=10223)》
        "https://movie.douban.com/subject/1291716/",  # 《[王立宇宙军](@replace=10224)》
        "https://movie.douban.com/subject/1291717/",  # 《[蓝宝石之谜](@replace=10225)》
        "https://movie.douban.com/subject/1291718/",  # 《[新世纪福音战士剧场版](@replace=10226)》
        "https://movie.douban.com/subject/1291719/",  # 《[凉宫春日的消失](@replace=10227)》
        "https://movie.douban.com/subject/1291720/",  # 《[轻音少女剧场版](@replace=10228)》
        "https://movie.douban.com/subject/1291721/",  # 《[声之形](@replace=10229)》
        "https://movie.douban.com/subject/1291722/",  # 《利兹与青鸟[](@replace=10230)》
        "https://movie.douban.com/subject/1291723/",  # 《[玉子爱情故事](@replace=10231)》
        "https://movie.douban.com/subject/1291724/",  # 《[穿越时空的少女](@replace=10232)》
        "https://movie.douban.com/subject/1291725/",  # 《夏日大作战[](@replace=10233)》
        "https://movie.douban.com/subject/1291726/",  # 《狼的孩子雨和雪[](@replace=10234)》
        "https://movie.douban.com/subject/1291727/",  # 《怪物之子[](@replace=10235)》
        "https://movie.douban.com/subject/1291728/",  # 《未来的未来[](@replace=10236)》
        "https://movie.douban.com/subject/1291729/",  # 《[龙与雀斑公主](@replace=10237)》
        "https://movie.douban.com/subject/1291730/",  # 《[海兽之子](@replace=10238)》
        "https://movie.douban.com/subject/1291731/",  # 《[天气之子](@replace=10239)》
        "https://movie.douban.com/subject/1291732/",  # 《[你的名字。](@replace=10240)》
        "https://movie.douban.com/subject/1291733/",  # 《[言叶之庭](@replace=10241)》
        "https://movie.douban.com/subject/1291734/",  # 《秒速5厘米[](@replace=10242)》
        "https://movie.douban.com/subject/1291735/",  # 《云之彼端，约定的地方[](@replace=10243)》
        "https://movie.douban.com/subject/1291736/",  # 《星之声[](@replace=10244)》
        "https://movie.douban.com/subject/1291737/",  # 《她和她的猫[](@replace=10245)》
        "https://movie.douban.com/subject/1291738/",  # 《追逐繁星的孩子[](@replace=10246)》
        "https://movie.douban.com/subject/1291739/",  # 《十字路口[](@replace=10247)》
        "https://movie.douban.com/subject/1291740/",  # 《某人的目光[](@replace=10248)》
        "https://movie.douban.com/subject/1291741/",  # 《[铃芽之旅](@replace=10249)》
        "https://movie.douban.com/subject/1291742/",  # 《[红辣椒](@replace=10250)》
        "https://movie.douban.com/subject/1291743/",  # 《[千年女优](@replace=10251)》
        "https://movie.douban.com/subject/1291744/",  # 《[东京教父](@replace=10252)》
        "https://movie.douban.com/subject/1291745/",  # 《未麻的部屋[](@replace=10253)》
        "https://movie.douban.com/subject/1291746/",  # 《妄想代理人[](@replace=10254)》
        "https://movie.douban.com/subject/1291747/",  # 《回忆三部曲[](@replace=10255)》
    ]
    settings = get_project_settings()
    custom_cookies = settings.get('DOUBAN_COOKIES', {})

    max_pages = 80

    comment_count = 0
    
    def start_requests(self):
        """重写start_requests方法，添加Cookie"""
        for url in self.start_urls:
            comments_url = url + "comments?start=0&limit=20&sort=new_score&status=P"
            yield scrapy.Request(
                comments_url,
                cookies=self.custom_cookies,
                callback=self.parse,
                meta={"movie_url": url, "page": 1},
                dont_filter=False
            )
    
    def parse(self, response):
        """解析评论页面"""
        # 提取电影标题
        title_text = response.css("title::text").get()
        movie_title = title_text.split(" ")[0] if title_text else "未知电影"
        current_page = response.meta["page"]
        movie_url = response.meta["movie_url"]
        
        # 调试信息
        self.logger.info(f"正在爬取 {movie_title} 第 {current_page} 页评论")
        
        # 提取评论
        comments = response.css("div.comment-item")
        if not comments:
            self.logger.warning(f"未找到评论: {response.url}")
            
        for comment in comments:
            content = comment.css("span.short::text").get()
            if content:
                self.comment_count += 1
                
                item = DoubanCommentItem()
                item['movie'] = movie_title
                item['content'] = content.strip()
                item['movie_url'] = movie_url
                item['page'] = current_page
                
                # 尝试提取其他信息（用户名、评分、时间等）
                user_name = comment.css("span.comment-info a::text").get()
                if user_name:
                    item['user_name'] = user_name.strip()
                    
                rating = comment.css("span.rating::attr(title)").get()
                if rating:
                    item['rating'] = rating
                    
                comment_time = comment.css("span.comment-time::attr(title)").get()
                if comment_time:
                    item['comment_time'] = comment_time
                
                yield item
        
        # 翻页逻辑
        if current_page < self.max_pages:
            next_page_url = response.css("a.next::attr(href)").get()
            if next_page_url:
                next_page_url = response.urljoin(next_page_url)
                self.logger.info(f"找到下一页: {next_page_url}")
                yield scrapy.Request(
                    next_page_url,
                    cookies=self.custom_cookies,
                    callback=self.parse,
                    meta={
                        "movie_url": movie_url, 
                        "page": current_page + 1
                    }
                )
            else:
                self.logger.info(f"{movie_title} 没有更多页面了")
        else:
            self.logger.info(f"{movie_title} 已达到最大翻页数 {self.max_pages}")
    
    @classmethod
    def from_crawler(cls, crawler, *args, **kwargs):
        spider = super(DoubanCommentSpider, cls).from_crawler(crawler, *args, **kwargs)
        crawler.signals.connect(spider.spider_closed, signal=signals.spider_closed)
        return spider
    
    def spider_closed(self, spider):
        """爬虫关闭时输出统计信息"""
        self.logger.info("=" * 60)
        self.logger.info(f"总共抓取评论数: {self.comment_count}")
        self.logger.info("=" * 60)