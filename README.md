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

38 件 (最終生成: 2027-01-02 08:06 JST)

| リポジトリ | 概要 | 最終更新日 | 最後にマージされた改修 |
|---|---|---|---|
| [claude-memory](repos/claude-memory/) 🔒 | Claude Code のメモリーを毎日自動でバックアップし、秘密情報の混入を防ぐためのリポジトリ。 | 2027-01-02 | 2027-01-02 memory: 2027-01-02 03:17:06 (5 ファイル) |
| [homelab-siem](repos/homelab-siem/) 🔒 | 自宅ラボ全体のログを Wazuh で統合管理し、危険な事象をローカル LLM で分析して Slack に通知する仕組み。 | 2027-01-01 | 2027-01-01 llm-web を Wazuh の監視対象に追加 |
| [local-llm-stack](repos/local-llm-stack/) 🔒 | ローカル LLM (Ollama) を使うためのウェブ検索基盤 SearXNG とチャット UI Open WebUI を podman で構築・運用する。 | 2027-01-01 | 2027-01-01 SearXNG と Open WebUI を Proxmox CT へ移行 |
| [home-portal](repos/home-portal/) 🔒 | 家庭内LANで家族が1枚の画面から天気・交通・カメラ・サーバー状況を確認できるポータル。 | 2027-01-01 | 2027-01-01 Open WebUI のリンク変更と SearXNG の追加 |
| [mimamori-button](repos/mimamori-button/) 🌐 | 離れて暮らす親がボタンを押すと親族のLINEに緊急連絡が届く見守りシステム。返答がなければ再通知し、返答はボタン画面に表示する。 | 2027-01-01 | 2027-01-01 充電中の表示と紹介動画を追加 |
| [choukan-infra](repos/choukan-infra/) 🔒 | 自宅ラボ向けの私用新聞を毎朝6時に自動発行するインフラ。 | 2027-01-01 | 2026-12-23 段の実行中判定と install.sh の細部を修正 |
| [repo-atlas](repos/repo-atlas/) 🌐 | 非公開GitHubリポジトリのソースをローカルLLMで解析し、機密情報を除去した概要と構成図を毎日自動生成・公開する目録ツール。 | 2027-01-01 | 2026-12-25 画像の無いリポジトリに仕組み図を追加 |
| [mac-mini-llm](repos/mac-mini-llm/) 🔒 | mac-mini の Ollama で動くローカル LLM のモデル更新・設定を自動化するスクリプト群。 | 2026-12-29 | 2026-12-06 固定の別名 local-llm:latest を追加し、モデル入れ替え時のクライアント設定変更を不要に |
| [l04c-linux](repos/l04c-linux/) 🔒 | docomo L-04C の中で Linux を動かし、ブラウザー・Teleport・Tailscale を使うための一式。 | 2026-12-25 | 2026-12-25 L-04C で Linux を動かす一式を追加 |
| [l04c-web](repos/l04c-web/) 🔒 | L-04C(Android 2.3)でHTTPS画面を使うための中継と専用アプリ。 | 2026-12-25 | 2026-12-25 Tailscale 対応を追加 |
| [homelab-teleport](repos/homelab-teleport/) 🔒 | 自宅ラボの SSH を Teleport の短命証明書に置き換え、固定鍵を廃止する。 | 2026-12-25 | 2026-12-25 Teleport を 19.1.0 に上げ、クライアントの自動更新を有効化 |
| [netmap](repos/netmap/) 🔒 | LAN内の機器をSSH・Proxmox・SNMP・ARPスキャンで自動収集し、ネットワーク構成図(SVG)と機器一覧(Markdown)を定期的に生成・公開するツール。 | 2026-12-25 | 2026-12-25 tbot を 19.1.0 に上げ、bound_keypair の参加し直し手順を追記 |
| [auto-remediator](repos/auto-remediator/) 🔒 | Prometheus アラートを契機に SSH で障害調査し、ローカル LLM で原因分析して Slack に報告、スタンプ承認で復旧する仕組み。 | 2026-12-25 | 2026-12-25 tbot を 19.1.0 に上げ、Teleport サーバとの整合性を保つ |
| [touring-app](repos/touring-app/) 🔒 | 出発地・時間・行き方・天気からツーリングの行き先候補を出し、行程と天気をつけて Google マップで開ける Web アプリ。 | 2026-12-25 | 2026-12-25 v1.11.0リリース：仲間に予定を渡す機能とcompose.yamlの重複キー修正 |
| [homelab-energy](repos/homelab-energy/) 🔒 | 自宅の電力計データを Home Assistant に集め、Prometheus と Grafana で電気代を可視化する。 | 2026-12-25 | 2026-12-25 Home Assistant を 2026.12.3 に上げ、CT 121 の HA_IMAGE と quadlet の Image を更新 |
| [l04c-cm7](repos/l04c-cm7/) 🌐 | 2011年発売の docomo L-04C を CyanogenMod 7（Android 2.3.7）で再利用するためのROMと手順。電話・SMS・GPS を外し、Wi-Fi と SSH が使える小型端末として使う。 | 2026-12-24 | 2026-12-24 READMEにUSBドライバーと端末側ドライバーの入手先・ファイル名を追加 |
| [kindle-panel](repos/kindle-panel/) 🔒 | Kindle Fire 7 を Home Assistant の壁掛けパネルにするための adb 設定スクリプト。 | 2026-12-24 | 2026-12-24 使わなくなった削除リストを外す |
| [sim-manager](repos/sim-manager/) 🔒 | MNP管理.xlsxのSIM契約・割賦管理をWebアプリ化し、契約一覧や名義×回線系統の集計、最短解約日などを確認・編集できるようにする。 | 2026-12-20 | 2026-12-20 favicon追加、再配備時の80番の古いIP参照とquadlet HealthCmdの%%修正 |
| [resume](repos/resume/) 🌐 | YAMLで管理した職務経歴から静的サイトを自動生成し、GitHub Pagesで公開する。 | 2026-12-16 | 2026-12-16 水力発電2次開発の期間表示を継続中に変更し、毎月再ビルドのスケジュールを追加 |
| [it-consult-profile](repos/it-consult-profile/) 🔒 | IT導入相談の自己紹介資料をWeb・文書・パワポで生成する。 | 2026-12-11 | 2026-12-11 パワポの PDF を追加 |
| [local-llm-mcp](repos/local-llm-mcp/) 🔒 | ローカルLLMで要約・回答だけ返すMCPサーバー。守るフォルダの直接読み取りを止めるガード付き。 | 2026-12-08 | 2026-12-08 ガード: 守るフォルダーの中身を直接読むのを止めるフック |
| [iptvrec](repos/iptvrec/) 🔒 | M3UリストからIPTVをブラウザで視聴・録画し、EPG連携でスケジュール管理するWebアプリ。 | 2026-12-07 | 2026-03-05 READMEに画像付き操作マニュアルを追加 |
| [home-netmap](repos/home-netmap/) 🔒 | 自宅LANのネットワーク構成図と機器一覧を自動生成し、VM/CTやホストの稼働状態・接続関係を可視化する。 | 2026-12-06 | 2026-12-06 netmap: 構成変更を検出 |
| [homelab-vault](repos/homelab-vault/) 🔒 | 自宅環境のパスワード管理と、AIエージェントが秘密情報を見ずに利用するための仲介基盤を提供する。 | 2026-12-02 | 2026-12-02 承認ダイアログを廃止し、Slack に操作記録を送信する機能を追加 |
| [stackchan-zundamon](repos/stackchan-zundamon/) 🔒 | PrometheusアラートやSlack投稿、気象・地震情報をM5Stack機器でVOICEVOX音声として読み上げるシステム。 | 2026-11-15 | 2026-11-15 voicevoxのヘルスチェックをbashの/dev/tcpに修正 |
| [camrec](repos/camrec/) 🔒 | 監視カメラの映像をブラウザでリアルタイム表示し、指定カメラの録画データをNASへ自動保存するシステム。 | 2026-11-11 | 2026-06-22 RTSPリレーのハング防止にタイムアウトを追加 |
| [home-heartbeat](repos/home-heartbeat/) 🔒 | 自宅サーバの死活監視を、外部サービスへの定期送信のみで実現する。受信ポートを開けずにダウンを検知できる。 | 2026-10-20 | 2026-10-20 Healthchecks.io による push 型死活監視機能を追加 |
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
