import http.server
import ssl


# 1. Create a custom handler to send the message
class SayHello(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Send a 200 OK HTTP response header
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()

        # Write the text response (must be encoded to bytes)
        self.wfile.write(b"Hello Secure World")


# Define host and port (4443 avoids needing 'sudo' root access)
http_server = http.server.HTTPServer(('localhost', 443), SayHello)

# Configure the SSL connection using your mkcert files
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="localhost.pem", keyfile="localhost-key.pem")

# Secure the server socket
http_server.socket = context.wrap_socket(http_server.socket, server_side=True)

print("Serving secure HTTPS on https://localhost:4443")
http_server.serve_forever()


