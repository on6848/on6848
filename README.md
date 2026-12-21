<p align="center"><img src="assets/header.svg" alt="仲谷茉桜 Mao Nakaya 電気通信大学大学院 藤田研究室 修士1年" width="100%"></p>

### 自己紹介

電気通信大学大学院 情報理工学研究科 情報・ネットワーク工学専攻（コンピュータサイエンスプログラム）の修士 1 年です。藤田研究室で Storyline 可視化を研究しています。

- **学部の研究**：粒度を切り替えても線の配置を保つ Storyline 可視化
- **大学院の研究**：人と AI のどちらにも読みやすい Storyline 可視化の設計原則

**できること**

- **可視化の設計と実装**：時間とともに変わる関係を描く Storyline 可視化を設計し、ブラウザで動く公開サイトとして実装しています（例：日本の鉄道会社 216 社の合併・分割）。
- **最適化による図の配置**：卒業研究で、線の並び順を整数計画、縦の位置を線形計画（OSQP）で決める配置手法を作りました。
- **AI エージェントによる自動化**：Claude Code・MCP サーバー・GitHub Actions・systemd を組み合わせ、論文の収集、コードの点検、README とこのページの更新を自動で回しています。

### 連絡先

<a href="mailto:mdruec@gmail.com"><img alt="メール" src="https://img.shields.io/badge/mdruec@gmail.com-1F4E79?style=for-the-badge&logo=gmail&logoColor=white"></a>

### 作ったもの

<!-- auto:works:start -->
#### 研究：Storyline 可視化

<table>
<tr>
<td width="50%" valign="top"><a href="https://on6848.github.io/storyline_b4/"><img src="https://on6848.github.io/storyline_b4/og.png" alt="storyline_b4 の画面" width="100%"></a><br><b><a href="https://on6848.github.io/storyline_b4/">storyline_b4</a></b> ・ <a href="https://github.com/on6848/storyline_b4">コード</a><br>複数の粒度（地方・都道府県・市区町村）で同じ人の移動を描く Storyline について、粒度を切り替えても場所の位置が変わらない配置を研究するリポジトリである。<br><sub>HTML ・ CSS ・ Python ・ JavaScript ・ D3.js ・ Node.js ・ LaTeX ・ OSQP ／ 最終更新 2026-12-21</sub></td>
<td width="50%" valign="top"><a href="https://on6848.github.io/railway-storyline/"><img src="https://on6848.github.io/railway-storyline/og.png" alt="railway-storyline の画面" width="100%"></a><br><b><a href="https://on6848.github.io/railway-storyline/">railway-storyline</a></b> ・ <a href="https://github.com/on6848/railway-storyline">コード</a><br>日本の全鉄軌道事業者（国土交通省「鉄軌道事業者一覧」2026年4月1日現在の216事業者）と、その前身の会社の合併・分割を、1枚の Storyline 可視化で描いたウェブページである。<br><sub>JavaScript ・ HTML ・ KaTeX ／ 最終更新 2026-12-21</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://on6848.github.io/metro-storyline/"><img src="https://on6848.github.io/metro-storyline/og.png" alt="metro-storyline の画面" width="100%"></a><br><b><a href="https://on6848.github.io/metro-storyline/">metro-storyline</a></b> ・ <a href="https://github.com/on6848/metro-storyline">コード</a><br>文豪の居住の移り変わりを、実在の地理と年表の両方が1枚で読める図にする試作である。<br><sub>HTML ／ 最終更新 2026-12-21</sub></td>
</tr>
</table>

#### 可視化の学習と発信

<table>
<tr>
<td width="50%" valign="top"><a href="https://on6848.github.io/viz_study/"><img src="https://on6848.github.io/viz_study/og.png" alt="viz_study の画面" width="100%"></a><br><b><a href="https://on6848.github.io/viz_study/">viz_study</a></b> ・ <a href="https://github.com/on6848/viz_study">コード</a><br>viz_study は、可視化の研究論文を 1 日 1 本読み、要約と図説と操作できるデモで紹介する静的サイトである。<br><sub>HTML ・ JavaScript ・ Claude Code ／ 最終更新 2026-12-21</sub></td>
<td width="50%" valign="top"><a href="https://on6848.github.io/aimetro/"><img src="https://raw.githubusercontent.com/on6848/aimetro/main/docs/intro.png" alt="aimetro の画面" width="100%"></a><br><b><a href="https://on6848.github.io/aimetro/">aimetro</a></b> ・ <a href="https://github.com/on6848/aimetro">コード</a><br>G検定（JDLA ジェネラリスト検定）シラバス2024の全10章55節を、路線図と図解の参考書で学び、確認クイズで定着させる学習サイトである。<br><sub>HTML ・ CSS ・ GitHub Actions ／ 最終更新 2026-12-21</sub></td>
</tr>
</table>

