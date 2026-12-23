# repo-atlas

hamashin の GitHub リポジトリ (大半は非公開) が、それぞれ何をしているかをまとめた目録です。
このページと `repos/` 以下のページは、本リポジトリの仕組みで **毎日 1 回自動生成** されています。

## このリポジトリの仕組み

- 毎朝、自宅サーバー上のコンテナが GitHub API で自分のリポジトリ一覧を取得します。新しいリポジトリは自動で追加し、削除されたリポジトリは自動で取り除きます。
- 前回から変更のあったリポジトリだけソースを取得し、**ローカルで動かしている LLM (Ollama)** で概要と構成を要約します。外部の AI サービスにソースは送りません。
- 構成図は、LLM が出力した構造データを Graphviz で描画したものです。
- 公開前に IP アドレス・MAC アドレス・内部ホスト名・認証情報などを除外・マスクし、生成物を再検査します。検出された場合は、そのリポジトリの更新を見送ります。
- Web サービスのスクリーンショットは自動では撮らず、人が中身を確認した画像だけを Pull Request で追加します。
- 生成物は bot が main に直接 push します。処理ロジックの変更は Pull Request で行います。

詳しくは [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) を参照してください。

## リポジトリ一覧

33 件 (最終生成: 2026-12-24 08:45 JST)

