# auto-remediator

🔒 非公開リポジトリ

## 概要

Prometheus アラートや IDS/SIEM 検知を契機に、SSH で自動調査しローカル LLM で原因分析、Slack のスタンプ承認で復旧操作を行う障害対応自動化システム。

## 仕組み

![auto-remediator の仕組み](architecture.svg)

## 更新情報

- 最終更新日: 2026-12-25
- 最後にマージされた改修: 2026-12-25 Teleport サーバを 18.11.10 に上げ、VM の .env と quadlet を書き換えて再起動、bot の証明書の更新を確認済み

---

[← 一覧に戻る](../../README.md) ・ このページは [repo-atlas](../../README.md) が自動生成しています。
