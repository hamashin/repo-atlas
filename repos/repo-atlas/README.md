# repo-atlas

🌐 公開リポジトリ

## 概要

非公開GitHubリポジトリのソースをローカルLLMで解析し、機密情報を除去した概要と構成図を毎日自動生成・公開する目録ツール。

## 仕組み

![repo-atlas の仕組み](architecture.svg)

## 主な機能

- GitHub API からリポジトリ一覧を取得し、追加・削除を自動反映
- 変更のあるリポジトリのみソースを取得して差分解析
- ローカルLLM (Ollama) で概要と構成を要約
- LLM が出力した構造データを Graphviz で SVG 構成図に変換
- IP アドレス・MAC アドレス・内部ホスト名・認証情報を除外・マスクし生成物を再検査
- Web サービスのスクリーンショットは Pull Request で人が追加

## 技術スタック

Python / podman / SQLite / Ollama / Jinja2 / Graphviz / gitleaks / Slack API / GitHub API

## 更新情報

- 最終更新日: 2026-12-25
- 最後にマージされた改修: 2026-12-25 画像の無いリポジトリに仕組み図を追加
- GitHub: https://github.com/hamashin/repo-atlas

---

[← 一覧に戻る](../../README.md) ・ このページは [repo-atlas](../../README.md) が自動生成しています。
