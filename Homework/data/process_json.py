import os
import json

def clean_text(text):
    """清理文本内容"""
    if not isinstance(text, str):
        return ""
    # 去除首尾空格
    text = text.strip()
    # 将换行符和制表符替换为空格
    text = text.replace('\n', ' ').replace('\t', ' ')
    # 去除多余的空格
    while '  ' in text:
        text = text.replace('  ', ' ')
    return text

def process_json_file(file_path):
    """处理单个JSON文件"""
    contents = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            # 尝试读取整个文件作为JSON
            try:
                data = json.load(f)
                # 如果是列表格式
                if isinstance(data, list):
                    for item in data:
                        if isinstance(item, dict) and 'content' in item:
                            content = clean_text(item['content'])
                            if content:
                                contents.append(content)
                # 如果是字典格式
                elif isinstance(data, dict) and 'content' in data:
                    content = clean_text(data['content'])
                    if content:
                        contents.append(content)
            except json.JSONDecodeError:
                # 如果整个文件不是有效的JSON，尝试逐行读取
                f.seek(0)
                for line in f:
                    line = line.strip()
                    if line:
                        try:
                            item = json.loads(line)
                            if isinstance(item, dict) and 'content' in item:
                                content = clean_text(item['content'])
                                if content:
                                    contents.append(content)
                        except json.JSONDecodeError:
                            continue
    except Exception as e:
        print(f"处理文件 {file_path} 时出错: {e}")
    
    return contents

def main():
    # 当前目录
    data_dir = '.'
    output_file = os.path.join(data_dir, 'data_final.txt')
    
    # 存储所有内容
    all_contents = []
    
    # 遍历所有子目录中的JSON文件
    for root, dirs, files in os.walk(data_dir):
        # 跳过当前目录本身（避免处理输出文件）
        if root == data_dir:
            continue
            
        for file in files:
            if file.endswith('.json'):
                file_path = os.path.join(root, file)
                print(f"正在处理: {file_path}")
                contents = process_json_file(file_path)
                all_contents.extend(contents)
    
    # 将所有内容用空格连接并写入文件
    final_text = ' '.join(all_contents)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(final_text)
    
    print(f"处理完成，共处理了 {len(all_contents)} 条评论")
    print(f"输出文件: {output_file}")

if __name__ == "__main__":
    main()