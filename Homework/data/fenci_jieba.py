import jieba
import os

# 定义文件路径
input_file = 'data_final.txt'  # 你的原始文本文件
output_file = 'email_log.txt' # 分词后输出的文件

# 检查输入文件是否存在
if not os.path.exists(input_file):
    print(f"错误：找不到输入文件 {input_file}")
    exit(1)

# 读取原始文件，进行分词处理，然后写入新文件
with open(input_file, 'r', encoding='utf-8') as fin, \
     open(output_file, 'w', encoding='utf-8') as fout:
    for line in fin:
        # 对每一行进行分词，并用换行符连接
        seg_list = jieba.cut(line.strip())
        output_line = '\n'.join(seg_list)
        # 将处理后的行写入新文件，并换行
        fout.write(output_line + '\n')

print("文件分词完成！")