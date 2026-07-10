There is an Apache-style access log at `/app/access.log`. Parse it and write a JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these keys:
- `total_requests`: integer count of non-empty log lines
- `unique_ips`: integer count of distinct client IP addresses (first field of each line)
- `top_path`: string path that appears most often in the request line (e.g. `/index.html`)

Success criteria:
1. `/app/report.json` exists and is valid JSON.
2. `total_requests` equals the number of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IPs in the log.
4. `top_path` is the request path with the highest frequency (ties may use any of the tied paths).
