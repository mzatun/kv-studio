#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kv-studio 构建脚本。

读 manifest.json → 生成门户 index.html 与每个专题的 topics/<slug>/index.html。
新增一个专题只需：建 topics/<slug>/ 目录、放文件、在 manifest.json 加一条，然后跑一次本脚本。

用法：
    python build.py
"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
MANIFEST = os.path.join(ROOT, "manifest.json")

FORM_COLOR = {
    "ANI": "#0e7d99",
    "LEC": "#b3243f",
    "INK": "#475569",
    "DIA": "#c2760a",
    "GRAPH": "#5b46b8",
    "STEP": "#15803d",
    "ELI5": "#b45309",
    "CARD": "#7c3aed",
}

CSS = """
:root{
  --bg:#f5f6fa; --card:#ffffff; --ink:#111827; --ink2:#3f4d5f; --ink3:#7b8a9d;
  --line:#e4e8f0; --violet:#5b46b8; --violet-soft:#f3f1ff; --violet-line:#c7bdf7;
  --shadow:0 1px 2px rgba(17,24,39,.05),0 10px 26px rgba(17,24,39,.07);
  --radius:14px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-size:15.5px;line-height:1.8;
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;
  -webkit-font-smoothing:antialiased}
a{color:inherit}
.hero{background:linear-gradient(135deg,#141033 0%,#33265f 44%,#5b46b8 100%);color:#fff;
  padding:58px 0 46px;margin-bottom:26px;position:relative;overflow:hidden}
.hero::after{content:"";position:absolute;right:-80px;top:-70px;width:400px;height:400px;border-radius:50%;
  background:radial-gradient(circle,rgba(255,255,255,.18),rgba(255,255,255,0) 66%)}
.wrap{max-width:1080px;margin:0 auto;padding:0 26px;position:relative}
.kicker{display:inline-block;font-size:12px;letter-spacing:1.2px;font-weight:600;background:rgba(255,255,255,.16);
  border:1px solid rgba(255,255,255,.3);padding:4px 12px;border-radius:99px;margin-bottom:16px}
.hero h1{font-size:32px;line-height:1.3;margin:0 0 12px;font-weight:800;letter-spacing:-.3px}
.hero p{margin:0;color:rgba(255,255,255,.93);font-size:14.6px;max-width:840px}
.hero-meta{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.hero-meta span{font-size:12.5px;background:rgba(255,255,255,.13);border:1px solid rgba(255,255,255,.24);
  padding:5px 12px;border-radius:8px}
section{margin-top:46px;scroll-margin-top:20px}
.sec-h{display:flex;align-items:flex-start;gap:14px;margin-bottom:18px}
.sec-num{flex:0 0 auto;width:44px;height:44px;border-radius:12px;display:flex;align-items:center;
  justify-content:center;font-size:19px;background:#141033;color:#fff;font-weight:800}
.s2 .sec-num{background:var(--violet)} .s3 .sec-num{background:#0e7d99}
.s4 .sec-num{background:#c2760a} .s5 .sec-num{background:#15803d}
.sec-h h2{margin:0;font-size:22px;font-weight:800;letter-spacing:-.2px;line-height:1.34}
.sec-h .sub{margin:2px 0 0;font-size:13.5px;color:var(--ink3)}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  padding:22px 24px;box-shadow:var(--shadow)}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.form-card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px}
.form-card .row{display:flex;align-items:center;gap:10px;margin-bottom:6px}
.code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11.5px;font-weight:700;
  color:#fff;padding:2px 7px;border-radius:6px;letter-spacing:.4px}
.form-card b{font-size:15px}
.form-card p{margin:0;font-size:13.4px;color:var(--ink2);line-height:1.72}
.topic{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  padding:20px 22px;box-shadow:var(--shadow);display:flex;flex-direction:column;gap:10px}
.topic h3{margin:0;font-size:18px;font-weight:800;letter-spacing:-.1px}
.topic h3 a{text-decoration:none}
.topic h3 a:hover{color:var(--violet)}
.topic .judge{margin:0;font-size:13.6px;color:var(--ink2);line-height:1.75}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:2px}
.tag{font-size:11.5px;padding:2px 8px;border-radius:99px;background:var(--violet-soft);
  border:1px solid var(--violet-line);color:#43318f;font-weight:600}
.topic .foot{margin-top:auto;display:flex;align-items:center;justify-content:space-between;
  gap:10px;padding-top:10px;border-top:1px dashed var(--line);font-size:12.6px;color:var(--ink3)}
.open{display:inline-flex;align-items:center;gap:6px;text-decoration:none;font-weight:700;font-size:13px;
  color:#fff;background:var(--violet);padding:7px 14px;border-radius:8px}
.open:hover{background:#4a37a0}
.filters{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:18px}
.filters .lbl{font-size:12.5px;color:var(--ink3);margin-right:2px}
.chip{font-size:12.6px;padding:5px 12px;border-radius:99px;border:1px solid var(--line);
  background:#fff;color:var(--ink2);cursor:pointer;user-select:none}
.chip.on{background:#141033;border-color:#141033;color:#fff;font-weight:600}
.why{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}
.why div{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px}
.why b{display:block;font-size:14.5px;margin-bottom:6px}
.why p{margin:0;font-size:13.4px;color:var(--ink2);line-height:1.75}
.steps{counter-reset:s;margin:0;padding:0;list-style:none}
.steps li{counter-increment:s;position:relative;padding-left:34px;margin-bottom:12px;font-size:14px;color:var(--ink2)}
.steps li::before{content:counter(s);position:absolute;left:0;top:3px;width:22px;height:22px;border-radius:7px;
  background:var(--violet-soft);border:1px solid var(--violet-line);color:#43318f;font-size:12px;font-weight:700;
  display:flex;align-items:center;justify-content:center}
code.k{background:#f1f3f9;border:1px solid var(--line);border-radius:5px;padding:1px 6px;
  font-family:ui-monospace,Menlo,monospace;font-size:12.8px}
footer{margin:52px 0 40px;font-size:13px;color:var(--ink3)}
footer .sister{display:flex;flex-wrap:wrap;gap:10px;margin-top:10px}
footer .sister a{font-size:12.8px;text-decoration:none;background:#fff;border:1px solid var(--line);
  padding:6px 12px;border-radius:99px;color:var(--ink2)}
.crumb{font-size:13px;color:var(--ink3);margin:26px 0 10px}
.crumb a{text-decoration:none;color:var(--violet)}
.topic-head{background:linear-gradient(135deg,#191340 0%,#33265f 52%,#5b46b8 100%);color:#fff;
  border-radius:16px;padding:30px 32px;box-shadow:var(--shadow)}
.topic-head h1{margin:0 0 10px;font-size:27px;font-weight:800;letter-spacing:-.2px}
.topic-head .judge{margin:0;font-size:14.2px;color:rgba(255,255,255,.93);max-width:900px}
.topic-head .meta{display:flex;flex-wrap:wrap;gap:9px;margin-top:18px}
.topic-head .meta span{font-size:12.3px;background:rgba(255,255,255,.14);
  border:1px solid rgba(255,255,255,.26);padding:4px 11px;border-radius:7px}
.group{margin-top:26px}
.group-h{display:flex;align-items:baseline;gap:10px;margin-bottom:10px}
.group-h b{font-size:16px}
.group-h span{font-size:12.8px;color:var(--ink3)}
.item{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;
  display:flex;gap:16px;align-items:flex-start;margin-bottom:12px;box-shadow:var(--shadow)}
.item .body{flex:1 1 auto;min-width:0}
.item h4{margin:0 0 4px;font-size:15.4px;font-weight:700}
.item h4 a{text-decoration:none}
.item h4 a:hover{color:var(--violet)}
.item p{margin:0 0 6px;font-size:13.4px;color:var(--ink2);line-height:1.74}
.item .fname{font-family:ui-monospace,Menlo,monospace;font-size:11.8px;color:var(--ink3);
  word-break:break-all}
.item .side{flex:0 0 auto;display:flex;flex-direction:column;align-items:flex-end;gap:8px}
.item .size{font-size:11.8px;color:var(--ink3)}
.also{display:flex;flex-wrap:wrap;gap:10px;margin-top:10px}
.also a{font-size:13px;text-decoration:none;background:#fff;border:1px solid var(--line);
  padding:7px 14px;border-radius:8px;color:var(--ink2)}
.also a:hover{border-color:var(--violet-line);color:var(--violet)}
@media(max-width:820px){
  .grid2,.grid3,.why{grid-template-columns:1fr}
  .item{flex-direction:column}
  .item .side{align-items:flex-start;flex-direction:row}
  .hero h1{font-size:26px}
}
"""

