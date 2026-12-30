from pathlib import Path

from fastapi import FastAPI

import bigram
import trigram

app = FastAPI(title="Arabic Tiny GPT")

# بندرّب النموذجين مرة وحدة لما يشتغل السيرفر، مش مع كل طلب
text = Path(__file__).with_name("data.txt").read_text(encoding="utf-8")
bigram_counts = bigram.train(text)
trigram_counts = trigram.train(text)


@app.get("/health")
def health():
    return {"status": "ok", "words": len(text.split())}


# TODO 30/12: POST /next-word
#   بيستقبل: text و temperature
#   بيرجّع: كل كلمة ممكنة واحتمالها
#   فكّري: شو بيرجع إذا الكلمة مش موجودة بالتدريب؟

# TODO 30/12: POST /generate
#   بيستقبل: model (bigram أو trigram) و start و length و temperature
#   بيرجّع: الجملة
#   فكّري: شو بيصير إذا temperature = 0 أو length = 1,000,000؟

# TODO 30/12: POST /generate/stream
#   نفس generate، بس بيبعت كلمة كلمة
