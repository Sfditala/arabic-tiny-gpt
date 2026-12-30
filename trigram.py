import random
from collections import Counter, defaultdict
from pathlib import Path


# زي bigram.py، بس المفتاح آخر كلمتين مع بعض (tuple) بدل كلمة وحدة
def train(text):
    words = text.split()
    counts = defaultdict(Counter)
    for i in range(len(words) - 2):
        key = (words[i], words[i + 1])
        next_word = words[i + 2]
        counts[key][next_word] += 1
    return counts


# بتحوّل الأعداد لاحتمالات مجموعها 1، والحرارة بتغيّر الفرق بينها
def probs(counts, key, temperature=1.0):
    scaled = {}
    for next_word, count in counts[key].items():
        scaled[next_word] = count ** (1 / temperature)

    total = sum(scaled.values())
    return {next_word: value / total for next_word, value in scaled.items()}


# start كلمتين، وكل مرة بنسأل عن آخر كلمتين
def generate(counts, start, length=20, temperature=1.0):
    out = list(start)
    for _ in range(length - 2):
        key = tuple(out[-2:])
        p = probs(counts, key, temperature)
        if not p:
            break
        next_word = random.choices(list(p.keys()), weights=list(p.values()))[0]
        out.append(next_word)
    return " ".join(out)


# بيشتغل بس لما نشغّل الملف مباشرة، مش لما ملف ثاني يستورده
if __name__ == "__main__":
    text = Path(__file__).with_name("data.txt").read_text(encoding="utf-8")
    counts = train(text)

    start = text.split()[:2]

    for t in [0.3, 1, 2]:
        print(f"\nحرارة {t}:")
        print(generate(counts, start, length=25, temperature=t))
