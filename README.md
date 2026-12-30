# 大数据实验

**哈尔滨工业大学（深圳） · HITSZ**　｜　Java · Hadoop · Python · Jupyter

从统计高频词到预测房价，四组练习分别处理文本、日志、表格和连续数值。想先看一个完整模型，可以打开 [California Housing 笔记本](Lab2/california/train.ipynb)，从均方误差的计算跟到树的递归划分。

## 实验导航

| 目录 | 任务 | 读代码时关注什么 |
| --- | --- | --- |
| [Lab1 / WordCount](Lab1/WordCount) | 高频词统计 | Mapper 按空格拆词，Reducer 收集词频并在清理阶段输出前 20 项 |
| [Lab1 / Score](Lab1/Score) | 分科统计 | 每行输入 `科目 分数`，按科目取最高分 |
| [Lab1 / raceData](Lab1/raceData) | 每日访问量 | 读取逗号分隔记录的第 5 列，去掉时分秒后聚合 |
| [Lab2 / California](Lab2/california/train.ipynb) | 回归树 | 寻找最优切分、限制树深、交叉验证和模型保存 |
| [Lab2 / Titanic](Lab2/Titanic/train.ipynb) | 二分类 | 处理缺失值、构造家庭特征、比较分类器并搜索参数 |
| [Homework](Homework) | 评论清洗与中文分词 | Scrapy 项目、JSON 清洗和 jieba 分词脚本 |
| [Project](Project/train.py) | House Prices 房价预测 | 处理缺失特征，融合多个回归器并生成提交文件 |

## 运行 MapReduce

可使用 `mvn -f Lab1/pom.xml package` 一次构建三个任务。也可以在已配置 Hadoop 的环境中，从仓库根目录编译一个任务。下面的 `input` 是已准备好的输入路径，`wordcount-out` 需要是一个尚不存在的输出目录。

```bash
mkdir -p build/classes
javac -encoding UTF-8 -cp "$(hadoop classpath)" -d build/classes Lab1/WordCount/*.java
jar cf build/wordcount.jar -C build/classes .
hadoop jar build/wordcount.jar WordCountDriver input wordcount-out
```

高频词排序发生在每个 Reducer 内部。要得到全局前 20 项，使用单个 Reducer。

## 运行 Python 实验

```bash
python -m pip install -r requirements.txt
python -m jupyter lab
```

- California 笔记本通过 `fetch_california_housing` 加载数据，首次使用需要联网或预先缓存。
- Titanic 笔记本从当前目录读取 `train.csv` 和 `test.csv`。把对应比赛数据放到 `Lab2/Titanic/`，按顺序执行单元格。
- 综合项目从 `Project/input/` 读取 House Prices 的 `train.csv`、`test.csv` 和 `sample_submission.csv`。进入 `Project` 后执行 `python train.py`，结果写入 `submission.csv`。脚本会按环境选用 XGBoost 和 LightGBM。
- 文本练习可从 [清洗脚本](Homework/data/process_json.py) 和 [分词脚本](Homework/data/fenci_jieba.py) 开始。请使用有权处理的本地语料。仓库不含登录状态、抓取结果和 Notebook 执行输出。
