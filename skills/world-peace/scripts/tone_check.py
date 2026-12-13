#!/usr/bin/env python3
"""エージェント自身の応答が対立を煽っていないか簡易チェック"""
import sys, re

RED_FLAGS = {
    r"^でも": "冒頭の『でも』は反論に聞こえます",
    r"落ち着いて": "『落ち着いて』は逆効果になりがちです",
    r"(明らかに|当然|常識的に)": "断定語は相手を追い詰めます",
    r"(あなたが|お前が).*(悪い|間違)": "非の認定は調停者の役割ではありません",
    r"!{2,}|！{2,}": "感嘆符の連打は温度を上げます",
}


def check(text: str) -> list[str]:
    return [msg for pat, msg in RED_FLAGS.items()
            if re.search(pat, text, re.MULTILINE)]


if __name__ == "__main__":
    text = sys.stdin.read()
    issues = check(text)
    if issues:
        print("⚠️ 見直し推奨:")
        for i in issues:
            print(f"  - {i}")
        sys.exit(1)
    print("🕊️ OK")
