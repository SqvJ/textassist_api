
from dataclasses import dataclass

@dataclass
class ModeConfig:
    name: str
    key: str
    target_min_len: int
    target_max_len: int
    prefer_keigo: int      # 0〜3
    prefer_distance: int   # 1〜3 (1=近い,3=遠い)
    allow_emoji: bool
    soften_level: int      # 1〜3 どれだけ柔らかくするか

MODES = {
    "友達": ModeConfig("友達", "friend", 5, 80, 0, 1, True, 2),
    "一般会話": ModeConfig("一般会話", "neutral", 5, 120, 1, 2, False, 2),
    "上司": ModeConfig("上司", "boss", 20, 200, 3, 3, False, 3),
    "恋愛": ModeConfig("恋愛", "love", 5, 120, 1, 2, True, 3),
    "謝罪": ModeConfig("謝罪", "apology", 10, 200, 3, 3, False, 3),
    "SNS": ModeConfig("SNS", "sns", 5, 140, 0, 2, True, 2),
    "家族": ModeConfig("家族", "family", 5, 120, 1, 1, True, 2),
    "メール": ModeConfig("メール", "mail", 30, 300, 3, 3, False, 2),
    "NVC": ModeConfig("NVC", "nvc", 10, 200, 2, 2, False, 3),
    "急ぎ": ModeConfig("急ぎ", "urgent", 10, 160, 2, 3, False, 2),
    "短文化": ModeConfig("短文化", "shorten", 1, 60, 1, 2, True, 1),
    "長文化": ModeConfig("長文化", "lengthen", 40, 400, 2, 3, False, 2),
    "敬語チェック": ModeConfig("敬語チェック", "keigo_check", 5, 200, 3, 3, False, 0),
}

def get_mode(name: str) -> ModeConfig:
    return MODES.get(name, MODES["一般会話"])
