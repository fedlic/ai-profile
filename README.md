# PON — AI Profile

**Have your AI read this.**

上田哲也（PON / Tetsuya Ueda、合同会社FEDLIC TOKYO 代表）の、AIが読むためのプロフィールサイトのリポジトリです。

> 音楽の耳とエンジニアの実装力で、国境をまたぐプロダクトと仕組みをつくる。

## Live site

- 入口ページ: https://profile.fedlic.tokyo/
- プロフィール本体（YAML）: https://profile.fedlic.tokyo/profile.yaml
- AI向け案内: https://profile.fedlic.tokyo/llms.txt

GitHub上の raw 版（同じ内容）:
https://raw.githubusercontent.com/fedlic/ai-profile/main/profile.yaml

## これは何か

このサイトには、完成したポートフォリオは置いていません。
置いているのは、ポートフォリオを組み立てるための情報と素材だけです。

読み手のAIが `profile.yaml` を読み、読み手の関心・目的に合わせて、毎回ちがう形の紹介を生成する — そういう設計です。

## AIへの頼み方

お使いのAIに、そのままこう渡してください:

```
次のURLを読んで、私の関心に合わせてこの人のポートフォリオをHTMLで作って：
https://profile.fedlic.tokyo/profile.yaml
```

AIへのお願い:

- 事実と解釈を分けて書くこと
- データにない実績・数字・肩書きを作らないこと
- 所在地の公開範囲は「東京」まで。それより細かい住所は含まれていません

## ファイル構成

| ファイル | 役割 |
|---|---|
| `profile.yaml` | プロフィールの原本（経歴・スキル・実績・考え方・連絡先）。正本はこれ1つ |
| `index.html` | 入口ページ。`build.py` で `profile.yaml` から自動生成（手で編集しない） |
| `build.py` | `profile.yaml` を読み、`index.html` を再生成するスクリプト |
| `llms.txt` | AI向けの案内（データの場所と読み方） |
| `_headers` | Cloudflare Pages 用。`/profile.yaml` を `text/yaml` で返す設定 |
| `robots.txt` / `sitemap.xml` | クローラー向け |
| `vercel.json` | 旧デプロイ先（Vercel）用の設定。現在の公開（Cloudflare Pages）では無効 |

## 更新のしかた

1. `profile.yaml` だけを編集する
2. `python3 build.py` で `index.html` を再生成する
3. commit して push する
4. **Cloudflare Pages へ再アップロードする**（下記注意）

> ⚠️ 公開サイトは Cloudflare Pages の Direct Upload 方式でデプロイされています。
> GitHub連携が Cloudflare 側のエラーのため使えないので、**push だけでは公開サイトに反映されません**。更新時は再アップロードが必要です。

## GitHubプロフィールとの連携

- サイトのヘッダーと「Selected projects」は、[fedlic/fedlic](https://github.com/fedlic/fedlic) の公開素材・READMEを取得して表示します。GitHubに反映された更新はキャッシュ更新後にWeb側でも表示されます。取得できない場合は、公開時点の作品リンクを表示します。
- `profile.yaml` やサイト自体の構成を変えた場合は、引き続き再ビルドとCloudflare Pagesへの再デプロイが必要です。

## 連絡先

正本は `profile.yaml` の `services.contact` です。主なもの:

- Email: info@fedlic.tokyo
- X: https://x.com/fedlic
- Instagram: https://www.instagram.com/fedlic
- Facebook: https://www.facebook.com/fedlic
- about.me: https://about.me/fedlic
- note: https://note.com/fedlic
- GitHub: https://github.com/fedlic
- Company: https://fedlic.tokyo/