SCRIPT = """<script>
(function(){
  var subj = '', form = '';
  var cards = [].slice.call(document.querySelectorAll('#topics .topic'));
  function apply(){
    cards.forEach(function(c){
      var okS = !subj || c.getAttribute('data-subject') === subj;
      var okF = !form || (' ' + c.getAttribute('data-forms') + ' ').indexOf(' ' + form + ' ') > -1;
      c.style.display = (okS && okF) ? '' : 'none';
    });
  }
  document.querySelectorAll('.chip[data-subj]').forEach(function(el){
    el.addEventListener('click', function(){
      document.querySelectorAll('.chip[data-subj]').forEach(function(x){ x.classList.remove('on'); });
      el.classList.add('on'); subj = el.getAttribute('data-subj'); apply();
    });
  });
  document.querySelectorAll('.chip[data-form]').forEach(function(el){
    el.addEventListener('click', function(){
      document.querySelectorAll('.chip[data-form]').forEach(function(x){ x.classList.remove('on'); });
      el.classList.add('on'); form = el.getAttribute('data-form'); apply();
    });
  });
})();
</script>"""


def load():
    with open(MANIFEST, encoding="utf-8") as f:
        return json.load(f)


def human(n):
    if n >= 1024 * 1024:
        return "%.1f MB" % (n / 1024.0 / 1024.0)
    return "%d KB" % max(1, round(n / 1024.0))


