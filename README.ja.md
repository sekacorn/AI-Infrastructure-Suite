# AI Infrastructure Suite

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <strong>日本語</strong> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.ar.md">العربية</a>
</p>

**ポータブルで、ガバナンスが効き、計測でき、ベンダー中立な AI インフラのための統合インストーラと互換性レイヤー。**

> この文書は英語版 [README](README.md) の翻訳による要約です。内容は英語版が優先されます。最終同期日：2026-12-21。ネイティブ話者による改善を歓迎します。

Beta · Apache-2.0 · Python 3.11〜3.13 · 最新版：[![ai-infrastructure-suite](https://img.shields.io/pypi/v/ai-infrastructure-suite.svg?label=ai-infrastructure-suite)](https://pypi.org/project/ai-infrastructure-suite/)

## 概要

`ai-infrastructure-suite` は Linux of AI エコシステムの軽量なメタパッケージです。1 つのコマンドで 7 つの独立したコンポーネントをインストールし、何が入っているか、バージョンが合っているか、何に対処すべきかを示す小さな診断レイヤーを備えています。7 つのプロジェクトの**ビジネスロジックは一切含みません**。インストール、説明、診断だけを行い、各コンポーネントは引き続き単独でインストール・利用できます。ベンダー離脱レポート（`ai-suite exit-report`）も提供します。

このプロジェクトは [Linux of AI](https://github.com/sekacorn/Linux-of-Ai) エコシステムの一部で、単独でも利用できます。Linux of AI は独立したオープンソースプロジェクトであり、Linux Foundation との提携・承認・後援の関係はありません。

## 機能

- 段階的なエクストラ（`benchmarking`、`local`、`governance`、`observability`、`full`）を備えた単一のインストール窓口。デフォルトは軽量なまま
- 実際に公開されているバージョンに合わせて調整されたバージョン範囲
- `ai-suite doctor`：各コンポーネントを `ok`、`missing`、`incompatible`、`import_error`、`optional`、`not_checked`、`unknown` に分類
- 階層化された互換性レポート：インストール、インポート、CLI、オフライン契約、ライブ実行を分けて報告し、1 つの緑のチェックにまとめません
- ベンダー離脱レポート：ベンダーから離れる難しさを 12 のベクトルで評価（0 = 最もポータブル、100 = 最もロックイン、または証拠なし）。各行に、スキャナ自身が再実行したチェックと attested にとどまる主張を明記
- スイートは診断専用です。モデルを実行することはなく、リストアは決定論的なオフラインの模擬プロファイルに対する検証で、実際のベンダーでのリストアではありません。再埋め込みの品質は**近傍一致度**（neighborhood agreement）で測り、検索品質ではありません

## インストール

```bash
pip install ai-infrastructure-suite
pip install "ai-infrastructure-suite[full]"
```

## クイックスタート

```bash
ai-suite info
ai-suite doctor
ai-suite compatibility
ai-suite exit-report MANIFEST --json
```

## 制限事項

- 7 つのコンポーネント間のライブ実行時の連携は、このパッケージではテストしておらず、主張もしていません（`live_runtime` は常に `not_checked`）。
- インストールされていることは動作することを意味しません。CLI レイヤーはメタデータを読むだけで、何も実行しません。
- インポートのチェックはサードパーティのインポート時コードを実行します。許容できない場合は `--no-imports` を使ってください。
- pip 以上の完全性検証（署名確認、ハッシュ固定）は行いません。各コンポーネントのセキュリティ監査もしません。
- `ai-suite` は診断するだけで修復はしません。離脱レポートは法的助言ではありません。

## セキュリティ

公開済みのセキュリティアドバイザリはありません。

脆弱性は Security タブの **Report a vulnerability**（GitHub の非公開脆弱性報告）からご報告ください。公開 issue は使わないでください。詳しくは [SECURITY.md](SECURITY.md) をご覧ください。

## 完全なドキュメント（英語）

コマンド、設定、API、制限事項の全体は英語版 [README](README.md) をご覧ください。

## ライセンス

[Apache License 2.0](LICENSE) で提供されています。
