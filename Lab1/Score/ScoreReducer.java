import java.io.IOException;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Reducer;
public class ScoreReducer extends Reducer<
        Text, IntWritable, Text, IntWritable> {
    int max;
    IntWritable v = new IntWritable();
    @Override
    protected void reduce(Text key, Iterable<IntWritable> values, Context context) throws
            IOException, InterruptedException {
// 1 找到最大值
        max = Integer.MIN_VALUE;
        for (IntWritable count : values) {
            if (count.get() > max) {
                max = count.get();
            }
        }
// 2 输出
        v.set(max);
        context.write(key, v);
    }
}
