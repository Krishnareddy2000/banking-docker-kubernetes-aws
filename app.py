from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b'{"status":"ok","service":"banking-app"}' if self.path == '/health' else b'Banking App - running on Kubernetes (AWS EKS)'
        self.send_response(200)
        self.send_header('Content-Type', 'application/json' if self.path == '/health' else 'text/plain')
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 8080), Handler).serve_forever()
