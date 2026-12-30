import java.io.IOException;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.LongWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Mapper;

public class raceDataMapper extends Mapper<LongWritable, Text, Text, IntWritable> {
    Text k = new Text();
    IntWritable v = new IntWritable(1);
    @Override
    protected void map(LongWritable key, Text value, Context context) throws IOException, InterruptedException {
        // 1 获取一行
        String line = value.toString();
        // 2 切割
        String[] parts = line.split(",");


        // 3 解析访问日期（第5列，索引为4）
        if (parts.length >= 5) {
            String date = parts[4];


            // 4 只保留日期部分（假设原始格式为 yyyy-MM-dd HH:mm:ss 或类似格式）
            // 提取日期部分，只保留年月日
            if (date.contains(" ")) {
                date = date.split(" ")[0];  // 只取空格前的日期部分
            }


            // 5 输出
            k.set(date);
            context.write(k, v);
        }
    }
}