"""팹리스 위클리 완성본을 공개용 머리말과 함께 fabless/NN.html로 넣는다.
사용법: python3 tools/add_fabless.py 01 <완성본 html> "설명 한 줄"
"""
import sys, re, html, pathlib
nn, src, desc = sys.argv[1], pathlib.Path(sys.argv[2]), html.escape(sys.argv[3])
root = pathlib.Path(__file__).resolve().parent.parent
s = src.read_text(encoding="utf-8")
assert "noindex" not in s and "초안" not in s, "초안 표시가 남아 있습니다"
h1 = " ".join(re.sub(r"<[^>]+>", " ", re.search(r"<h1>(.*?)</h1>", s, re.S).group(1)).split())
url = f"https://fablens.github.io/fabless/{nn}.html"
head = f'''<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{h1} | 팹리스 위클리"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://fablens.github.io/img/fabless-{nn}.png"><meta name="twitter:card" content="summary_large_image">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-CJ2MYKK22Q"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","G-CJ2MYKK22Q")</script>
'''
mast = '반도체 주간지</p><div class="edition">'
assert s.count("</title>") == 1 and s.count(mast) == 1, "머리말 구조가 바뀌었습니다"
s = s.replace("</title>", "</title>\n" + head, 1)
s = s.replace(mast, '반도체 주간지 · <a href="/" style="color:inherit">반도체 위클리 홈</a></p><div class="edition">', 1)
foot = "</main>"
assert s.count(foot) == 1
s = s.replace(foot, '<p style="padding:0 max(5vw,16px) 40px;text-align:center"><a href="/">반도체 위클리 홈으로</a></p>\n</main>', 1)
(root/f"fabless/{nn}.html").write_text(s, encoding="utf-8")
(root/"fabless/index.html").write_text(f'<!DOCTYPE html><html lang="ko"><meta charset="utf-8"><title>팹리스 위클리</title><meta http-equiv="refresh" content="0;url={nn}.html"><link rel="canonical" href="{url}"><a href="{nn}.html">팹리스 위클리 최신 호 읽기</a></html>\n', encoding="utf-8")
