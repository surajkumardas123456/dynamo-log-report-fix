Analyze the Apache-style access log file located at `/app/access.log` and generate a JSON summary report. Save this report to `/app/report.json`.

The JSON output file must contain exactly three keys with the following exact names and data types:
1. `total_requests` (integer): The total number of request lines in the log file (excluding empty lines).
2. `unique_ips` (integer): The total number of unique client IP addresses found in the log file.
3. `top_path` (string): The request path (e.g. `/index.html`) that has the highest number of requests in the log file.

Success Criteria:
1. The JSON file is successfully created and saved at `/app/report.json`.
2. The key `total_requests` correctly reflects the total request count.
3. The key `unique_ips` correctly reflects the total unique IP count.
4. The key `top_path` correctly identifies the most frequent path.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.