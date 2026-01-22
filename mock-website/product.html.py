# mock-website.py
import http.server
import socketserver
import webbrowser
import threading

PORT = 8000  # You can choose any port number
Handler = http.server.SimpleHTTPRequestHandler

# Function to start the server
def start_server():
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Serving at http://localhost:{PORT}")
        httpd.serve_forever()

# Start the server in a separate thread
threading.Thread(target=start_server, daemon=True).start()

# Open the website in the default browser
webbrowser.open(f"http://localhost:{PORT}")

# Keep the script running
input("Press Enter to stop the server...\n")
