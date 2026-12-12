#!/usr/bin/env python3
"""Build the offline, single-file Tender Builder.

Reads ../index.html, downloads the exact library versions from the npm registry
and the two Google fonts, and writes Tender-Builder.html with everything inside,
so it opens by double-click with no internet.

    python3 offline/build.py
"""
import base64, io, json, os, re, sys, tarfile, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'index.html')
OUT = os.path.join(HERE, 'Tender-Builder.html')

# key in the app's CDN map -> (npm package, version, file inside the package)
LIBS = {
    'purify':  ('dompurify', '3.5.0', 'dist/purify.min.js'),
    'mammoth': ('mammoth', '1.8.0', 'mammoth.browser.min.js'),
    'pdf':     ('pdfjs-dist', '3.11.174', 'build/pdf.min.js'),
    'pdfw':    ('pdfjs-dist', '3.11.174', 'build/pdf.worker.min.js'),
    'docx':    ('docx', '8.5.0', 'build/index.umd.js'),
    'pdfmake': ('pdfmake', '0.2.10', 'build/pdfmake.min.js'),
    'vfs':     ('pdfmake', '0.2.10', 'build/vfs_fonts.js'),
    'h2p':     ('html-to-pdfmake', '2.5.20', 'browser.js'),
}
FONTS_CSS = ('https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;700'
             '&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

_tars = {}
def lib_file(pkg, ver, path):
    if (pkg, ver) not in _tars:
        name = pkg.split('/')[-1]
        data = get(f'https://registry.npmjs.org/{pkg}/-/{name}-{ver}.tgz')
        _tars[(pkg, ver)] = tarfile.open(fileobj=io.BytesIO(data), mode='r:gz')
    return _tars[(pkg, ver)].extractfile('package/' + path).read()

def fonts_css():
    css = get(FONTS_CSS).decode()
    keep = []
    for comment, block in re.findall(r'/\* ([\w-]+) \*/\s*(@font-face\s*\{[^}]*\})', css):
        if comment not in ('latin', 'latin-ext'):
            continue
        url = re.search(r'url\((https://[^)]+)\)', block).group(1)
        b64 = base64.b64encode(get(url)).decode()
        keep.append(block.replace(url, 'data:font/woff2;base64,' + b64))
    return '\n'.join(keep)

def sub1(pattern, repl, s):
    n = len(re.findall(pattern, s, flags=re.S))
    if n != 1:
        sys.exit(f'build: expected one match for {pattern!r}, found {n}')
    return re.sub(pattern, lambda m: repl, s, flags=re.S)

def main():
    s = open(SRC, encoding='utf-8').read()
    s = sub1(r'<meta name="claude:search"[^>]*>\n', '', s)
    s = sub1(r'<link rel="preconnect"[^>]*>\n<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>',
             '<style>\n' + fonts_css() + '\n</style>', s)
    s = sub1(r'const CDN=\{.*?\n\};', 'const CDN={' + ','.join(f"{k}:'{k}'" for k in LIBS) + '};', s)
    s = sub1(r'function loadScript\(u\)\{.*?\n',
             "function loadScript(u){return loaded[u]||(loaded[u]=new Promise((res,rej)=>{try{"
             "const b=atob(document.getElementById('lib-'+u).textContent.trim()),a=new Uint8Array(b.length);"
             "for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);"
             "const s=document.createElement('script');s.textContent=new TextDecoder().decode(a);"
             "document.head.appendChild(s);res()}catch(e){delete loaded[u];rej(new Error('A helper part of the app could not start. Reopen the file and try again.'))}}))}\n", s)
    s = sub1(r'<script>\n\{\n', '<script>window.TB_OFFLINE=true;</script>\n<script>\n{\n', s)
    blobs = ''.join(
        f'<script type="text/plain" id="lib-{k}">\n{base64.b64encode(lib_file(*v)).decode()}\n</script>\n'
        for k, v in LIBS.items())
    s = sub1(r'</body>', blobs + '</body>', s)
    if re.search(r'https://(cdn\.jsdelivr|fonts\.g)', s):
        sys.exit('build: an online URL is still in the page')
    open(OUT, 'w', encoding='utf-8').write(s)
    print(f'wrote {OUT} ({len(s)/1e6:.1f} MB)')

if __name__ == '__main__':
    main()
