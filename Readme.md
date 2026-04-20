# News&English

## 概要
- 時事ニュースの情報収集と英語学習の双方を効率的に行う
    - ニュースのLLMでの要約とクイズ生成
    - アクティブリコールを利用した単語クイズ

## 処理概要



## 技術スタック

### バックエンド

- fastAPI
- GCP cloud run

### フロントエンド

- React
- vite

### データベース

- Neon, serverless postgreSQL

### 配信

- firebase hosting
    - フロントエンド静的配信
    - バックエンド, リバースプロキシ(/api/*)

### LLM

- openAI API
- NLPライブラリ