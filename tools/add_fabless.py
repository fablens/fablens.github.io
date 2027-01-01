"""팹리스 위클리 완성본을 공개용 머리말과 함께 fabless/NN.html로 넣는다.
팹리스 위클리 첫 화면(fabless/index.html)은 원고 저장소의 tools/build_home.py로 만든다.
새 호 알림(fabless/feed.xml)과 검색용 목록(sitemap.xml)도 함께 다시 만든다.
사용법: python3 tools/add_fabless.py 01 <완성본 html> "설명 한 줄"
"""
import sys, re, html, pathlib, datetime, json
nn, src, desc = sys.argv[1], pathlib.Path(sys.argv[2]), html.escape(sys.argv[3])
root = pathlib.Path(__file__).resolve().parent.parent
s = src.read_text(encoding="utf-8")
assert "noindex" not in s and "초안" not in s, "초안 표시가 남아 있습니다"
h1 = " ".join(re.sub(r"<[^>]+>", " ", re.search(r"<h1>(.*?)</h1>", s, re.S).group(1)).split())
url = f"https://fablens.github.io/fabless/{nn}.html"
day = re.search(r'<time datetime="(.*?)"', s).group(1)
ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": h1, "datePublished": day, "inLanguage": "ko", "mainEntityOfPage": url, "image": f"https://fablens.github.io/img/fabless-{nn}.png", "author": {"@type": "Person", "name": "이창원"}, "isPartOf": {"@type": "Periodical", "name": "팹리스 위클리"}}, ensure_ascii=False)
head = f'''<script type="application/ld+json">{ld}</script>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{h1} | 팹리스 위클리"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://fablens.github.io/img/fabless-{nn}.png"><meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="팹리스 위클리" href="/fabless/feed.xml">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-CJ2MYKK22Q"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","G-CJ2MYKK22Q")</script>
'''
mast = '반도체 주간지</p><div class="edition">'
assert s.count("</title>") == 1 and s.count(mast) == 1, "머리말 구조가 바뀌었습니다"
s = s.replace("</title>", "</title>\n" + head, 1)
s = s.replace(mast, '반도체 주간지 · <a href="/" style="color:inherit">반도체 위클리 홈</a></p><div class="edition">', 1)
foot = "</main>"
assert s.count(foot) == 1
s = s.replace(foot, '<p style="padding:0 max(5vw,16px) 40px;text-align:center"><a href="/fabless/">지난 호와 추적표</a> · <a href="/">반도체 위클리 홈으로</a></p>\n</main>', 1)
(root/f"fabless/{nn}.html").write_text(s, encoding="utf-8")

# 공개된 모든 호를 읽어 알림과 목록을 만든다.
base, items, urls = "https://fablens.github.io/", [], []
for f in sorted((root/"fabless").glob("[0-9]*.html"), reverse=True):
    t = f.read_text(encoding="utf-8")
    title = re.search(r'og:title" content="(.*?)"', t).group(1)
    d = re.search(r'name="description" content="(.*?)"', t).group(1)
    y, m, dd = map(int, re.search(r'issue-footer.*?(\d{4})\. (\d+)\. (\d+)\.', t, re.S).groups())
    day = datetime.datetime(y, m, dd, 7, tzinfo=datetime.timezone(datetime.timedelta(hours=9)))
    link = f"{base}fabless/{f.name}"
    items.append(f'<item><title>{title}</title><link>{link}</link><guid isPermaLink="true">{link}</guid><pubDate>{day:%a, %d %b %Y %H:%M:%S %z}</pubDate><description>{d}</description></item>')
    urls.append(f"<url><loc>{link}</loc></url>")
(root/"fabless/feed.xml").write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>팹리스 위클리</title><link>{base}fabless/</link><atom:link href="{base}fabless/feed.xml" rel="self" type="application/rss+xml"/><description>칩을 맡기는 쪽에서 읽는 반도체 주간지</description><language>ko</language>{"".join(items)}</channel></rss>
''', encoding="utf-8")
(root/"sitemap.xml").write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{base}</loc></url><url><loc>{base}fabless/</loc></url>{"".join(urls)}</urlset>
''', encoding="utf-8")
