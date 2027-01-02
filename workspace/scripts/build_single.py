"""Generate a standalone offline HTML build with hashed inline CSP."""
import base64,hashlib,pathlib,re,sys
root=pathlib.Path(__file__).resolve().parents[1]
def sha(s): return "'sha256-"+base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()+"'"
html=(root/"index.html").read_text()
# The standalone edition must not import network identity code.
html=re.sub(r'<script src="src/account[.]js[^"]*"></script>', '', html)
html=re.sub(r"script-src 'self' [^;]*;", "script-src 'self';",html)
html=re.sub(r"connect-src 'self' [^;]*; frame-src [^;]*;", "connect-src 'none';",html)
css=(root/"src/style.css").read_text()+"\n"+(root/"assets/interface-font.css").read_text()
scripts=[(root/"src/core.js").read_text(),(root/"src/article-sample.js").read_text(),(root/"src/article.js").read_text(),(root/"src/article-ui.js").read_text(),(root/"src/app.js").read_text()]
html=html.replace('script-src \'self\'; style-src \'self\'', 'script-src '+' '.join(sha(s) for s in scripts)+'; style-src '+sha(css))
html=html.replace("connect-src 'self'","connect-src 'none'")
html=re.sub(r'<link rel="stylesheet" href="src/style\.css(?:\?[^"]*)?">',lambda _: '<style>'+css+'</style>',html)
html=re.sub(r'<link rel="stylesheet" href="assets/interface-font\.css(?:\?[^"]*)?">', "", html)
for name,source in zip(['core','article-sample','article','article-ui','app'],scripts):
    if re.search(r'</script',source,re.I): raise ValueError('Unsafe inline script delimiter')
    html=re.sub(r'<script src="src/'+name+r'\.js(?:\?[^"]*)?"></script>',lambda _: '<script>'+source+'</script>',html)
out=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else root/"OpenThematic.html"
out.write_text(html,encoding="utf-8")
print(out)
