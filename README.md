<div align="center">

<img src="assets/banner.png" alt="Arabic Tiny GPT: a language model built by hand, from counting words to a tiny GPT" width="100%">

<br><br>

<img src="assets/badge-python.svg" alt="Python 3">
<img src="assets/badge-dependencies.svg" alt="No dependencies">
<img src="assets/badge-roadmap.svg" alt="Roadmap: 2 of 8 steps done">
<img src="assets/badge-language.svg" alt="Language: Arabic">

<h3>

[The idea](#the-idea) &nbsp;·&nbsp; [Quick start](#quick-start) &nbsp;·&nbsp; [Results](#results) &nbsp;·&nbsp; [Roadmap](#roadmap) &nbsp;·&nbsp; [بالعربي](#بالعربي)

</h3>

</div>

<br>

<p align="center">
  <img src="assets/demo.gif" alt="Animation of the bigram model choosing one Arabic word at a time, with the probability of each option, until it forms a sentence" width="100%">
</p>

<p align="center"><i>A real run of <code>bigram.py</code>. The model wrote a sentence that is not in its training text.</i></p>

## The idea

Large language models do one thing over and over: predict the next token. I'm building that idea by hand in Arabic, starting with the simplest version that works. **Each step fixes a weakness I can see in the step before it.**

> [!NOTE]
> The two models here today count words. The neural network starts at step 5 of the [roadmap](#roadmap).

```mermaid
flowchart LR
    A["Arabic text"] --> B["<b>Split</b><br>into words"]
    B --> C["<b>Count</b><br>what comes next"]
    C --> D["<b>Convert</b><br>to probabilities"]
    D --> E["<b>Pick</b><br>the next word"]
    E -- "add it and repeat" --> D
    style A fill:#ffc933,stroke:#ffc933,color:#141a3a
    style B fill:#1f2b6b,stroke:#1f2b6b,color:#ffffff
    style C fill:#1f2b6b,stroke:#1f2b6b,color:#ffffff
    style D fill:#1f2b6b,stroke:#1f2b6b,color:#ffffff
    style E fill:#ff5470,stroke:#ff5470,color:#2b0009
```

## Quick start

You need Python 3. The models need nothing else installed.

```bash
git clone https://github.com/Sfditala/arabic-tiny-gpt.git
cd arabic-tiny-gpt
python bigram.py
python trigram.py
```

Each script trains on `data.txt` and prints a sample at three temperatures. The next word is picked at random, so every run is different.

> [!TIP]
> To train on your own text, replace the contents of `data.txt`. Put a space before each full stop so the model learns where sentences end.

<details>
<summary><b>What the three functions do</b></summary>
<br>

| Function | What it does |
|---|---|
| `train` | Counts which words follow each context |
| `probs` | Turns the counts into probabilities, adjusted by temperature |
| `generate` | Picks a word, adds it, and asks again from the new ending |

</details>

<details>
<summary><b>How temperature changes the choice</b></summary>
<br>

In `القهوة مرة القهوة طيبة القهوة مرة`, the word `القهوة` is followed by `مرة` twice and by `طيبة` once.

| Temperature | مرة | طيبة | Effect |
|:---:|:---:|:---:|---|
| 0.5 | 80% | 20% | Favours the likely word |
| 1 | 67% | 33% | Follows the counts |
| 2 | 59% | 41% | Gives rarer words more chance |

</details>

## The service (in progress)

I'm turning the models into a small AI system: an API first, then tools, RAG, agents, evals and MCP. The scope is in the [PRD](docs/prd.md).

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows. On Mac or Linux: source .venv/bin/activate
pip install -r requirements.txt
fastapi dev api.py
```

Then open `http://127.0.0.1:8000/docs`. Run the checks with `python -m pytest`.

## Results

Both samples were generated at temperature 1.

<table>
<tr>
<th width="50%">Bigram: sees the last word</th>
<th width="50%">Trigram: sees the last two words</th>
</tr>
<tr>
<td dir="rtl" align="right">في السوق مع أمها السوق كان بعيدا في المطبخ . بعد الخبز اليوم أطيب من القهوة اليوم أطيب من القهوة في السوق القديم</td>
<td dir="rtl" align="right">في الصباح تشرب سلمى القهوة مع أخيها . في المساء تجلس سلمى مع أمها في المطبخ . القهوة ساخنة و الليل هادئ</td>
</tr>
<tr>
<td>Each pair of words fits, but the sentence loses its way.</td>
<td>Reads better, partly because it copies longer pieces of the text.</td>
</tr>
</table>

**Why does it copy?** The training text has only 197 tokens. The longer the context, the more often just one next word is possible:

<p align="center">
  <img src="assets/copying.png" alt="Bar chart of contexts with only one possible next word: 47% with one word, 79% with two words, 100% with four words" width="85%">
</p>

> [!IMPORTANT]
> **What I learned:** a longer context makes the text more coherent, but counting then needs far more data. A neural network can learn that words are similar instead of memorising exact sequences. That is where this project is going.

## Roadmap

<table>
<tr><th>Step</th><th align="left">Build</th><th align="left">What it adds</th><th>Status</th></tr>
<tr><td colspan="4"><b>Count</b></td></tr>
<tr><td align="center">1</td><td><a href="bigram.py">Bigram model</a></td><td>Predicts the next word from the last word</td><td align="center">✅ Done</td></tr>
<tr><td align="center">2</td><td><a href="trigram.py">Trigram model</a></td><td>Uses two words of context</td><td align="center">✅ Done</td></tr>
<tr><td colspan="4"><b>Measure</b></td></tr>
<tr><td align="center">3</td><td>More data and a score</td><td>A larger Arabic text, a held-out test set, and a number to compare models</td><td align="center">⏭️ Next</td></tr>
<tr><td align="center">4</td><td>Tokenizer</td><td>Pieces of words (BPE) instead of splitting on spaces</td><td align="center">Planned</td></tr>
<tr><td colspan="4"><b>Learn</b></td></tr>
<tr><td align="center">5</td><td>Neural bigram</td><td>The same task, learned with gradient descent</td><td align="center">Planned</td></tr>
<tr><td align="center">6</td><td>Embeddings</td><td>Similar words get similar vectors, with a longer context</td><td align="center">Planned</td></tr>
<tr><td colspan="4"><b>Attend</b></td></tr>
<tr><td align="center">7</td><td>Self-attention</td><td>The model chooses which earlier tokens matter</td><td align="center">Planned</td></tr>
<tr><td align="center">8</td><td>Tiny GPT</td><td>Transformer blocks trained together on Arabic text</td><td align="center">Planned</td></tr>
</table>

<details>
<summary><b>Project structure</b></summary>
<br>

```text
arabic-tiny-gpt/
├── bigram.py    # step 1: context of one word
├── trigram.py   # step 2: context of two words
├── data.txt     # small Arabic training text
├── api.py       # FastAPI service around the models (in progress)
├── tests/       # pytest checks
├── docs/        # PRD and day-by-day build plan
└── assets/      # images for this page
```

</details>

<details>
<summary><b>Known limits</b></summary>
<br>

- It continues text. It can't answer questions or hold a conversation.
- It stops when it reaches a context it never saw in training.
- Temperature must be above 0.
- The training text is tiny, so the samples show the method, not good Arabic writing.

</details>

## بالعربي

<div dir="rtl" align="right">

مشروع بتعلّم فيه كيف بتشتغل نماذج اللغة، وببنيها بإيدي خطوة خطوة: من نموذج بيعدّ الكلمات لحد GPT صغير بالعربي.

<table>
<tr><td><b>شو خلص</b></td><td>نموذج بيتوقع الكلمة الجاية من آخر كلمة، ونموذج ثاني بيتوقعها من آخر كلمتين.</td></tr>
<tr><td><b>شو تعلمت</b></td><td>كل ما كبر السياق صار الكلام مترابط أكثر، بس النموذج بيبدأ ينسخ النص إذا كانت البيانات قليلة.</td></tr>
<tr><td><b>الخطوة الجاية</b></td><td>نص عربي أكبر، وطريقة تقيس جودة كل نموذج برقم.</td></tr>
</table>

</div>

<br>

<p align="center">Built by <a href="https://github.com/Sfditala"><b>Sfditala</b></a> while learning AI engineering.</p>
