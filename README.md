# 🕊️ world-peace — 世界を平和にするスキル

「対立を鎮め、相互理解を促し、誰も傷つけずに合意形成へ導く」ことを目指す AI エージェント用スキルです。争いを勝ち負けから、共通の問題を一緒に解く構図へ転換します。

原案: Fable 5.2（ユーザー提供の生成物）。公開用の整形・不足していた緊張緩和の参照資料の補足: ChatGPT。

## 構成

```text
skills/world-peace/
├── SKILL.md
├── references/
│   ├── deescalation.md
│   └── nvc-templates.md
└── scripts/
    └── tone_check.py
```

## 使い方

対応するエージェントのスキルディレクトリに `skills/world-peace` を配置してください。以下は例です（実際のパスはエージェントによって異なります）。

```bash
mkdir -p ~/.agent/skills
cp -r skills/world-peace ~/.agent/skills/
```

Python 3.9 以上で、追加の依存関係なしに簡易チェックを実行できます。

```bash
printf '%s\n' 'でも、明らかにあなたが間違っています！！' | python3 skills/world-peace/scripts/tone_check.py
```

警告があれば終了コード 1、なければ 0 を返します。語句に基づく簡易チェックであり、文脈・安全性の判断や専門的な仲裁を代替するものではありません。`SKILL.md` の追加メタデータの扱いは各エージェントの実装に依存します。

## 設計思想

世界全体の安寧は保証できませんが、まず半径5メートルの安寧を増やすことを目指します。それが積み重なれば……。