def form_map(man):
    return {f["code"]: f for f in man["forms"]}


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def build_topic(man, topic, fm):
    slug = topic["slug"]
    tdir = os.path.join(ROOT, "topics", slug)
    total = 0
    codes = []
    groups = []
    for code, f in fm.items():
        items = [it for it in topic["items"] if it["code"] == code]
        if not items:
            continue
        codes.append(code)
        rows = []
        for it in items:
            path = os.path.join(tdir, it["file"])
            size = os.path.getsize(path) if os.path.exists(path) else 0
            total += size
            rows.append("""
      <div class="item">
        <div class="body">
          <h4><a href="{file}" target="_blank" rel="noopener">{title}</a></h4>
          <p>{use}</p>
          <div class="fname">{file}</div>
        </div>
        <div class="side">
          <span class="size">{size}</span>
          <a class="open" href="{file}" target="_blank" rel="noopener">打开 →</a>
        </div>
      </div>""".format(file=it["file"], title=esc(it["title"]), use=esc(it["use"]),
                       size=human(size)))
        groups.append("""
  <div class="group">
    <div class="group-h">
      <span class="code" style="background:{color}">{code}</span>
      <b>{name}</b>
      <span>{use}</span>
    </div>{rows}
  </div>""".format(color=FORM_COLOR.get(code, "#475569"), code=code, name=fm[code]["name"],
                   use=esc(fm[code]["use"]), rows="".join(rows)))

    others = [t for t in man["topics"] if t["slug"] != slug]
    also = "".join('<a href="../{s}/">← {t}</a>'.format(s=o["slug"], t=esc(o["title"])) for o in others)

    html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{title}：同一知识点的 {n} 种表达形态并排（{codes}），嘉应学院知识可视化专题库。">
<title>{title} · 知识可视化专题库</title>
<style>{css}</style>
</head>
<body>
<div class="wrap">
  <div class="crumb"><a href="../../index.html">知识可视化专题库</a> / {subject} / {title}</div>
  <div class="topic-head">
    <h1>{title}</h1>
    <p class="judge">{judge}</p>
    <div class="meta">
      <span>{subject}</span>
      <span>{n} 篇 · {nc} 种表达形态</span>
      <span>合计 {total}</span>
      <span>单文件离线可开 · 无需联网</span>
    </div>
  </div>
{groups}
  <div class="also">
    <a href="../../index.html">↑ 返回专题库</a>{also}
  </div>
  <footer>
    <div>嘉应学院 · 知识可视化生产线 · 按知识点归档，形态只作筛选维度。图表数值与文件体积均由构建脚本实测，不含估算。</div>
  </footer>
