import java.io.IOException;
import java.util.*;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Reducer;

public class WordCountReducer extends Reducer<Text, IntWritable, Text, IntWritable> {
    // 用于存储所有单词及其累计频次的映射表
    private Map<String, Integer> wordCountMap = new HashMap<>();
    int sum;
    IntWritable v = new IntWritable();
    @Override
    protected void reduce(Text key, Iterable<IntWritable> values, Context context)
            throws IOException, InterruptedException {
        // 累加当前单词的频次
        sum = 0;
        for (IntWritable count : values) {
            sum += count.get();
        }
        // 将单词和总频次存入Map（使用key.toString()避免Hadoop Text对象重用问题）
        wordCountMap.put(key.toString(), sum);
    }
    @Override
    protected void cleanup(Context context) throws IOException, InterruptedException {
        // 1. 将Map的条目转换为List以便排序
        List<Map.Entry<String, Integer>> entries = new ArrayList<>(wordCountMap.entrySet());


        // 2. 按频次降序排序（从高到低）
        Collections.sort(entries, new Comparator<Map.Entry<String, Integer>>() {
            @Override
            public int compare(Map.Entry<String, Integer> entry1, Map.Entry<String, Integer> entry2) {
                return entry2.getValue().compareTo(entry1.getValue()); // 降序
            }
        });

        // 3. 输出前20个高频词
        int topN = Math.min(20, entries.size()); // 防止不足20个时越界
        for (int i = 0; i < topN; i++) {
            Map.Entry<String, Integer> entry = entries.get(i);
            context.write(new Text(entry.getKey()), new IntWritable(entry.getValue()));
        }
    }
}