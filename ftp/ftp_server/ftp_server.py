from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer

class CustomHandler(FTPHandler):

    def ftp_PWD(self, line):
        cwd = self.fs.cwd
        self.respond(f'257 "{cwd}" Welcome Mr. Client. You are currently inside Feechi\'s directory.')


authorizer = DummyAuthorizer()

# username, password, folder access
authorizer.add_user("feechi", "54321", ".", perm="elradfmw")

# FTP request handler
handler = CustomHandler
handler.authorizer = authorizer

#response for if client asks for welcome message
handler.banner = "Hello Mr. Client and Welcome to Feechi's FTP server. How may I help you today?"

server = FTPServer(("127.0.0.1", 2121), handler)

print("FTP server running on port 2121...")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer shutting down...")
    server.close_all()