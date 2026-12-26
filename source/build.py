import re,base64
wasm=base64.b64encode(open('/home/claude/sf/node_modules/stockfish/bin/stockfish-19-lite-single.wasm','rb').read()).decode()
L='/home/claude/lib/node_modules/'
r=lambda p:open(L+p,encoding='utf8').read()
s=open('src.html',encoding='utf8').read()
css=r('chessground/assets/chessground.cburnett.css').replace('.cg-wrap piece.','#board .pc.')
css+=''.join('\n.fg.%s{-webkit-mask:%s center/contain no-repeat;mask:%s center/contain no-repeat}'%(n,u,u) for n,u in re.findall(r'\.pc\.(\w+)\.black\s*\{\s*background-image:\s*(url\([^)]*\))',css))
assert css.count('.fg.')==6
e=open('/home/claude/sf/node_modules/stockfish/bin/stockfish-19-lite-single.js',encoding='utf8').read(); c=r('chess.js/chess.js')
assert '</script' not in (e+c).lower() and '<!--' not in e+c
for k,v in (('/*WASM*/',wasm),('/*PIECES*/',css),('/*ENGINE*/',e),('/*CHESSJS*/',c)): assert k in s; s=s.replace(k,v)
open('My chess games.html','w',encoding='utf8').write(s); print(len(s))
