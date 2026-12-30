import java.io.IOException;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Reducer;

public class raceDataReducer extends Reducer<Text, IntWritable, Text, IntWritable> {
    int count;
    IntWritable v = new IntWritable();
    @Override
    protected void reduce(Text key, Iterable<IntWritable> values, Context context) throws
            IOException, InterruptedException {
        // 1 统计访问次数
        count = 0;
        for (IntWritable value : values) {
            count += value.get();
        }


        // 2 输出日期和访问次数
        v.set(count);
        context.write(key, v);
    }
}