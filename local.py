# MIT License
#
# Copyright (c) 2026 Swift Cargo Service B.V.
#
# Permission is hereby granted, free of charge, to any person
# obtaining a copy of this software and associated documentation
# files (the "Software"), to deal in the Software without
# restriction, including without limitation the rights to use,
# copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the
# Software is furnished to do so, subject to the following
# conditions:
#
# The above copyright notice and this permission notice shall be
# included in all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES
# OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
# NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT
# HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
# WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
# FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
# OTHER DEALINGS IN THE SOFTWARE.
"""Optional local launcher, Python 3.8+, no third-party packages."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import webbrowser
from pathlib import Path
PAGE=Path(__file__).with_name('Reviplyx.html').read_bytes()
class Local(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path!='/' or self.headers.get('Host')!='127.0.0.1:'+str(self.server.server_port):
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Content-Length',str(len(PAGE)))
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.end_headers()
        self.wfile.write(PAGE)
if __name__=='__main__':
    with ThreadingHTTPServer(('127.0.0.1',0),Local) as srv:
        url='http://127.0.0.1:%s/' % srv.server_port
        print(url,'   Press Ctrl+C to stop.')
        webbrowser.open(url)
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass
