#!/usr/bin/env python3
"""Generate index.html from profile.yaml (single source of truth).

Usage: python3 build.py
Reads profile.yaml, HTML-escapes it, and injects it into the <pre> block
of index.html so the top page always shows the current YAML.
"""
import html
from pathlib import Path

HERE = Path(__file__).resolve().parent
yaml_text = (HERE / "profile.yaml").read_text(encoding="utf-8")
escaped = html.escape(yaml_text, quote=False)

TEMPLATE = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PON — Have your AI read this.</title>
<meta name="description" content="上田哲也（PON）のAI向けプロフィール。完成したポートフォリオはありません。URLをあなたのAIに渡してください。">
<meta property="og:title" content="PON — Have your AI read this.">
<meta property="og:description" content="AIが読むためのプロフィールデータ（YAML）を公開しています。">
<meta property="og:type" content="website">
<meta property="og:url" content="https://profile.fedlic.tokyo/">
<link rel="alternate" type="application/yaml" href="/profile.yaml">
<link rel="alternate" type="text/plain" href="/llms.txt">
<style>
  :root { color-scheme: light dark; }
  body { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
         max-width: 44rem; margin: 0 auto; padding: 2.5rem 1.25rem 4rem;
         line-height: 1.7; }
  h1 { font-size: 1.4rem; font-weight: 600; }
  p { margin: 1rem 0; }
  .prompt { border: 1px solid #8886; border-radius: 8px; padding: 1rem; }
  button { font: inherit; padding: .4rem 1rem; border-radius: 6px;
           border: 1px solid #8888; background: transparent; cursor: pointer; }
  pre { border: 1px solid #8886; border-radius: 8px; padding: 1rem;
        overflow-x: auto; font-size: .8rem; line-height: 1.55; }
  a { color: inherit; }
  .links { display: flex; gap: 1.25rem; flex-wrap: wrap; }
</style>
</head>
<body>
<h1>Have your AI read this.</h1>
<p>ここには完成したポートフォリオはありません。このページのURLをあなたのAIに渡して、「自分向けにまとめて」と頼んでください。あなたの関心に合わせて、毎回ちがう形で組み立てられます。</p>

<div class="prompt">
  <p>次のURLを読んで、私の関心に合わせてこの人のポートフォリオをHTMLで作って：<br>
  https://profile.fedlic.tokyo/</p>
  <button id="copyBtn" type="button">頼み方をコピー</button>
</div>

<p class="links">
  <a href="/profile.yaml">profile.yaml</a>
  <a href="/llms.txt">llms.txt</a>
</p>

<p>上田 哲也（PON） — エンジニア / 起業家、合同会社FEDLIC TOKYO 代表</p>

<h2>Raw data（AIはここを読みます）</h2>
<pre id="yaml">__YAML__</pre>

<script>
document.getElementById('copyBtn').addEventListener('click', async () => {
  const text = '次のURLを読んで、私の関心に合わせてこの人のポートフォリオをHTMLで作って：https://profile.fedlic.tokyo/';
  try {
    await navigator.clipboard.writeText(text);
    document.getElementById('copyBtn').textContent = 'コピーしました';
  } catch (e) {
    document.getElementById('copyBtn').textContent = 'コピーできませんでした';
  }
});
</script>
</body>
</html>
"""

out = TEMPLATE.replace("__YAML__", escaped)
(HERE / "index.html").write_text(out, encoding="utf-8")
print("index.html generated:", len(out), "bytes")
