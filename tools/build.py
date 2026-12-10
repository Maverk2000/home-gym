"""Arma index.html para GitHub Pages a partir del archivo de la app (el mismo que se publica en Claude).
Uso: python3 tools/build.py RUTA/AL/index.html-de-la-app
Agrega el manifiesto, los íconos y el registro del modo sin internet."""
import sys,re
src=open(sys.argv[1],encoding='utf-8').read()
head='''<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#d4241c">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Home Gym">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="icon" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
'''
reg='''<script>if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost'))addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));</script>
'''
assert '</title>' in src and '</body>' in src
src=src.replace('</title>','</title>\n'+head,1)
i=src.rindex('</body>');src=src[:i]+reg+src[i:]
open('index.html','w',encoding='utf-8').write(src)
print('index.html listo',len(src))
