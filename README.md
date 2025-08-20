# Yahoo News Scraper

Yahooニュースから記事一覧を取得するスクレイピングツールです。Dockerを使用して環境に依存せず実行できます。

## 特徴

- 🐳 Docker環境で動作（ローカル環境への依存なし）
- 📰 Yahooニュースのトップページから最新記事を取得
- 📊 JSON形式でデータを保存
- 🎯 BeautifulSoup4を使用した安定したスクレイピング

## 必要要件

- Docker
- Docker Compose

## インストール

```bash
git clone https://github.com/yourusername/yahoo-news-scraper.git
cd yahoo-news-scraper
```

## 使用方法

### 1. Dockerイメージのビルド

```bash
docker-compose build
```

### 2. スクレイピングの実行

```bash
docker-compose run --rm scraper
```

実行すると、以下の処理が行われます：
1. Yahooニュースのトップページにアクセス
2. 記事タイトル、URL、カテゴリを収集
3. コンソールに結果を表示
4. `output/yahoo_news.json`にデータを保存

## 出力例

### コンソール出力
```
================================================================================
Yahoo ニュース スクレイピング結果
================================================================================
取得日時: 2025-08-20 02:51:34
取得件数: 16件

1. [一般] 沖縄尚学アルプスに超有名人現る！...
   URL: https://news.yahoo.co.jp/articles/...
```

### JSON出力形式
```json
[
  {
    "title": "記事タイトル",
    "url": "https://news.yahoo.co.jp/articles/...",
    "category": "カテゴリ",
    "scraped_at": "2025-08-20T02:51:34.740308"
  }
]
```

## ファイル構成

```
yahoo-news-scraper/
├── Dockerfile          # Docker環境定義
├── docker-compose.yml  # Docker Compose設定
├── requirements.txt    # Pythonパッケージ依存関係
├── scraper.py         # メインスクレイピングスクリプト
├── output/            # 出力ディレクトリ
│   └── yahoo_news.json
├── README.md          # このファイル
└── .gitignore         # Git除外設定
```

## 技術スタック

- **Python 3.11**: プログラミング言語
- **BeautifulSoup4**: HTMLパース
- **Requests**: HTTP通信
- **lxml**: 高速XMLパーサー
- **Docker**: コンテナ化

## カスタマイズ

`scraper.py`を編集することで、以下のカスタマイズが可能です：

- 取得する記事数の変更
- 特定カテゴリのみの取得
- 出力形式の変更
- スクレイピング対象の変更

## 注意事項

- このツールは教育目的で作成されています
- スクレイピングを行う際は、対象サイトの利用規約を確認してください
- 過度なアクセスは避け、サーバーに負荷をかけないよう注意してください
- robots.txtの内容を尊重してください

## トラブルシューティング

### Dockerイメージのビルドに失敗する場合
```bash
docker-compose build --no-cache
```

### 権限エラーが発生する場合
```bash
sudo docker-compose run --rm scraper
```

### ネットワークエラーが発生する場合
- プロキシ設定を確認してください
- Dockerのネットワーク設定を確認してください

## ライセンス

MIT License

## 作者

Your Name

## 貢献

プルリクエストを歓迎します。大きな変更の場合は、まずissueを開いて変更内容について議論してください。