"""
Banking Transaction & Fraud Analytics System - Dedicated UI Web Server
Serves the SentinelBank AI Cyber-Fintech UI on port 3000 / 8000.
"""

import os
import sys
import webbrowser
import http.server
import socketserver

if hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PORT = 3000

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def log_message(self, format, *args):
        try:
            sys.stderr.write(f"[SentinelBank UI] {self.address_string()} - {format%args}\n")
        except Exception:
            pass


def start_server():
    os.chdir(BASE_DIR)
    socketserver.TCPServer.allow_reuse_address = True
    
    # Try port 3000, fallback to 8080 or 8000 if occupied
    global PORT
    httpd = None
    for p in [3000, 5000, 8080, 8000]:
        try:
            httpd = socketserver.TCPServer(("", p), Handler)
            PORT = p
            break
        except OSError:
            continue
            
    print("=" * 60)
    print(">> SENTINELBANK AI -- TRANSACTION & FRAUD INTELLIGENCE PORTAL")
    print("=" * 60)
    print(f"  * Web UI URL : http://localhost:{PORT}")
    print(f"  * Root File   : {os.path.join(BASE_DIR, 'index.html')}")
    print("=" * 60)
    print("Press Ctrl+C to stop the server.")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping web server...")
        httpd.server_close()


if __name__ == "__main__":
    start_server()
