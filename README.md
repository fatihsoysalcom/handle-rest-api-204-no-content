# Handle REST API 204 No Content

This example demonstrates how to make a PUT request to update custom fields of an asset using a REST API and specifically handles the HTTP 204 "No Content" response. It illustrates that a 204 status code signifies a successful operation despite the absence of a response body, which is common for update actions. The script uses Python's standard library for HTTP requests.

## Language

`python`

## How to Run

1. Save the code as `main.py`.
2. Run from your terminal: `python main.py`
3. Optionally, set the `ASSET_API_BASE_URL` environment variable to a real API endpoint that returns 204 for PUT requests to observe the specific handling.

## Original Article

This example accompanies the Turkish article: [Assets Özel Alanlarını REST API ile Güncellemek: HTTP 204 Yanıtının Sırrı](https://fatihsoysal.com/blog/assets-ozel-alanlarini-rest-api-ile-guncellemek-http-204-yanitinin-sirri/).

## License

MIT — see [LICENSE](LICENSE).
