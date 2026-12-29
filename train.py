import random
from collections import Counter, defaultdict


def train(text):
    words = text.split()
    counts = defaultdict(Counter)
    # تعديل 1: - 2 بدل - 1، لأننا بنحتاج كلمتين + الكلمة اللي بعدهم
    for i in range(len(words) - 2):
        # تعديل 2: المفتاح صار كلمتين مع بعض (tuple) بدل كلمة وحدة
        key = (words[i], words[i + 1])
        next_word = words[i + 2]
        counts[key][next_word] += 1
    return counts


# تعديل 3: غيّرت الاسم من word إلى key، والحساب نفسه ما تغيّر
def probs(counts, key, temperature=1.0):
    scaled = {}
    for next_word, count in counts[key].items():
        scaled[next_word] = count ** (1 / temperature)

    total = sum(scaled.values())
    return {next_word: value / total for next_word, value in scaled.items()}


def generate(counts, start, length=20, temperature=1.0):
    # تعديل 4: start صار كلمتين، فبنحوّله لقائمة فيها الكلمتين
    out = list(start)
    # تعديل 5: - 2 لأننا بادئين بكلمتين
    for _ in range(length - 2):
        # تعديل 6: آخر كلمتين بدل آخر كلمة
        key = tuple(out[-2:])
        p = probs(counts, key, temperature)
        if not p:
            break
        next_word = random.choices(list(p.keys()), weights=list(p.values()))[0]
        out.append(next_word)
    return " ".join(out)


text = open("data.txt", encoding="utf-8").read()
counts = train(text)

# تعديل 7: البداية أول كلمتين بالنص
start = text.split()[:2]
print(counts[("القهوة", "مع")])

for t in [0.3, 1, 2]:
    print(f"\nحرارة {t}:")
    print(generate(counts, start, length=25, temperature=t))
