import java.io.IOException;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.LongWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Mapper;

public class ScoreMapper extends Mapper<LongWritable, Text, Text, IntWritable> {
    Text k = new Text();
    IntWritable v = new IntWritable();
    @Override
    protected void map(LongWritable key, Text value, Context context) throws IOException, InterruptedException {
        // 1 获取一行
        String line = value.toString();
        // 2 切割
        String[] parts = line.split(" ");


        // 3 解析科目和分数
        if (parts.length == 2) {
            String subject = parts[0];
            int score = Integer.parseInt(parts[1]);


            // 4 输出
            k.set(subject);
            v.set(score);
            context.write(k, v);
        }
    }
}