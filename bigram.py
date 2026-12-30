import random
from collections import Counter, defaultdict
from pathlib import Path


# بتعدّ لكل كلمة: شو الكلمات اللي إجت بعدها، وكم مرة
def train(text):
    words = text.split()
    counts = defaultdict(Counter)
    for i in range(len(words) - 1):
        counts[words[i]][words[i + 1]] += 1
    return counts


# بتحوّل الأعداد لاحتمالات مجموعها 1، والحرارة بتغيّر الفرق بينها
def probs(counts, word, temperature=1.0):
    scaled = {}
    for next_word, count in counts[word].items():
        scaled[next_word] = count ** (1 / temperature)

    total = sum(scaled.values())
    return {next_word: value / total for next_word, value in scaled.items()}


# بتختار كلمة حسب الاحتمالات، بتضيفها، وبتعيد من آخر كلمة
def generate(counts, start, length=20, temperature=1.0):
    out = [start]
    for _ in range(length - 1):
        p = probs(counts, out[-1], temperature)
        if not p:
            break
        next_word = random.choices(list(p.keys()), weights=list(p.values()))[0]
        out.append(next_word)
    return " ".join(out)


# بيشتغل بس لما نشغّل الملف مباشرة، مش لما ملف ثاني يستورده
if __name__ == "__main__":
    text = Path(__file__).with_name("data.txt").read_text(encoding="utf-8")
    counts = train(text)

    start = text.split()[0]
    for t in [0.3, 1, 2]:
        print(f"\nحرارة {t}:")
        print(generate(counts, start, length=25, temperature=t))
