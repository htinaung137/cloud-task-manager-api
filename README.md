# Cloud Task Manager API

A cloud-hosted REST API built with Python Flask and PostgreSQL, containerized with Docker Compose, and deployed on AWS EC2 using Nginx and HTTPS.

## Project Overview

This is a personal learning project built by following guided Flask, PostgreSQL, Docker and AWS lessons, with Codex assistance. It demonstrates the development and deployment process, including deployment troubleshooting. The initial API implementation is lesson-based; the subsequent review fixes and tests were also AI-assisted.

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
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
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

Japanese

# Cloud Task Manager API

## プロジェクト概要

Python（Flask）とPostgreSQLを使用したタスク管理REST APIを開発し、Docker Composeでコンテナ化してAWS EC2上にデプロイした個人学習プロジェクトです。教材に沿って実装し、Codex の補助も利用しました。その後の修正・テスト追加も AI の補助を受けています。

Nginxによるリバースプロキシ、DuckDNSによる名前解決、CertbotによるHTTPS通信を構成しました。

## 開発目的

クラウドエンジニアおよびDevOpsエンジニアに必要な、アプリケーション開発からコンテナ化、クラウド環境へのデプロイまでの一連の流れを実践的に理解することを目的としています。

## 使用技術

- バックエンド：Python、Flask
- データベース：PostgreSQL
- コンテナ：Docker、Docker Compose
- クラウド：AWS EC2（Ubuntu）
- Webサーバー：Nginx
- DNS：DuckDNS
- HTTPS：Certbot、Let's Encrypt
- バージョン管理：Git、GitHub

## システム構成

クライアント → DNS → AWS EC2 → Nginx → Flask API → PostgreSQL

## 工夫した点

FlaskとPostgreSQLを別々のコンテナで構築し、Docker Composeの内部ネットワークを利用して通信させました。

また、データベースの永続化にはDocker Volumeを使用し、コンテナを再作成してもデータを保持できる構成にしました。

## 発生した課題と解決方法

**ポート競合**

既存のアプリケーションがポート8080を使用していたため、新しいアプリケーションの起動に失敗しました。Docker Composeのポート設定を見直し、ホスト側のポートを8081に変更することで解決しました。

**Nginxの設定エラー**

シンボリックリンクの参照先ファイルが存在せず、設定テストに失敗しました。設定ファイルを正しい場所に作成し、`nginx -t`で確認してから再読み込みを行いました。

## 今後の改善予定

API の自動テストとテスト実行用の GitHub Actions を追加しました。認証機能、実際の PostgreSQL を使う結合テスト、監視機能などは今後の改善予定です。認証は未実装のため、実データや個人情報を登録しないでください。
