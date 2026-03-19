"""
SportMatch – Static file server
Usage:  python server.py
        python server.py 8080   (custom port)
"""
import http.server
import socketserver
import sys
import os
import webbrowser
import threading

# Priority: explicit CLI port, then hosting platform PORT, then default 3000.
if len(sys.argv) > 1:
    PORT = int(sys.argv[1])
else:
    PORT = int(os.environ.get("PORT", 3000))

# Serve files from the folder where this script lives
os.chdir(os.path.dirname(os.path.abspath(__file__)))


class SportMatchHandler(http.server.SimpleHTTPRequestHandler):
    """Serve static files and add useful headers."""

    def end_headers(self):
        # Allow browser to cache assets for 1 hour
        self.send_header("Cache-Control", "public, max-age=3600")
        super().end_headers()

    def log_message(self, fmt, *args):
        # Cleaner console output
        print(f"  [{self.log_date_time_string()}]  {fmt % args}")


def open_browser():
    url = f"http://localhost:{PORT}"
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()


with socketserver.TCPServer(("", PORT), SportMatchHandler) as httpd:
    print()
    print("  ⚽  SportMatch Server Running")
    print("  ─────────────────────────────────────")
    print(f"  Local:   http://localhost:{PORT}")
    print()
    print("  Opening browser automatically...")
    print("  Press Ctrl+C to stop the server.")
    print()

    open_browser()

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n  Server stopped. Goodbye!\n")
