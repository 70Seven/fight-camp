# FIGHT CAMP HTML の転送と復元

このブランチは転送用。公開版は main の index.html。Ver.242 の原本はこのブランチには含まれない。

約8MBの単一HTMLを送れない場合に使う。Python 3.8 以上の標準ライブラリで動く。ネットワーク接続は不要。HTML内のコードは実行しない。

## 送信側

```sh
python3 fc_delta.py pack mma-career-v242.html v242-delta
```

送信側に必要なファイルは fc_delta.py と対象のHTMLだけ。出力先は新規ディレクトリを指定する。v242-delta 内の manifest.json と全ての .b64 ファイルを同じフォルダ構成で転送する。各 .b64 は最大12,000文字。差分は暗号化されていないため、送信前に原本に個人データや認証情報が含まれないことを確認する。

## 受信側

基準ファイルは本リポジトリのコミット 7a2cce6644851d75c7765fcbbaec859ce60a6d8b の index.html。このブランチの初期 index.html も同一。変更後の main をそのまま使わない。

```sh
git show 7a2cce6644851d75c7765fcbbaec859ce60a6d8b:index.html > base-m2.html
python3 fc_delta.py unpack base-m2.html v242-delta mma-career-v242.html
```

基準ファイル、各パート、差分、復元した全体の SHA-256 とバイト数を確認してから新規ファイルに書き込む。既存ファイルへの上書きは行わない。最後に復元結果のハッシュと送信元の原本のハッシュを別途照合する。原本を archive/ver-242 に保存し、統合版と区別する。

## テスト

```sh
git show 458d74291028cb3f9d148bec1da366183740d89f:index.html > test-m1.html
python3 test_transfer.py base-m2.html test-m1.html
```

テストはPython 3.9以上。元データの完全復元、異なる基準版・欠落・破損の検出、改行と複数パートの処理を確認できる。

## 原本の保管後に M2 の演出を照合する

```sh
python3 merge_m2.py mma-career-v242.html
python3 merge_m2.py mma-career-v242.html --output candidate.html
python3 test_merge.py test-m1.html base-m2.html
```

1行目は照合のみ。2行目は新規ファイルに候補を保存する。3行目は基準版を使ったテスト。同じ処理が既にある場合や、対象行の変更・欠落があれば保存せずに止まる。その場合は該当箇所を個別に比較する。M1原本以外ではタイトル・版の表記・変更履歴を保持する。

このツールが検査するのはM2が直接変更する行と挿入位置。ほかのスクリプトによる上書きや、異なる処理で同じ効果を描画する場合は別途確認が必要。試合中の両選手の接触、技の成否、タップと離れる動作、決着カメラ、リプレイ、判定とセーブの動作を確認し、履歴と版を更新してから公開する。
