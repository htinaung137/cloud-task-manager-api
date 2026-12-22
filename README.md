# Cloud Task Manager API

[日本語](#日本語) | [English](#english)

## 日本語

### プロジェクト概要

Python（Flask）と PostgreSQL を使用したタスク管理 REST API です。Docker Compose でコンテナ化し、AWS EC2（Ubuntu）上に公開環境を構築しました。Nginx を利用したリバースプロキシと HTTPS 通信にも対応しています。

教材に沿って基本機能を実装した個人学習プロジェクトです。その後、エラー処理の改善、自動テストの追加、GitHub Actions によるテスト自動化を行いました。

### 開発目的

クラウド・DevOps エンジニアを目指し、API の開発だけでなく、データベース連携、コンテナ化、Linux サーバーへのデプロイ、運用時の問題解決まで実践的に学ぶことを目的としています。

### 使用技術

| 技術 | 用途・選んだ理由 |
|---|---|
| Python / Flask | シンプルに REST API を作成し、HTTP 通信の基本を理解する |
| PostgreSQL | タスクを保存し、SQL と API の連携を学ぶ |
| Docker / Docker Compose | API と DB の実行環境を分離し、同じ構成を再現できるようにする |
| AWS EC2 / Ubuntu | Linux サーバーの構築とクラウドへの公開を学ぶ |
| Nginx / Gunicorn | リバースプロキシと Flask アプリの実行 |
| DuckDNS / Let's Encrypt | 名前解決と HTTPS 通信 |
| pytest / GitHub Actions | API の動作確認を自動化し、変更時の問題を早く発見する |

### システム構成

![システム構成図](docs/screenshots/Cloud%20Task%20Manager%20API%20Architecture.png)

1. DuckDNS で EC2 の公開 IP アドレスを名前解決します。
2. クライアントからの HTTPS リクエストを Nginx が受け取り、Flask API に転送します。
3. API と PostgreSQL は Docker Compose の内部ネットワークで通信します。
4. DB のデータは Docker Volume に保存するため、コンテナを再作成してもデータを保持できます。

詳細：[Mermaid 構成図](docs/README.ja.md)

### 実装済み機能

| HTTP メソッド | エンドポイント | 機能 | 主なステータスコード |
|---|---|---|---|
| GET | `/healthz` | API と DB の接続状態を確認 | 200 / 503 |
| GET | `/tasks` | タスクの一覧を取得 | 200 / 503 |
| POST | `/tasks` | 新しいタスクを登録 | 201 / 400 / 503 |

タイトルが空文字など不正な場合は HTTP 400 を返します。DB に接続できない場合などは、利用者に分かりやすい JSON 形式のエラー（HTTP 503）を返します。

**注意：** 認証機能は未実装です。学習用としてプライベートな環境で利用し、個人情報や実データを登録しないでください。

### ローカル環境での起動

Git、Docker、Docker Compose v2 が必要です。次のコマンドは Bash / Git Bash 用です。

```bash
git clone https://github.com/htinaung137/cloud-task-manager-api.git
cd cloud-task-manager-api
cp .env.example .env
```

Windows PowerShell の場合は `Copy-Item .env.example .env` を使用します。`.env` の PostgreSQL パスワードを自分で設定してから、次のコマンドで起動します（秘密情報は GitHub に登録しないでください）。

```bash
docker compose up --build -d
docker compose ps
curl http://127.0.0.1:8080/healthz
```

正常時の応答例：

```json
{"status":"ok","database":"ok"}
```

タスクを登録・取得する例：

```bash
curl -X POST http://127.0.0.1:8080/tasks -H 'Content-Type: application/json' -d '{"title":"Learn Docker"}'
curl http://127.0.0.1:8080/tasks
```

ホストの 8080 番ポートが使用中の場合は、`.env` に `API_HOST_PORT=8081` を設定し、上記 URL のポート番号も 8081 に変更します。`docker compose down` で停止できます。

### テストと CI

```bash
python -m venv .venv
# Bash: source .venv/bin/activate
# PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Flask のテストクライアントと模擬DB接続を使い、正常系・不正入力・接続失敗の11件をテストします。GitHub Actions はプルリクエストと main への変更時にテストを実行します。AWS への自動デプロイは行いません。実際の PostgreSQL を使用する結合テストは今後の課題です。

- [テストコード](tests/test_api.py)
- [GitHub Actions の実行結果](https://github.com/htinaung137/cloud-task-manager-api/actions)

### 工夫した点・課題と解決

- **ポート競合：** EC2 上の別のアプリがホストの 8080 番ポートを使用していたため、API が起動できませんでした。Docker Compose のホスト側ポートを 8081 に変更し、Nginx の転送設定を確認することで解決しました。
- **Nginx の設定エラー：** シンボリックリンクの参照先ファイルが存在しなかったため、設定ファイルを正しい場所に作成し、`nginx -t` で確認してから再読み込みしました。
- **エラー処理・動作確認：** 正常な場合だけでなく、入力の誤りや DB 接続エラーもテストし、同じ問題を早く発見できる構成にしました。

### 動作確認の記録

以下は初期構築時のスクリーンショットです。現在の AWS 環境の稼働状況は別途確認が必要です。

- [ヘルスチェックの結果](docs/screenshots/healthcheck.png)
- [タスク登録（POST）の結果](docs/screenshots/createataskusingpost.png)
- [タスク一覧取得（GET）の結果](docs/screenshots/Retrievetasksusingget.png)
- [Docker Compose の起動状態](docs/screenshots/docker_compose.png)
- [バックエンドのログ](docs/screenshots/backendlogs.png)

### 今後の改善予定

- 認証・認可機能の追加
- 実際の PostgreSQL を利用した結合テスト
- ログ管理と監視機能
- データベースのバックアップと安全なデプロイ方法

## English

A cloud-hosted REST API built with Python Flask and PostgreSQL, containerized with Docker Compose, and deployed on AWS EC2 using Nginx and HTTPS.

## Project Overview

This is a personal learning project built by following guided Flask, PostgreSQL, Docker and AWS lessons. It demonstrates the development and deployment process, including deployment troubleshooting. The initial API implementation is lesson-based; subsequent maintenance added error handling and automated tests.

## Technologies

| Technology | Purpose |
|---|---|
| Python / Flask | Backend REST API |
| PostgreSQL | Persistent task storage |
| Docker | Application containerization |
| Docker Compose | Multi-container management |
| AWS EC2 / Ubuntu | Cloud hosting |
| Nginx | Reverse proxy |
| DuckDNS | Public domain resolution |
| Certbot / Let's Encrypt | HTTPS certificates |
| GitHub | Source code and version control |

## Architecture

![Deployment architecture](docs/screenshots/Cloud%20Task%20Manager%20API%20Architecture.png)

DNS resolves the EC2 public IP; HTTPS requests go to Nginx, which proxies to the Flask container. See the [Mermaid diagram](docs/README.ja.md).

The Flask and PostgreSQL services run in separate containers on a Docker Compose network. PostgreSQL data is stored in a persistent Docker volume.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/healthz` | Check API and database health |
| GET | `/tasks` | Retrieve tasks |
| POST | `/tasks` | Create a task |

Invalid input returns HTTP 400 and a database failure returns JSON with HTTP 503. Authentication is **not implemented**. Keep this API private or restrict access at the reverse proxy; do not store real or sensitive task data.

## Run locally

Requirements: Git, Docker and Docker Compose v2. Use a private local development environment.

```bash
git clone https://github.com/htinaung137/cloud-task-manager-api.git
cd cloud-task-manager-api
cp .env.example .env
```

On Windows PowerShell, use `Copy-Item .env.example .env` instead of `cp`. Edit `.env` and set a private PostgreSQL password. Docker Compose supplies `DB_HOST=db` and `DB_PORT=5432` inside the backend container. If the host port 8080 is in use, add `API_HOST_PORT=8081` to `.env` and adjust the URLs below accordingly.

```bash
docker compose up --build -d
docker compose ps
curl http://127.0.0.1:8080/healthz
curl -X POST http://127.0.0.1:8080/tasks -H 'Content-Type: application/json' -d '{"title":"Learn Docker"}'
curl http://127.0.0.1:8080/tasks
```

The commands above use Bash syntax (Git Bash works on Windows). Use `docker compose down` to stop services while keeping the persistent database volume.

Expected health response when both services are running: `{"status":"ok","database":"ok"}`.

## Tests and CI

```bash
python -m venv .venv
# Bash: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Tests exercise HTTP routes through Flask's test client using a simulated database connection. GitHub Actions runs tests on pull requests and pushes to main; it does not deploy to AWS. Real PostgreSQL/Docker integration and live service availability are separate checks.

## Deployment evidence (historical screenshots)

- [Health check](docs/screenshots/healthcheck.png)
- [Create task](docs/screenshots/createataskusingpost.png)
- [List tasks](docs/screenshots/Retrievetasksusingget.png)
- [Docker Compose status](docs/screenshots/docker_compose.png)
- [Backend logs](docs/screenshots/backendlogs.png)

## Key Learning Outcomes

- Built a Flask REST API using Python.
- Integrated PostgreSQL using Psycopg.
- Created a custom Docker image with a Dockerfile.
- Used Docker Compose to manage multiple services.
- Deployed the application on AWS EC2.
- Configured Nginx reverse proxy routing.
- Connected a DuckDNS hostname and enabled HTTPS.
- Troubleshot port conflicts, Docker startup errors, and Nginx configuration issues.

## Future Improvements

- Add authentication and authorization.
- Extend automated tests with real PostgreSQL integration.
- Add a separately reviewed deployment pipeline.
- Configure monitoring and structured logging.
- Improve database migrations and backup procedures.

## Project Status

The initial cloud deployment was completed. Current live availability has not been independently verified. Automated route tests and test-only CI are included; authentication and further security improvements remain planned.
