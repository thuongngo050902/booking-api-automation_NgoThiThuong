package booking.api;

import booking.support.TestConfig;

import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.Map;

/** Nơi duy nhất gửi request đi. Đường dẫn, header và body do nơi gọi đưa vào. */
public final class ApiClient {

    private static final Duration TIMEOUT = Duration.ofSeconds(30);
    // Đường dẫn có dấu / ở cuối bị chuyển hướng 308 nên phải cho phép đi theo.
    private static final HttpClient CLIENT = HttpClient.newBuilder()
            .followRedirects(HttpClient.Redirect.NORMAL)
            .connectTimeout(TIMEOUT)
            .build();

    private ApiClient() {
    }

    /** Gửi một request. Không có body thì truyền null. */
    public static ApiResponse send(String method, String path, Map<String, String> headers, String body) {
        HttpRequest.Builder request = HttpRequest.newBuilder(URI.create(TestConfig.baseUrl() + path))
                .timeout(TIMEOUT)
                .header("Accept", "application/json");
        headers.forEach(request::header);
        request.method(method, body == null
                ? HttpRequest.BodyPublishers.noBody()
                : HttpRequest.BodyPublishers.ofString(body, StandardCharsets.UTF_8));
        try {
            HttpResponse<String> response =
                    CLIENT.send(request.build(), HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            return new ApiResponse(method + " " + path, response.statusCode(), response.headers(), response.body());
        } catch (IOException e) {
            throw new IllegalStateException("Không gọi được " + method + " " + path + ": " + e, e);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException("Bị dừng khi đang gọi " + method + " " + path, e);
        }
    }
}
