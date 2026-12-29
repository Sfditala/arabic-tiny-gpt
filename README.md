# Arabic Tiny GPT

Building a small Arabic language model from scratch in Python, one step at a time: from counting words to a tiny GPT.

**Status:** steps 1 and 2 of 8 are done. The models so far count words. The neural network comes later in the roadmap.

[بالعربي](#بالعربي) · [How it works](#how-it-works) · [Run it](#run-it) · [Results](#results) · [Roadmap](#roadmap)

## The idea

Large language models do one thing over and over: predict the next token. This project builds that idea by hand, starting with the simplest version that works. Each new step fixes a weakness I can see in the step before it.

The training text is Arabic, and every model is written without machine learning libraries until the roadmap reaches neural networks.

## How it works

```mermaid
flowchart LR
    A[Arabic text] --> B[Split into words]
    B --> C[Count what follows]
    C --> D[Turn counts into probabilities]
    D --> E[Pick the next word]
    E -->|add it and repeat| D
```

| Function | What it does |
|---|---|
| `train` | Counts which words follow each context |
| `probs` | Turns the counts into probabilities, adjusted by temperature |
| `generate` | Picks a word, adds it, and asks again from the new ending |

**Example.** In `القهوة مرة القهوة طيبة القهوة مرة`, the word `القهوة` is followed by `مرة` twice and `طيبة` once:

| Temperature | مرة | طيبة | Effect |
|---|---|---|---|
| 0.5 | 80% | 20% | Favours the likely word |
| 1 | 67% | 33% | Follows the counts |
| 2 | 59% | 41% | Gives rarer words more chance |

## Run it

You need Python 3. There is nothing to install.

```bash
git clone https://github.com/Sfditala/arabic-tiny-gpt.git
cd arabic-tiny-gpt
python bigram.py
python trigram.py
```

Each script trains on `data.txt` and prints one sample at three temperatures. The output changes on every run because the next word is picked at random. To try your own text, replace the contents of `data.txt` and put spaces around the full stops.

## Results

Samples at temperature 1:

| Model | Sees | Sample |
|---|---|---|
| Bigram | last word | في السوق مع أمها السوق كان بعيدا في المطبخ . بعد الخبز اليوم أطيب من القهوة اليوم أطيب من القهوة في السوق القديم |
| Trigram | last 2 words | في الصباح تشرب سلمى القهوة مع أخيها . في المساء تجلس سلمى مع أمها في المطبخ . القهوة ساخنة و الليل هادئ |

The trigram reads better, but part of the reason is that it copies. The training text has only 197 tokens, so a longer context often leaves just one possible next word:

| Context | Contexts with only one possible next word |
|---|---|
| 1 word | 47% |
| 2 words | 79% |
| 4 words | 100%, so it can only repeat the text |

**What I learned:** a longer context makes the text more coherent, but counting then needs far more data. A neural network can learn that words are similar instead of memorising exact sequences, which is why the roadmap goes there.

## Roadmap

| # | Step | What it adds | Status |
|---|---|---|---|
| 1 | Bigram model | Next word from the last word | ✅ Done |
| 2 | Trigram model | Two words of context | ✅ Done |
| 3 | More data and a score | A larger Arabic text, a held-out test set, and a number to compare models | ⏭️ Next |
| 4 | Tokenizer | Pieces of words (BPE) instead of splitting on spaces | Planned |
| 5 | Neural bigram | The same task, learned with gradient descent | Planned |
| 6 | Embeddings | Similar words get similar vectors, with a longer context | Planned |
| 7 | Self-attention | The model chooses which earlier tokens matter | Planned |
| 8 | Tiny GPT | Transformer blocks trained together on Arabic text | Planned |

## Project structure

```text
arabic-tiny-gpt/
├── bigram.py    # step 1: context of one word
├── trigram.py   # step 2: context of two words
└── data.txt     # small Arabic training text
```

## Known limits

- It continues text. It can't answer questions or hold a conversation.
- It stops when it reaches a context it never saw in training.
- Temperature must be above 0.
- The training text is tiny, so the samples show the method, not good Arabic writing.

## بالعربي

<div dir="rtl">

مشروع بتعلّم فيه كيف بتشتغل نماذج اللغة، وببنيها بإيدي خطوة خطوة: من نموذج بيعدّ الكلمات لحد GPT صغير بالعربي.

**شو خلص:** نموذج بيتوقع الكلمة الجاية من آخر كلمة، ونموذج ثاني بيتوقعها من آخر كلمتين.

**شو تعلمت:** كل ما كبر الـ context صار الكلام مترابط أكثر، بس النموذج بيبدأ ينسخ النص إذا كانت البيانات قليلة.

**الخطوة الجاية:** نص عربي أكبر، وطريقة تقيس جودة كل نموذج برقم.

</div>

## Author

Built by [Sfditala](https://github.com/Sfditala) while learning AI engineering.
