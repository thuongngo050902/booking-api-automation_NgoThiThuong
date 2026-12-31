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
import java.util.concurrent.CompletableFuture;

/** Nơi duy nhất gửi request đi. Path, header và body do nơi gọi đưa vào. */
public final class ApiClient {

    private static final Duration TIMEOUT = Duration.ofSeconds(30);
    // Path có dấu / ở cuối bị redirect 308 nên phải cho phép đi theo.
    private static final HttpClient CLIENT = HttpClient.newBuilder()
            .followRedirects(HttpClient.Redirect.NORMAL)
            .connectTimeout(TIMEOUT)
            .build();
    // Đọc response dạng chữ, theo UTF-8 để không lỗi tiếng Việt.
    private static final HttpResponse.BodyHandler<String> AS_TEXT =
            HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8);

    private ApiClient() {
    }

    /** Gửi một request. Không có body thì truyền null. */
    public static ApiResponse send(String method, String path, Map<String, String> headers, String body) {
        try {
            HttpResponse<String> response = CLIENT.send(build(method, path, headers, body), AS_TEXT);
            return toApiResponse(method, path, response);
        } catch (IOException e) {
            throw new IllegalStateException("Không gọi được " + method + " " + path + ": " + e, e);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException("Bị dừng khi đang gọi " + method + " " + path, e);
        }
    }

    /** Gửi mà không chờ response, để gửi được nhiều request cùng lúc. */
    public static CompletableFuture<ApiResponse> sendAsync(
            String method, String path, Map<String, String> headers, String body) {
        return CLIENT.sendAsync(build(method, path, headers, body), AS_TEXT)
                .thenApply(response -> toApiResponse(method, path, response));
    }

    /** Ghép path, header và body thành một request. */
    private static HttpRequest build(String method, String path, Map<String, String> headers, String body) {
        HttpRequest.Builder request = HttpRequest.newBuilder(URI.create(TestConfig.baseUrl() + path))
                .timeout(TIMEOUT)
                .header("Accept", "application/json");
        headers.forEach(request::header);
        request.method(method, body == null
                ? HttpRequest.BodyPublishers.noBody()
                : HttpRequest.BodyPublishers.ofString(body, StandardCharsets.UTF_8));
        return request.build();
    }

    /** Giữ lại những phần của response mà bộ test cần. */
    private static ApiResponse toApiResponse(String method, String path, HttpResponse<String> response) {
        return new ApiResponse(method + " " + path, response.statusCode(), response.headers(), response.body());
    }
}
