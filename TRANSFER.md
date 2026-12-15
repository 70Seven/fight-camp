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
