#!/usr/bin/env python3
"""Make web/: the same app as a standalone site (run build.py first).

Outside claude.ai the app uses the browser's own speech recognition
(Chrome, Edge), the device's voices and local storage. The AI tab
needs claude.ai. Host the web/ folder on any HTTPS site.
"""
import json, os, struct, zlib

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'web')
os.makedirs(OUT, exist_ok=True)

html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
head = ('<link rel="manifest" href="manifest.webmanifest">'
        '<link rel="icon" href="icon-192.png">'
        '<link rel="apple-touch-icon" href="icon-192.png">'
        '<meta name="theme-color" content="#1f6feb">')
sw = ("<script>if('serviceWorker' in navigator&&location.protocol==='https:')"
      "addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>")
assert '</head>' in html and '</body>' in html
html = html.replace('</head>', head + '</head>', 1).replace('</body>', sw + '</body>', 1)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(html)

json.dump({
    'name': 'Phản xạ nói tiếng Anh công sở',
    'short_name': 'Phản xạ nói',
    'lang': 'vi',
    'start_url': './',
    'scope': './',
    'display': 'standalone',
    'background_color': '#ffffff',
    'theme_color': '#1f6feb',
    'icons': [
        {'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
        {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'},
    ],
}, open(os.path.join(OUT, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# Network first, cached copy when offline.
open(os.path.join(OUT, 'sw.js'), 'w').write(
    "const C='px-v1';\n"
    "self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','index.html','manifest.webmanifest','icon-192.png'])))});\n"
    "self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));\n"
    "self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;\n"
    " e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(C).then(x=>x.put(e.request,c));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});\n")


def png(size, path):
    """Blue rounded square with a white speech bubble."""
    bg, fg = (31, 111, 235), (255, 255, 255)
    rows = []
    r = size * 0.18
    for y in range(size):
        row = bytearray([0])
        for x in range(size):
            # rounded corners (transparent outside)
            cx = min(max(x, r), size - 1 - r)
            cy = min(max(y, r), size - 1 - r)
            inside = (x - cx) ** 2 + (y - cy) ** 2 <= r * r
            px = (0, 0, 0, 0)
            if inside:
                px = bg + (255,)
                # bubble: ellipse plus a tail
                ex, ey = (x - size * 0.5) / (size * 0.30), (y - size * 0.46) / (size * 0.22)
                tail = size * 0.30 <= x <= size * 0.42 and size * 0.60 <= y <= size * 0.76 and (x - size * 0.30) >= (y - size * 0.60) * 0.75
                if ex * ex + ey * ey <= 1 or tail:
                    px = fg + (255,)
                    # three dots
                    for dx in (0.38, 0.5, 0.62):
                        if (x - size * dx) ** 2 + (y - size * 0.46) ** 2 <= (size * 0.04) ** 2:
                            px = bg + (255,)
            row += bytes(px)
        rows.append(bytes(row))
    raw = zlib.compress(b''.join(rows), 9)

    def chunk(t, d):
        return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    data = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 6, 0, 0, 0)) + chunk(b'IDAT', raw) + chunk(b'IEND', b'')
    open(path, 'wb').write(data)


for s in (192, 512):
    png(s, os.path.join(OUT, 'icon-%d.png' % s))
print('web/:', ', '.join(sorted(os.listdir(OUT))))
