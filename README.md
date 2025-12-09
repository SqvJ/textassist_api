
# TextAssist API (Japanese tone & rewrite helper)

文章を入力すると、モードに応じて

- きつさ / 誤解リスク / 敬語 / 距離感 / ネガポジ などをスコア化
- モードごとの「言い換え候補」を返す

Python + FastAPI だけで動くシンプルなAPIです。
あとから Dify や iOS キーボードから叩けるようにすることを想定しています。

## インストール

```bash
pip install -r requirements.txt
```

## 起動

```bash
uvicorn app.main:app --reload --port 8787
```

ブラウザで

http://localhost:8787/docs

にアクセスすると、APIのテスト画面（Swagger UI）が開きます。
