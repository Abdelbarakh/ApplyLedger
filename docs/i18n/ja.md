# ApplyLedger

開発中 · アーカイブ版

読み取り専用 Gmail または MBOX を取り込み、ローカル SQLite と Excel レポートで整理します。

## 課題
複数のメールスレッドやアカウントで応募状況を見失うことがあります。

## 解決策
ルールベースの分類と重複排除で Excel レポートを作成します。クラウドのメールDBは不要です。

## 検証
既存の7テストに合格し、合成データの Excel 出力に成功。Gmail と Windows は未検証。

## ローカル手順
依存関係をインストールし、合成データのデモを実行します。実メール不要。

`python -m pip install -r requirements.txt`

`python tracker.py demo`

## 制約とロードマップ
新しいローカル版の復元、OAuth、Windows、分類の検証。本番稼働は保証しません。
