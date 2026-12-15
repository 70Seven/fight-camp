# 222-M14 LANDING FLOW — 候補・公開保留 (2026-12-16)

Base main: cb79152cd14ff694259849f3b8f689c6b026b27d (222-M13). M13 is archived and deployed; Pages exact SHA check run 49652275481 succeeded.
Reconstruct: python3 build_m14.py index.html mma-career-v222-M14.html
Candidate bytes 7875879, SHA-256 a244e1b5b513f648aa705bca99de22cb16ce8d9f609c2c76128601212d4235a5, Git blob 3da431126176f16f5d1a8d3e04ede1b5840d80fc.

- 着地開始時のフレーム間隔でsettle時間を固定する。低fpsでは3フレーム分を確保（上限200ms）、通常fpsでは元の時間を維持。新規技・立ち上がり・決着に制御を渡す条件は維持。
- Chromium 390×844 / 320×568、左右、1/4倍速、60/30/15fps相当、24条件のM13再試験とM14比較。最終HP/ST/距離/上下位置24条件一致。着地後の条件最大値（正規化座標）60fps 1.497→1.862、30fps 2.191→2.118、15fps 5.487→3.492。15fpsでは8条件中7条件改善。時刻にばらつきがあり、60fpsの実装上の変更はないが、観測値悪化の原因未確定。全体の見た目改善を保証しないためM14公開保留。
- メモリ保存代替でM13新規登録→M14セーブ復元、両画面8能力・週・名前一致、ジャブ敵HP100→93.5、自ST100→93、終了、JS例外なし。ネイティブlocalStorage試験はlocalhostアクセスERR_BLOCKED_BY_ADMINISTRATORで中止。乱数固定・AI時計停止を用いた比較。公式戦、計量、怪我、iPhone実機、全モーション目視は未再検証。
- V242原本は今回も作業領域、会話/ライブラリ検索、GitHubの242ブランチ検索に該当なし。容量/SHA-256不明、転送0パート、未統合。fc_delta.pyのGit blob SHAは指定と一致、原本なしで実行せず。
- 次回: M13を正本とし、M14候補の低fps着地と60fps再現性を追加検証。数値の改善だけで公開しない。