#### AI エージェントと自動化

<table>
<tr>
<td width="50%" valign="top"><a href="https://on6848.github.io/ai-lab-portfolio/"><img src="https://on6848.github.io/ai-lab-portfolio/og.png" alt="ai-lab-portfolio の画面" width="100%"></a><br><b><a href="https://on6848.github.io/ai-lab-portfolio/">ai-lab-portfolio</a></b> ・ <a href="https://github.com/on6848/ai-lab-portfolio">コード</a><br>AI のエージェントが働く研究所を 3D で描き、エージェントの稼働状況をほぼリアルタイムに映す公開サイトである。<br><sub>JavaScript ・ HTML ・ Three.js ・ GitHub Actions ／ 最終更新 2026-12-21</sub></td>
<td width="50%" valign="top"><a href="https://github.com/on6848/kirei"><img src="https://raw.githubusercontent.com/on6848/kirei/main/docs/comparison.png" alt="kirei の画面" width="100%"></a><br><b><a href="https://github.com/on6848/kirei">kirei</a></b><br>kirei は、AI エージェントに日本語の技術文書・研究資料を書かせるための規則集（スキル3つ）と、図とアイコンを SVG で書き出す MCP サーバー metro-figure をまとめた Claude Code のプラグインである。<br><sub>Python ・ HTML ・ CSS ・ Claude Code ・ MCP ／ 最終更新 2026-12-21</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/on6848/thesis-plan-kit"><img src="https://raw.githubusercontent.com/on6848/thesis-plan-kit/main/docs/book-chapter.png" alt="thesis-plan-kit の画面" width="100%"></a><br><b><a href="https://github.com/on6848/thesis-plan-kit">thesis-plan-kit</a></b><br>研究計画を「見開きで読む本」にまとめ、引用した論文を「原論文と和訳を左右に並べたノート」で読むための、Claude Code 用のひな形である。<br><sub>HTML ・ Python ・ Claude Code ／ 最終更新 2026-12-15</sub></td>
<td width="50%" valign="top"><a href="https://on6848.github.io/paper_trail/"><img src="https://on6848.github.io/paper_trail/og.png" alt="paper_trail の画面" width="100%"></a><br><b><a href="https://on6848.github.io/paper_trail/">paper_trail</a></b> ・ <a href="https://github.com/on6848/paper_trail">コード</a><br>論文の足あとは、Claude との作業中に参照した論文を自動で集め、論文データベースで存在を確認してから GitHub Pages で一覧にする個人用サイトである。<br><sub>Python ・ HTML ・ JavaScript ・ GitHub Actions ・ Cloudflare Workers ／ 最終更新 2026-12-21</sub></td>
</tr>
</table>

#### 個人開発

<table>
<tr>
<td width="50%" valign="top"><a href="https://on6848.github.io/storyline_train/"><img src="https://on6848.github.io/storyline_train/og.png" alt="storyline_train の画面" width="100%"></a><br><b><a href="https://on6848.github.io/storyline_train/">storyline_train</a></b> ・ <a href="https://github.com/on6848/storyline_train">コード</a><br>京王線の列車ダイヤを Storyline 可視化として表示するブラウザーアプリである。<br><sub>JavaScript ・ CSS ・ HTML ／ 最終更新 2026-12-21</sub></td>
<td width="50%" valign="top"><a href="https://on6848.github.io/acnh-uriyaku-search/"><img src="https://on6848.github.io/acnh-uriyaku-search/og.png" alt="acnh-uriyaku-search の画面" width="100%"></a><br><b><a href="https://on6848.github.io/acnh-uriyaku-search/">acnh-uriyaku-search</a></b> ・ <a href="https://github.com/on6848/acnh-uriyaku-search">コード</a><br>『あつまれ どうぶつの森』（北半球）のアイテムの売値と入手方法を調べる、図鑑型の検索サイトである。<br><sub>HTML ／ 最終更新 2026-12-21</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/on6848/acro-download"><img src="https://raw.githubusercontent.com/on6848/acro-download/main/screenshot.png" alt="acro-download の画面" width="100%"></a><br><b><a href="https://github.com/on6848/acro-download">acro-download</a></b><br>Adobe Acrobat / Document Cloud の共有 URL を複数貼り付けると、サーバーがヘッドレスブラウザで PDF を取得し、1 つの ZIP にまとめて返す Web アプリである。<br><sub>JavaScript ・ HTML ・ Playwright ・ Express ・ Node.js ・ Docker ・ Render ／ 最終更新 2026-12-21</sub></td>
</tr>
</table>

