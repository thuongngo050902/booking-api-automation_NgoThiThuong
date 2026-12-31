package booking.support;

import org.assertj.core.api.SoftAssertions;

import java.util.Arrays;
import java.util.List;
import java.util.function.Consumer;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

/** Chạy các phép kiểm tra rồi báo mọi chỗ sai cùng lúc, bằng câu dễ đọc trong report. */
public final class Checks {

    private Checks() {
    }

    /** Mỗi phép kiểm tra tự ghi câu báo lỗi dạng "Đúng ra… Thực tế…". */
    public static void run(Consumer<SoftAssertions> checks) {
        SoftAssertions softly = new SoftAssertions();
        checks.accept(softly);
        // AssertJ tự nối vị trí dòng code vào cuối câu báo lỗi, phần này bỏ đi cho dễ đọc.
        List<String> errors = softly.assertionErrorsCollected().stream()
                .map(error -> error.getMessage().replaceAll("\\s+at \\S+\\(\\w+\\.java:\\d+\\)\\s*$", ""))
                .toList();
        if (!errors.isEmpty()) {
            throw new CheckFailed(errors);
        }
    }

    /** Lỗi khi kết quả khác mong đợi. Report chỉ hiện câu báo lỗi và dòng code của bộ test. */
    private static final class CheckFailed extends AssertionError {

        CheckFailed(List<String> errors) {
            super(errors.size() == 1 ? errors.get(0) : numbered(errors));
            setStackTrace(Arrays.stream(getStackTrace())
                    .filter(line -> line.getClassName().startsWith("booking.steps."))
                    .toArray(StackTraceElement[]::new));
        }

        /** Không in tên class Java ở đầu câu báo lỗi. */
        @Override
        public String toString() {
            return getMessage();
        }

        /** Có nhiều chỗ sai thì đánh số từng chỗ. */
        private static String numbered(List<String> errors) {
            return IntStream.range(0, errors.size())
                    .mapToObj(i -> (i + 1) + ") " + errors.get(i))
                    .collect(Collectors.joining("\n"));
        }
    }
}