</div>
</body>
</html>
""".format(title=esc(topic["title"]), n=len(topic["items"]), codes=" / ".join(codes),
           subject=esc(topic["subject"]), judge=esc(topic["judgement"]), css=CSS,
           total=human(total), nc=len(codes), groups="".join(groups), also=also)

    os.makedirs(tdir, exist_ok=True)
    with open(os.path.join(tdir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    return len(topic["items"]), total


def build_portal(man, fm):
    topics = man["topics"]
    n_items = sum(len(t["items"]) for t in topics)
    used = []
    for t in topics:
        for it in t["items"]:
            if it["code"] not in used:
                used.append(it["code"])
    used = [c for c in fm if c in used]
    subjects = []
    for t in topics:
        if t["subject"] not in subjects:
            subjects.append(t["subject"])

    form_cards = "".join("""
    <div class="form-card">
      <div class="row"><span class="code" style="background:{c}">{code}</span><b>{name}</b></div>
      <p>{use}</p>
    </div>""".format(c=FORM_COLOR.get(f["code"], "#475569"), code=f["code"], name=esc(f["name"]),
                     use=esc(f["use"])) for f in man["forms"])

    subj_chips = "".join('<span class="chip" data-subj="{s}">{s}</span>'.format(s=esc(s)) for s in subjects)
    form_chips = "".join('<span class="chip" data-form="{c}">{code} {name}</span>'.format(
        c=c, code=c, name=esc(fm[c]["name"])) for c in used)

    topic_cards = []
    for t in topics:
        size = 0
        for it in t["items"]:
            p = os.path.join(ROOT, "topics", t["slug"], it["file"])
            if os.path.exists(p):
                size += os.path.getsize(p)
        codes = []
        for it in t["items"]:
            if it["code"] not in codes:
                codes.append(it["code"])
        tags = "".join('<span class="tag">{c} {n}</span>'.format(c=c, n=esc(fm[c]["name"])) for c in codes)
        topic_cards.append("""
    <div class="topic" data-forms="{fl}" data-subject="{s}">
      <h3><a href="topics/{slug}/">{title}</a></h3>
      <p class="judge">{judge}</p>
      <div class="tags">{tags}</div>
      <div class="foot">
        <span>{subject} · {n} 篇 · {size}</span>
        <a class="open" href="topics/{slug}/">进入专题 →</a>
      </div>
    </div>""".format(fl=" ".join(codes), s=esc(t["subject"]), slug=t["slug"], title=esc(t["title"]),
                     judge=esc(t["judgement"]), tags=tags, subject=esc(t["subject"]),
                     n=len(t["items"]), size=human(size)))

    html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="知识可视化专题库：{nt} 个知识点、{ni} 篇自包含单文件、{nf} 种表达形态（科普动画／手账双视图讲义／线稿3D课本／原理图解／四视图知识图谱／分步演算／大白话版／知识卡片），按知识点归档，单文件离线即开。">
<title>{title} · {owner}</title>
<style>{css}</style>
</head>
<body>
<div class="hero">
  <div class="wrap">
    <div class="kicker">嘉应学院 · 知识可视化生产线</div>
    <h1>{title}</h1>
    <p>{subtitle}</p>
    <div class="hero-meta">
      <span>{nt} 个知识点</span>
      <span>{ni} 篇自包含单文件</span>
      <span>{nf} 种表达形态</span>
      <span>零依赖 · 离线即开</span>
    </div>
  </div>
</div>
<div class="wrap">

<section class="s2">
  <div class="sec-h">
    <div class="sec-num">1</div>
    <div><h2>表达形态清单，各管一段</h2>
    <p class="sub">共 {nf_all} 种，当前 {nt} 个专题已用到其中 {nf} 种。形态是横向能力，可以用在任何知识点上，所以它不占目录，只作筛选与分组</p></div>
  </div>
  <div class="grid3">{form_cards}</div>
</section>

<section class="s3">
  <div class="sec-h">
    <div class="sec-num">2</div>
    <div><h2>按知识点归档的专题</h2>
    <p class="sub">一个知识点一页，它的几种讲法在同一页并排，按用途选，不按文件大小猜</p></div>
  </div>
  <div class="filters">
    <span class="lbl">学科</span><span class="chip on" data-subj="">全部</span>{subj_chips}
  </div>
  <div class="filters">
    <span class="lbl">形态</span><span class="chip on" data-form="">全部</span>{form_chips}
  </div>
  <div class="grid2" id="topics">{topic_cards}
  </div>
</section>

<section class="s4">
  <div class="sec-h">
    <div class="sec-num">3</div>
    <div><h2>为什么按知识点归档，不按形态归档</h2>
    <p class="sub">这三条是建库时的取舍依据，不是审美偏好</p></div>
  </div>
  <div class="why">
    <div><b>形态易变，知识点稳定</b><p>形态还在往上长：手账、线稿 3D、大白话、分步演算都是后来加的。目录跟着易变的那一维走，每加一种形态就要重构仓库；跟着知识点走，加形态只是多一个文件。</p></div>
    <div><b>同一知识点的多个讲法必须能并排比</b><p>本库现存专题里，一个知识点最多有 11 个版本。这些版本讲的是同一件事的不同讲法，学生要比对哪种讲法适合自己，散到不同目录里就没法比。</p></div>
    <div><b>形态词本来就是文件名里的标签</b><p>“双视图”“线稿”“科普动画”“图解”这些词一直在文件名里，它们天然适合做筛选器，不适合做层级。所以本库把它们提取成形态码，做成门户上的筛选。</p></div>
  </div>
</section>

<section class="s5">
  <div class="sec-h">
    <div class="sec-num">4</div>
    <div><h2>加一个新专题怎么做</h2>
    <p class="sub">全站数据只在一个 manifest.json 里，加专题不动页面代码</p></div>
  </div>
  <div class="card">
    <ol class="steps">
      <li>建目录 <code class="k">topics/&lt;slug&gt;/</code>，把该知识点的各形态 html 放进去，文件名前置形态码，例如 <code class="k">LEC_最小二乘-双视图手账.html</code>。</li>
      <li>在 <code class="k">manifest.json</code> 的 topics 里加一条：slug、标题、学科、一句判断、items 列表（形态码 + 标题 + 文件名 + 这个形态解决什么）。</li>
      <li>在仓库根目录跑 <code class="k">python build.py</code>，门户与专题页自动重生成，文件体积按实际字节数写入页面。</li>
      <li>提交推送。GitHub Pages 静态托管，不需要数据库，不需要后端。</li>
    </ol>
  </div>
</section>

<footer>
  <div>内容：{owner} · 更新 {updated}。所有页面为自包含单文件，图表数值由页面内代码实时计算，不引用外部 CDN 与图片。</div>
  <div class="sister">
    <a href="https://mzatun.github.io/">个人主页</a>
    <a href="https://mzatun.github.io/jyedu-gis-tutorial/">GIS 基础软件教程</a>
    <a href="https://mzatun.github.io/gee-tutorial/">GEE 遥感智能计算</a>
    <a href="https://mzatun.github.io/oge-tutorial/">OGE 开放地球引擎</a>
  </div>
</footer>
</div>
{script}
</body>
</html>
""".format(nt=len(topics), ni=n_items, nf=len(used), title=esc(man["site"]["title"]),
           owner=esc(man["site"]["owner"]), subtitle=esc(man["site"]["subtitle"]), css=CSS,
           form_cards=form_cards, subj_chips=subj_chips, form_chips=form_chips,
           topic_cards="".join(topic_cards), updated=esc(man["site"]["updated"]), script=SCRIPT,
           nf_all=len(man["forms"]))

    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    return len(topics), n_items, len(used)


def main():
    if not os.path.exists(MANIFEST):
        sys.exit("找不到 manifest.json")
    man = load()
    fm = form_map(man)
    missing = []
    for t in man["topics"]:
        for it in t["items"]:
            p = os.path.join(ROOT, "topics", t["slug"], it["file"])
            if not os.path.exists(p):
                missing.append(os.path.relpath(p, ROOT))
    if missing:
        print("缺失文件，未生成：")
        for m in missing:
            print("  " + m)
        sys.exit(1)
    for t in man["topics"]:
        n, total = build_topic(man, t, fm)
        print("专题 %-24s %2d 篇  %s" % (t["slug"], n, human(total)))
    nt, ni, nf = build_portal(man, fm)
    print("门户：%d 个专题 / %d 篇 / %d 种形态" % (nt, ni, nf))


if __name__ == "__main__":
    main()