<!-- auto:works:end -->

### 使う言語・道具

<!-- auto:skills:start -->
自分のリポジトリ 17 件のコードから毎日集計している（数は、その言語・道具を使っているリポジトリの数）。

**言語**

<img alt="HTML" src="https://img.shields.io/badge/HTML-13%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-E34F26?style=for-the-badge&logo=html5&logoColor=white"> <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-9%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black"> <img alt="Python" src="https://img.shields.io/badge/Python-8%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-3776AB?style=for-the-badge&logo=python&logoColor=white"> <img alt="CSS" src="https://img.shields.io/badge/CSS-4%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-1572B6?style=for-the-badge&logo=css3&logoColor=white">

**道具**

<img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub%20Actions-4%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-2088FF?style=for-the-badge&logo=githubactions&logoColor=white"> <img alt="Claude Code" src="https://img.shields.io/badge/Claude%20Code-3%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-D97757?style=for-the-badge&logo=claude&logoColor=white"> <img alt="Node.js" src="https://img.shields.io/badge/Node.js-3%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-5FA04E?style=for-the-badge&logo=nodedotjs&logoColor=white"> <img alt="Cloudflare Workers" src="https://img.shields.io/badge/Cloudflare%20Workers-1%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-F38020?style=for-the-badge&logo=cloudflareworkers&logoColor=white"> <img alt="D3.js" src="https://img.shields.io/badge/D3.js-1%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-F9A03C?style=for-the-badge&logo=d3dotjs&logoColor=white"> <img alt="Docker" src="https://img.shields.io/badge/Docker-1%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-2496ED?style=for-the-badge&logo=docker&logoColor=white"> <img alt="Express" src="https://img.shields.io/badge/Express-1%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-000000?style=for-the-badge&logo=express&logoColor=white"> <img alt="KaTeX" src="https://img.shields.io/badge/KaTeX-1%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-329894?style=for-the-badge&logo=katex&logoColor=white"> <img alt="LaTeX" src="https://img.shields.io/badge/LaTeX-1%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-008080?style=for-the-badge&logo=latex&logoColor=white"> <img alt="MCP" src="https://img.shields.io/badge/MCP-1%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-111111?style=for-the-badge&logo=modelcontextprotocol&logoColor=white"> <img alt="OSQP" src="https://img.shields.io/badge/OSQP-1%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-3776AB?style=for-the-badge&logo=python&logoColor=white"> <img alt="Playwright" src="https://img.shields.io/badge/Playwright-1%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-2EAD33?style=for-the-badge&logo=playwright&logoColor=white"> <img alt="Render" src="https://img.shields.io/badge/Render-1%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-000000?style=for-the-badge&logo=render&logoColor=white"> <img alt="Three.js" src="https://img.shields.io/badge/Three.js-1%20%E3%83%AA%E3%83%9D%E3%82%B8%E3%83%88%E3%83%AA-000000?style=for-the-badge&logo=threedotjs&logoColor=white">
<!-- auto:skills:end -->

### AI カンパニー

AI のエージェントが社員として働く研究所を作っています。下の絵は研究所の実際の間取りで、社員は自分の持ち場にいます。1 時間ごとに描き直され、調布の天気・時刻と社員の実際の状態（作業中の社員だけが歩き、右の一覧に状態が出る）が反映されます。押すと 3D の研究所が開きます。

<a href="https://on6848.github.io/ai-lab-portfolio/"><img src="assets/company.svg" alt="AI カンパニーの社員が働く様子" width="100%"></a>

<details>
<summary>このプロフィールが自動で変わるしくみ</summary>

```mermaid
flowchart LR
  T[時刻] --> G
  W[調布の天気<br>Open-Meteo] --> G
  A[AI カンパニーの<br>社員の状態] --> G
  C[今日の予定の件数<br>PC が朝と昼に書く] --> G
  R[全リポジトリの<br>コードと README] --> M[make_portfolio.py<br>PC が毎日]
  M --> S[使う言語・道具<br>作ったもの]
  CC[コントリビューション] --> GR[push_grass.py<br>PC が毎時] --> GS[草の画像]
  P[PC のタイマー<br>毎時] -->|実行を頼む| GA[GitHub Actions]
  GA --> G[tools/make_header.py]
  G --> H[見出しの路線図<br>電車の種別]
  G --> K[AI カンパニーの<br>ドット絵]
```

予定は件数だけを読み、名前や中身は扱いません。

</details>

### 活動の記録

![過去 1 年のコントリビューション](assets/grass.svg)

![Stats](https://github-readme-stats.vercel.app/api?username=on6848&show_icons=true&count_private=true)
![Streak](https://streak-stats.demolab.com?user=on6848)
