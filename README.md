# BRAND ATLAS v0.2
ブランドを、色から読む。日本で馴染みのあるブランド候補の探索ツール。

## 起動・公開
`index.html` をブラウザで開けば動作します。現バージョンは外部ライブラリ・API・サーバー不要で、データと単色参考アイコンをHTMLに内包しています。公式出典の閲覧だけインターネット接続が必要です。

GitHub Pages: 新規リポジトリを作り、ZIPの中身をリポジトリ直下へアップロード。Settings → Pages → Source: Deploy from a branch → main / (root) → Save。公開前にロゴ・商標の利用条件を確認してください。まだ公開されていません。
公式説明: https://docs.github.com/ja/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

## 画面
- ロゴ図鑑：1,484件の検索、色・価格・性別・年齢・業界で絞り込み、並べ替え、24件ごとのページ移動。
- 二次元マップ：色系統、HSV、代表価格の対数、業界内価格帯、性別、年齢、業界を軸に指定。近接した点は件数で集約。必要な値が不明な点は除外し、件数を明示。カテゴリ軸は順序・距離の定量的意味を持たない。
- 統計分析：色、価格、性別、年齢、相対価格帯の分布、業界ごとの色構成。不明を母数に含む。全画面の絞り込み条件は共通。
- ブランド詳細：クリック・タップで理念の要約（公式リンク付き）、色、価格、ターゲットなどを表示。未収録の理念は検索リンク。

## データの状態（2026-12-10）
- 1,484ブランド・31業界。前回の編集選定データを使用。認知度の順位ではなく、表記や現行性は未個別確認。
- 参考アイコン146件：Simple Icons 14.9.0 由来の単色SVG。ロゴカラーとは区別。残りは名称のテキスト表示。公式カラー画像の取得済み件数は0。公開時の権利確認は未実施。
- 79ブランド：操作見本用の仮色・代表価格・相対価格帯・性別・年齢層。色は目視イメージの仮値で画像測定値ではない。価格は典型的な購入・利用単位を仮定した値で平均客単価ではない。年齢・性別は対象層の仮説であって購買データではない。一部年齢は不明。異業界の価格を比較する際には単位が異なる。実証分析には使わない。
- 10ブランド（9社）：公式情報を確認して理念・ミッションを短く要約。ユニクロ・GUは同じ親会社の理念。公式原文と要約は区別。出典と確認日を保存。
- 仮値は `sample_*` フィールドにだけ収録。チェックを外すと仮値を分析から除外。未知の値は null のまま。

## 更新方法
`brands.json` を更新し、ターミナルで `python3 build.py` を実行すると `index.html` を再生成します。Python標準ライブラリのみ使用。再生成したHTMLをGitHubにアップロードしてください。

主要データフィールド：
- `brand_id`, `brand_name`, `category`, `tier`: 固有ID、名前、業界、コア/候補。
- `dominant_hex`, `secondary_hex`, `hue_deg`, `saturation_pct`, `value_pct`, `color_analysis_status`: 測定済み色彩。UIのHSVは主色HEXから計算する。主色は #RRGGBB 形式。背景や透過領域を除外する測定基準を決めてから更新。
- `price_yen`, `price_unit`, `price_level`, `price_source`: 代表価格（円・非負数）、購入単位、業界内相対価格帯（整数1〜5）、出典URL。実際の客単価と区別。
- `target_gender`: 女性寄り / 共通 / 男性寄り。`target_age`: 10歳未満 / 10–29歳 / 20–39歳 / 30–49歳 / 40–59歳 / 50歳以上 / 幅広い / 不明。分類方法を `target_source` の出典に明記。重なる年齢区間はカテゴリ扱い。未知は null。
- `philosophy`, `philosophy_company`, `philosophy_type`, `philosophy_source`, `philosophy_reviewed`: 理念要約、主体、理念区分、公式出典URL、確認日。
- `official_logo_path`: 許諾確認した公式画像の相対パス（例 `logos/B0002.svg`）。画像を同じパスに配置、`logo_status` を `verified_official` に変更、`official_logo_source_url` と `rights_status` を記録。外部URLを直接ロゴとして埋め込まない。公式画像追加後は単体HTMLではなく画像フォルダも一緒に配布すること。
- `reference-icons.json`: オフライン表示用の単色参考アイコン（base64）。

参照元： https://github.com/simple-icons/simple-icons/tree/14.9.0/icons / https://github.com/simple-icons/simple-icons/blob/develop/DISCLAIMER.md
商標・ロゴの権利は各権利者に帰属。参考アイコンの収録が利用許諾を意味するわけではありません。

## v0.2 追加機能
画像あり優先表示・画像ありのみの切替、Wikimedia Commons APIによる表示中最大24件の候補検索、詳細で出典・ライセンス・作者の表記を確認する機能を追加。候補検索は利用者操作で開始し、閲覧中のメモリのみ保持します。候補は未確認で、誤一致や旧版があり得ます。色彩等のデータベースには反映しません。公開利用に先立ち個別画像の権利確認が必要です。API応答を模擬してブラウザ動作を確認しましたが、作業環境の通信制約により実API・画像の取得成功率は未検証です。公開済みサイトの変更は index.html を置き換えれば反映されます。将来の再生成には template.html も更新してください。
