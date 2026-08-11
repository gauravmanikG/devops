import http.server
import socketserver
import urllib.request
import sys

PORT = 8080
METRICS_URL = "http://localhost:1234/metrics"

class DashboardHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/metrics-proxy':
            try:
                # Fetch metrics from FlinkLite Prometheus exporter
                req = urllib.request.Request(METRICS_URL)
                with urllib.request.urlopen(req, timeout=2) as response:
                    content = response.read()
                self.send_response(200)
                self.send_header("Content-Type", "text/plain")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(content)
            except Exception as e:
                # Fallback or error
                self.send_response(502)
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(f"Error: {e}".encode())
        else:
            # Serve static files (index.html)
            super().do_GET()

# Prevent address already in use errors
socketserver.TCPServer.allow_reuse_address = True

print(f"Starting dashboard proxy server on port {PORT}...")
try:
    with socketserver.TCPServer(("", PORT), DashboardHandler) as httpd:
        print(f"Dashboard is live at http://localhost:{PORT}")
        httpd.serve_forever()
except KeyboardInterrupt:
    print("\nShutting down server.")
    sys.exit(0)