| リポジトリ | 概要 | 最終更新日 | 最後にマージされた改修 |
|---|---|---|---|
| [repo-atlas](repos/repo-atlas/) 🌐 | 非公開GitHubリポジトリのソースをローカルLLMで解析し、機密情報を除去した概要と構成図を毎日自動生成・公開する目録ツール。 | 2026-12-24 | 2026-12-24 Web サービスのスクリーンショット掲載と通知手順を追加 |
| [choukan-infra](repos/choukan-infra/) 🔒 | 自宅ラボ向けの私用新聞を毎朝6時に自動発行するインフラ。 | 2026-12-24 | 2026-12-23 段の実行中判定と install.sh の細部を修正 |
| [l04c-cm7](repos/l04c-cm7/) 🌐 | Optimus chat L-04C CFW | 2026-12-24 | なし |
| [claude-memory](repos/claude-memory/) 🔒 | Claude Code のメモリーを毎日バックアップし、秘密情報の混入を防ぐ。 | 2026-12-24 | 2026-12-24 memory: 2026-12-24 03:17:03 (4 ファイル) |
| [auto-remediator](repos/auto-remediator/) 🔒 | Prometheus アラートを契機に SSH で障害調査し、ローカル LLM で原因分析、Slack スタンプ承認で復旧する自動運用システム。 | 2026-12-23 | 2026-12-23 朝刊インフラ向けに読み取り専用のGET /api/v1/eventsを追加 |
| [home-portal](repos/home-portal/) 🔒 | 家の中だけで使う家族向けポータル。天気・交通・カメラ・サーバー状況を1枚の画面に集約する。 | 2026-12-23 | 2026-12-23 ポータルに朝刊インフラへのタブとよく使うページへのリンクを追加 |
| [homelab-siem](repos/homelab-siem/) 🔒 | 自宅ラボのログを Wazuh で一元管理し、危険な事象をローカル LLM で分析して Slack に通知する仕組み。 | 2026-12-23 | 2026-12-23 news_ro ユーザーを .env で管理し恒久化 |
| [touring-app](repos/touring-app/) 🔒 | 出発地・時間・行き方・天気からツーリングの行き先候補を出し、行程と天気をつけ、Google マップで開ける Web アプリ。 | 2026-12-23 | 2026-12-18 v1.9.0リリース：質問飛ぶバグ修正、検索待ち表示追加、スポット表取り込み |
| [sim-manager](repos/sim-manager/) 🔒 | MNP管理.xlsxのSIM契約・割賦管理をWebアプリ化し、契約一覧や名義×回線系統の集計、最短解約日などを確認・編集できるようにする。 | 2026-12-20 | 2026-12-20 favicon追加、再配備時の80番の古いIP参照とquadlet HealthCmdの%%修正 |
| [resume](repos/resume/) 🌐 | YAMLで管理した職務経歴から静的サイトを自動生成し、GitHub Pagesで公開する。 | 2026-12-16 | 2026-12-16 水力発電2次開発の期間表示を継続中に変更し、毎月再ビルドのスケジュールを追加 |
| [local-llm-stack](repos/local-llm-stack/) 🔒 | mac-mini上でpodmanによりSearXNGとOpen WebUIを常駐させ、ローカルLLM(Ollama)のウェブ検索基盤とチャットUIを提供する。 | 2026-12-14 | 2026-12-14 start.sh に外付けディスクマウント待ちと失敗時通知を追加 |
| [it-consult-profile](repos/it-consult-profile/) 🔒 | IT導入相談の自己紹介資料をWeb・文書・パワポで生成する。 | 2026-12-11 | 2026-12-11 パワポの PDF を追加 |
| [local-llm-mcp](repos/local-llm-mcp/) 🔒 | ローカルLLMで要約・回答だけ返すMCPサーバー。守るフォルダの直接読み取りを止めるガード付き。 | 2026-12-08 | 2026-12-08 ガード: 守るフォルダーの中身を直接読むのを止めるフック |
| [iptvrec](repos/iptvrec/) 🔒 | M3UリストからIPTVをブラウザで視聴・録画し、EPG連携でスケジュール管理するWebアプリ。 | 2026-12-07 | 2026-03-05 READMEに画像付き操作マニュアルを追加 |
| [home-netmap](repos/home-netmap/) 🔒 | 自宅LANのネットワーク構成図と機器一覧を自動生成し、VM/CTやホストの稼働状態・接続関係を可視化する。 | 2026-12-06 | 2026-12-06 netmap: 構成変更を検出 |
| [homelab-vault](repos/homelab-vault/) 🔒 | 自宅環境のパスワード管理と、AIエージェントが秘密情報を見ずに利用するための仲介基盤を提供する。 | 2026-12-02 | 2026-12-02 承認ダイアログを廃止し、Slack に操作記録を送信する機能を追加 |
| [homelab-energy](repos/homelab-energy/) 🔒 | スマートプラグとサーバーの電力データを収集し、Home Assistant経由でPrometheusに蓄積して電気代を可視化する。 | 2026-11-19 | 2026-11-19 ダッシュボードパネルの名称を統一し、再実行時の位置・サイズ・タイトルの保持機能を追加 |
| [stackchan-zundamon](repos/stackchan-zundamon/) 🔒 | PrometheusアラートやSlack投稿、気象・地震情報をM5Stack機器でVOICEVOX音声として読み上げるシステム。 | 2026-11-15 | 2026-11-15 voicevoxのヘルスチェックをbashの/dev/tcpに修正 |
| [homelab-teleport](repos/homelab-teleport/) 🔒 | 自宅環境のSSH接続をTeleportの短命証明書認証に置き換え、固定鍵のリスクを低減する。 | 2026-11-11 | 2026-10-19 バージョンを20261019155240に更新 |
| [camrec](repos/camrec/) 🔒 | 監視カメラの映像をブラウザでリアルタイム表示し、指定カメラの録画データをNASへ自動保存するシステム。 | 2026-11-11 | 2026-06-22 RTSPリレーのハング防止にタイムアウトを追加 |
| [home-heartbeat](repos/home-heartbeat/) 🔒 | 自宅サーバの死活監視を、外部サービスへの定期送信のみで実現する。受信ポートを開けずにダウンを検知できる。 | 2026-10-20 | 2026-10-20 Healthchecks.io による push 型死活監視機能を追加 |
| [netmap](repos/netmap/) 🔒 | LAN内の機器情報をSSH・SNMP等で自動収集し、構成図と機器一覧を定期生成するツール。 | 2026-10-19 | 2026-10-19 tbot を 18.11.4 に更新 |
| [catchall-mail-notifier](repos/catchall-mail-notifier/) 🔒 | 独自ドメイン宛のメールを事前設定なしで受信し、Slack通知や管理者への転送を自動化するCloudflare Email Workerです。 | 2026-10-14 | 2026-10-14 catch-all 受信と Slack 通知を行う Worker を追加 |
| [ascon_at08](repos/ascon_at08/) 🔒 | ASCON AT-08 タブレットで Ubuntu を安定動作させるためのブートローダ置換と画面表示修正スクリプト集。 | 2026-10-12 | 2026-10-06 セットアップ手順の記録を追加 |
| [claude-diary-pages](repos/claude-diary-pages/) 🔒 | Claude Code による開発セッションのログを Markdown 形式で保存し、静的サイトジェネレーターで検索可能な日記サイトとして公開するリポジトリです。 | 2026-09-29 | 2026-09-29 2026-09-29 の日記を追加 |
| [chime2slack](repos/chime2slack/) 🔒 | ドアホンの点灯を検知してカメラ画像を撮影し、Slackに通知するシステム。 | 2026-02-27 | 2026-02-27 音声通知を廃止し、ファイルアップロードAPIに変更 |
| [camera_viewer](repos/camera_viewer/) 🔒 | RTSP対応カメラ4台の映像をHLS変換し、ブラウザで2×2グリッド表示する監視システム。 | 2025-12-12 | 2025-12-12 READMEのMarkdownリンク形式を修正 |
| [aws_utils_scripts](repos/aws_utils_scripts/) 🔒 | AWS環境の保守・監視を効率化するため、アラーム集計やRDSスナップショット検証、設定値のドキュメント化を行うスクリプト群。 | 2025-12-08 | 2025-12-08 sendmailのメールアドレス設定を更新 |
| [wifi-watchdog](repos/wifi-watchdog/) 🔒 | ラズパイ上のWi-Fi接続状態を監視し、連続失敗時に自動で無線インターフェースを再起動する仕組みを提供します。 | 2025-09-10 | 2025-09-10 READMEにインストール手順を追加 |
| [docker-memo](repos/docker-memo/) 🔒 | Apache Tomcat 9 を Java 21 環境で実行するための Docker イメージを構築し、Web アプリケーションのデプロイ基盤を提供する。 | 2025-06-25 | 2025-06-25 メモファイルとTomcatコンテナ設定を追加 |
| [ansible_trashbox](repos/ansible_trashbox/) 🔒 | Raspberry PiやLinuxサーバーの初期設定、更新、監視エージェント導入をAnsibleで自動化するプレイブック集。 | 2024-03-26 | 2024-03-26 初期コミットを追加 |
| [aws_utils_lambda](repos/aws_utils_lambda/) 🔒 | AWS環境の監視・保守・デプロイを支援するLambda関数群。アラート通知やDB操作、CI/CD承認を自動化し運用負荷を軽減する。 | 2024-03-26 | 2024-03-26 Lambda関数を追加 |
| [cloudformation-util-master](repos/cloudformation-util-master/) 🔒 | AWS環境の構築と運用効率化を支援するCloudFormationテンプレート集。VPC設計からコスト削減、ログ管理、通知までを標準化し、複数プロジェクトで再利用可能にする。 | 2024-03-26 | 2024-03-26 CloudFormation用ユーティリティの初期コミットを追加 |

