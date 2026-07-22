There is an Apache-style access log at /app/access.log. Parse it and write a summary
report to /app/report.json.

The report must be a single JSON object with exactly these three keys:

- `total_requests` (integer) — the number of request lines in the log
- `unique_ips` (integer) — the number of distinct client IP addresses, where the client
  IP is the first whitespace-delimited field on a line
- `top_path` (string) — the most frequently requested path, taken from the quoted
  request field and including its leading slash

Blank lines are not requests and should not be counted.

Success criteria:

1. /app/report.json exists and contains valid JSON.
2. The top-level JSON value is an object whose keys are exactly `total_requests`,
   `unique_ips` and `top_path`.
3. `total_requests` is an integer equal to the number of request lines in
   /app/access.log.
4. `unique_ips` is an integer equal to the number of distinct client IP addresses in
   /app/access.log.
5. `top_path` is a string equal to the most frequently requested path in
   /app/access.log.
