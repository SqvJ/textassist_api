
from .modes import get_mode

def _with_suffix(text: str, suffix: str) -> str:
    t = text.strip()
    while t.endswith(("。","！","!","？","?")):
        t = t[:-1]
    return t + suffix

def generate_suggestions(text: str, mode_name: str, analysis: dict) -> list[dict]:
    mode = get_mode(mode_name)
    suggestions: list[dict] = []

    if mode.name in ["友達","一般会話","SNS","家族","恋愛"]:
        suggestions.append({
            "label": "自然",
            "text": _with_suffix(text, "！" if "？" not in text else "")
        })
        suggestions.append({
            "label": "柔らかい",
            "text": _with_suffix(text, "、また都合のいい時に教えてくれたら嬉しい！")
        })
    elif mode.name == "上司":
        s1 = f"お疲れ様です。{text.strip()} よろしくお願いいたします。"
        s2 = f"お世話になっております。{text.strip()}。ご確認のほどよろしくお願いいたします。"
        suggestions.append({"label": "ビジネス", "text": s1})
        suggestions.append({"label": "より丁寧", "text": s2})
    elif mode.name == "メール":
        s1 = f"お世話になっております。\n\n{text.strip()}。\n\n引き続きよろしくお願いいたします。"
        s2 = f"いつもお世話になっております。\n{text.strip()}につきまして、ご確認いただけますと幸いです。"
        suggestions.append({"label": "メール基本形", "text": s1})
        suggestions.append({"label": "丁寧依頼", "text": s2})
    elif mode.name == "謝罪":
        s1 = f"この度は{_with_suffix(text, '。')}ご迷惑をおかけしてしまい、大変申し訳ございません。"
        s2 = f"{_with_suffix(text, '。')}今後同じことが起こらないよう、十分に注意いたします。"
        suggestions.append({"label": "謝罪＋原因", "text": s1})
        suggestions.append({"label": "謝罪＋再発防止", "text": s2})
    elif mode.name == "NVC":
        s1 = f"{_with_suffix(text, '。')} そう感じている自分がいることをまず伝えたいです。"
        s2 = f"{_with_suffix(text, '。')} どうしたらお互いにとって良い形になるか、一緒に考えられたら嬉しいです。"
        suggestions.append({"label": "気持ちの共有", "text": s1})
        suggestions.append({"label": "共同解決", "text": s2})
    elif mode.name == "急ぎ":
        s1 = f"恐れ入りますが、{_with_suffix(text, '。')} 可能であればお早めにご対応いただけますと幸いです。"
        s2 = f"{_with_suffix(text, '。')} 大変恐縮ですが、優先してご確認いただけますでしょうか。"
        suggestions.append({"label": "丁寧に急ぐ", "text": s1})
        suggestions.append({"label": "強めに急ぐ", "text": s2})
    elif mode.name == "短文化":
        short = text.strip()
        if len(short) > 30:
            short = short[:28] + "…"
        suggestions.append({"label": "短く", "text": short})
        suggestions.append({"label": "さらに短く", "text": short[:20] + "…" if len(short) > 20 else short})
    elif mode.name == "長文化":
        s1 = f"{_with_suffix(text, '。')} その点について、少し詳しく説明させてください。"
        s2 = f"{_with_suffix(text, '。')} 背景としてはこのような経緯があります。"
        suggestions.append({"label": "説明を追加", "text": s1})
        suggestions.append({"label": "背景を追加", "text": s2})
    elif mode.name == "敬語チェック":
        s1 = f"{text.strip()} よろしくお願いいたします。"
        s2 = f"お世話になっております。{text.strip()}。どうぞよろしくお願いいたします。"
        suggestions.append({"label": "丁寧", "text": s1})
        suggestions.append({"label": "ビジネス敬語寄せ", "text": s2})
    else:
        suggestions.append({"label": "そのまま", "text": text})

    return suggestions