🔒 非公開 / 🌐 公開 / 🗄️ アーカイブ済み

## 画面イメージ

Web サービスの画面です。非公開のサービスはダミーデータで撮影しています。

| | | |
|:---:|:---:|:---:|
| [<img src="screenshots/choukan-infra.png" width="260" alt="choukan-infra の画面">](repos/choukan-infra/)<br>choukan-infra | [<img src="screenshots/home-portal.png" width="260" alt="home-portal の画面">](repos/home-portal/)<br>home-portal | [<img src="screenshots/touring-app.png" width="260" alt="touring-app の画面">](repos/touring-app/)<br>touring-app |
| [<img src="screenshots/sim-manager.png" width="260" alt="sim-manager の画面">](repos/sim-manager/)<br>sim-manager | [<img src="screenshots/resume.png" width="260" alt="resume の画面">](repos/resume/)<br>resume | [<img src="screenshots/local-llm-stack.png" width="260" alt="local-llm-stack の画面">](repos/local-llm-stack/)<br>local-llm-stack |
| [<img src="screenshots/it-consult-profile.png" width="260" alt="it-consult-profile の画面">](repos/it-consult-profile/)<br>it-consult-profile | [<img src="screenshots/iptvrec.png" width="260" alt="iptvrec の画面">](repos/iptvrec/)<br>iptvrec | [<img src="screenshots/homelab-energy.png" width="260" alt="homelab-energy の画面">](repos/homelab-energy/)<br>homelab-energy |
| [<img src="screenshots/camrec.png" width="260" alt="camrec の画面">](repos/camrec/)<br>camrec | [<img src="screenshots/netmap.png" width="260" alt="netmap の画面">](repos/netmap/)<br>netmap | [<img src="screenshots/claude-diary-pages.png" width="260" alt="claude-diary-pages の画面">](repos/claude-diary-pages/)<br>claude-diary-pages |
| [<img src="screenshots/camera_viewer.png" width="260" alt="camera_viewer の画面">](repos/camera_viewer/)<br>camera_viewer |
