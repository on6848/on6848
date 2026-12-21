<p align="center"><img src="assets/header.svg" alt="仲谷茉桜 Mao Nakaya 電気通信大学大学院 藤田研究室 修士1年" width="100%"></p>

### 自己紹介

電気通信大学大学院 情報理工学研究科 情報・ネットワーク工学専攻（コンピュータサイエンスプログラム）の修士 1 年です。藤田研究室で Storyline 可視化を研究しています。

- **学部の研究**：粒度を切り替えても線の配置を保つ Storyline 可視化
- **大学院の研究**：人と AI のどちらにも読みやすい Storyline 可視化の設計原則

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
  P[PC のタイマー<br>毎時] -->|実行を頼む| GA[GitHub Actions]
  GA --> G[tools/make_header.py]
  G --> H[見出しの路線図<br>電車の種別]
  G --> K[AI カンパニーの<br>ドット絵]
```

予定は件数だけを読み、名前や中身は扱いません。

</details>

### 使う言語・道具

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![Shell](https://img.shields.io/badge/Shell-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)
![LaTeX](https://img.shields.io/badge/LaTeX-008080?style=for-the-badge&logo=latex&logoColor=white)
![C](https://img.shields.io/badge/C-A8B9CC?style=for-the-badge&logo=c&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![D3.js](https://img.shields.io/badge/D3.js-F9A03C?style=for-the-badge&logo=d3dotjs&logoColor=white)
![Claude](https://img.shields.io/badge/Claude_Code-D97757?style=for-the-badge&logo=claude&logoColor=white)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222222?style=for-the-badge&logo=githubpages&logoColor=white)
![Linux](https://img.shields.io/badge/WSL_/_Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)

### 作ったもの

| 作品 | 説明 |
|---|---|
| [![railway-storyline](https://img.shields.io/badge/railway--storyline-GitHub_Pages-111?style=flat-square&logo=githubpages)](https://on6848.github.io/railway-storyline/) | 日本の全鉄軌道事業者 216 社の合併・分割の歴史を、1 枚の Storyline 可視化で描いたサイト |
| [![viz_study](https://img.shields.io/badge/viz__study-GitHub_Pages-111?style=flat-square&logo=githubpages)](https://on6848.github.io/viz_study/) | 毎日 1 本の可視化の論文を読んでまとめ、中核のアイデアを操作できるデモにした記録 |
| [![paper_trail](https://img.shields.io/badge/paper__trail-GitHub_Pages-111?style=flat-square&logo=githubpages)](https://on6848.github.io/paper_trail/) | Claude との作業中に参照した論文を自動で集め、存在を確かめて一覧にするサイト |
| [![kirei](https://img.shields.io/github/stars/on6848/kirei?style=flat-square&label=kirei&logo=github)](https://github.com/on6848/kirei) | AI に日本語の技術文書・研究資料を書かせるときの文章・図の規則集（Claude Code のスキルと MCP サーバー） |
| [![thesis-plan-kit](https://img.shields.io/github/stars/on6848/thesis-plan-kit?style=flat-square&label=thesis-plan-kit&logo=github)](https://github.com/on6848/thesis-plan-kit) | 研究計画を見開きの本にまとめ、論文を原文と和訳で並べて読む Claude Code 用のひな形 |

### 統計

![過去 1 年のコントリビューション](assets/grass.svg)

![Profile views](https://komarev.com/ghpvc/?username=on6848&style=flat-square&color=1F4E79)
![Followers](https://img.shields.io/github/followers/on6848?style=flat-square&logo=github)
![Stars](https://img.shields.io/github/stars/on6848?affiliations=OWNER&style=flat-square&logo=github)

![Stats](https://github-readme-stats.vercel.app/api?username=on6848&show_icons=true&count_private=true)
![Top langs](https://github-readme-stats.vercel.app/api/top-langs/?username=on6848&layout=compact)
![Streak](https://streak-stats.demolab.com?user=on6848)
