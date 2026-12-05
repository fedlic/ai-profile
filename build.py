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
  :root { color-scheme: dark; }
  body { background: #0b1110; color: #e5f3eb; }
  .hero { width: 100%; height: auto; display: block; margin-bottom: 2rem; }
  a { color: #80f3ba; text-underline-offset: .2em; }
  #projects { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 13rem), 1fr)); list-style: none; gap: .7rem 1.5rem; padding: 0; }
  #projects li { border-top: 1px solid #2d5946; padding-top: .7rem; }
  #projects small { color: #b0c7ba; display: block; margin-top: .2rem; }
  :focus-visible { outline: 2px solid #80f3ba; outline-offset: 4px; }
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
<img class="hero" src="https://raw.githubusercontent.com/fedlic/fedlic/main/assets/fedlic-header.svg" width="1100" height="355" alt="FEDLIC TOKYO — experiments in firmware, sound and AI" referrerpolicy="no-referrer">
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
  <a href="https://github.com/fedlic">GitHub ↗</a>
</p>

<p>上田 哲也（PON） — エンジニア / 起業家、合同会社FEDLIC TOKYO 代表</p>

<section aria-labelledby="projects-title">
  <h2 id="projects-title">Selected projects</h2>
  <ul id="projects">
      <li><a href="https://github.com/fedlic/ai-profile">AI Profile</a></li>
      <li><a href="https://github.com/fedlic/fm1-gwaan1">GWAAN-1</a></li>
      <li><a href="https://github.com/fedlic/tiny-chess-01">Tiny Chess</a></li>
      <li><a href="https://github.com/fedlic/ArbiLoop">ArbiLoop</a></li>
      <li><a href="https://github.com/fedlic/japangoods-ph">JapanGoods PH</a></li>
      <li><a href="https://github.com/fedlic/noise-preservation-zone">Noise Preservation Zone</a></li>
  </ul>
  <p><a href="https://github.com/fedlic#selected-projects">GitHubで最新の作品を見る</a></p>
</section>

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

(async () => {
  const target = document.getElementById('projects');
  try {
    const response = await fetch('https://raw.githubusercontent.com/fedlic/fedlic/main/README.md', { credentials: 'omit', cache: 'no-cache', referrerPolicy: 'no-referrer', signal: AbortSignal.timeout(4000) });
    if (!response.ok) return;
    const markdown = await response.text();
    if (markdown.length > 100000) return;
    const selected = markdown.split(/^## Selected projects\\s*$/m)[1]?.split(/^## /m)[0] || '';
    const rows = [];
    for (const line of selected.split(/\\r?\\n/)) {
      const match = line.match(/^- \\*\\*\\[([^\\]]+)\\]\\((https:\\/\\/github\\.com\\/fedlic\\/[A-Za-z0-9_.-]+)\\)\\*\\*\\s*(.*)$/);
      if (!match) continue;
      const item = document.createElement('li');
      const link = document.createElement('a');
      link.href = match[2];
      link.textContent = match[1];
      item.append(link);
      if (match[3]) {
        const detail = document.createElement('small');
        detail.textContent = match[3].replace(/^·\\s*/, '');
        item.append(detail);
      }
      rows.push(item);
      if (rows.length === 12) break;
    }
    if (rows.length) target.replaceChildren(...rows);
  } catch { /* Keep the fallback list if GitHub is unavailable. */ }
})();
</script>
</body>
</html>
"""

out = TEMPLATE.replace("__YAML__", escaped)
(HERE / "index.html").write_text(out, encoding="utf-8")
print("index.html generated:", len(out), "bytes")
