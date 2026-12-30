# PRD: Arabic Tiny GPT service

> Draft. Review it and change anything that isn't what you want before building.

## Problem
People who are learning AI in Arabic hear that a model "predicts the next word", but they can't try it, see the probabilities, or ask about what they see.

## Solution
A small service that shows how a tiny Arabic model chooses each word, and an assistant that explains it in Arabic from the project's own notes.

## User stories
1. As a learner, I want to see the possible next words and their probabilities, so that I understand how the model chooses.
2. As a learner, I want to change the temperature, so that I can see its effect.
3. As a learner, I want to compare the bigram and trigram models, so that I see what a longer context does.
4. As a learner, I want to ask a question and get an answer with its source, so that I can check it.
5. As a learner, I want the assistant to say when the notes don't cover my question, so that I don't learn something wrong.
6. As the owner, I want to approve new training text before it is added, so that nobody can spoil the data.
7. As the owner, I want only signed-in users to use the paid model, so that I control the cost.

## Two models, two jobs
- **The tiny model** (bigram, trigram) produces the words and probabilities. It can't answer questions.
- **A hosted LLM** writes the explanations. It calls the tiny model as a tool and never invents its probabilities.

## Implementation decisions
- FastAPI in `api.py`. The tiny models train once when the server starts.
- Limits on every input: text length, output length, temperature above 0.
- API keys stay in `.env`, which is not committed.
- Three agents: one plans, one explains, one checks the explanation against the notes.
- Adding training text always waits for the owner's approval. This is enforced in code, not in the prompt.

## Testing decisions
- Test through the API: known word, unknown word, bad input, no login.
- The tiny models get a score on text they were not trained on.
- The assistant gets 30 questions with known answers, including 5 the notes don't cover.

## Out of scope until 8/1
- Deployment, Docker and CI/CD
- The neural steps of the roadmap (5 to 8)
- A designed web interface. The `/docs` page is enough for the demo.

## Open questions
- Which hosted LLM? Decide with the cost calculator.
- What passing score is good enough for the 30 questions?
