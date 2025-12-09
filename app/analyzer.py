
import regex, pathlib

BASE = pathlib.Path(__file__).resolve().parents[1]
HARSH = [w.strip() for w in (BASE/"data/harsh_words_ja.txt").read_text(encoding="utf-8").splitlines() if w.strip()]
POS   = [w.strip() for w in (BASE/"data/positive_words_ja.txt").read_text(encoding="utf-8").splitlines() if w.strip()]
NEG   = [w.strip() for w in (BASE/"data/negative_words_ja.txt").read_text(encoding="utf-8").splitlines() if w.strip()]
AMB   = [w.strip() for w in (BASE/"data/ambiguous_words_ja.txt").read_text(encoding="utf-8").splitlines() if w.strip()]

def _count_contains(text: str, words: list[str]) -> int:
    return sum(text.count(w) for w in words)

def analyze_text(text: str, mode_name: str) -> dict:
    t = text.strip()
    length = len(t)
    # きつさ
    harsh_score = 0
    harsh_score += _count_contains(t, HARSH) * 20
    harsh_score += t.count("！") * 5
    harsh_score += t.count("!?") * 5
    if "?" in t and "！" in t:
        harsh_score += 5
    if "は？" in t or "何様" in t:
        harsh_score += 30
    # 語尾が断定的
    if t.endswith("だ") or t.endswith("だろ") or t.endswith("だよな"):
        harsh_score += 10
    harsh_score = max(0, min(100, harsh_score))

    # 誤解リスク
    mis = 0
    mis += _count_contains(t, AMB) * 15
    if length < 5:
        mis += 20
    if "ちゃんと" in t or "いつも" in t:
        mis += 10  # 責めているニュアンス
    mis = max(0, min(100, mis))

    # 敬語スコア（雑な簡易版）
    keigo_points = 0
    if any(x in t for x in ["です","ます","ございます","いたします","いただけます"]):
        keigo_points += 40
    if any(x in t for x in ["恐れ入ります","お手数おかけします","よろしくお願いいたします"]):
        keigo_points += 30
    if any(x in t for x in ["だよ","だな","じゃん","っす"]):
        keigo_points -= 30
    keigo_score = max(0, min(100, keigo_points + 50))

    # 距離感（仮スコア）
    distance = 50
    if any(x in t for x in ["さん","様","先輩","先生"]):
        distance += 20
    if any(x in t for x in ["ちゃん","くん","お前"]):
        distance -= 15
    if any(x in t for x in ["笑","w","ｗ","🤣","😂","笑った"]):
        distance -= 10
    distance = max(0, min(100, distance))

    # ネガポジ
    pos_count = _count_contains(t, POS)
    neg_count = _count_contains(t, NEG)
    if pos_count > neg_count:
        sentiment = "positive"
    elif neg_count > pos_count:
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return {
        "harshness": harsh_score,
        "misunderstanding": mis,
        "keigo": keigo_score,
        "distance": distance,
        "sentiment": sentiment,
        "length": length,
    }
