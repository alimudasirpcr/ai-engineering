# AI Engineering Full Course: Code for All 10 Projects

The finished code for every project in the **AI Engineering Full Course** on **The Explainer** YouTube channel.

▶️ **Watch the course:** _add the YouTube link here_

Build real AI applications in Python, from a first chatbot to multi-agent systems: LLMs, embeddings, RAG, AI agents, LangChain and LangGraph.

## The 10 projects

| # | Project | File | Video |
|---|---------|------|-------|
| 1 | Chatbot: memory, streaming, token limits, summarization | [`chatbot.py`](project-01-chatbot/chatbot.py) | 9:15 |
| 2 | Sentiment analysis: few-shot and zero-shot classification | [`sentiment_analysis.py`](project-02-sentiment-analysis/sentiment_analysis.py) | 1:24:44 |
| 3 | Embeddings and semantic search | [`embedding.py`](project-03-embeddings/embedding.py) | 1:43:35 |
| 4 | RAG over a PDF with a Chroma vector store | [`rag.py`](project-04-rag/rag.py) | 1:56:49 |
| 5 | AI agent with tools and Tavily web search | [`agent.py`](project-05-ai-agent/agent.py) | 2:44:12 |
| 6 | Prompt templates and Pydantic structured output | [`prompt_template.py`](project-06-prompt-templates/prompt_template.py), [`pydantic_validation.py`](project-06-prompt-templates/pydantic_validation.py) | 3:14:26 |
| 7 | Checkpointers: chat memory saved in PostgreSQL | [`checkpointers.py`](project-07-checkpointers/checkpointers.py) | 3:35:37 |
| 8 | Middleware: automatic summarization | [`checkpointers.py`](project-08-middleware/checkpointers.py) | 3:49:21 |
| 9 | LangGraph: writer and reviewer loop | [`graph.py`](project-09-langgraph/graph.py) | 3:56:14 |
| 10 | Multi-agent system: a supervisor with expert agents | [`multi_agent.py`](project-10-multi-agent/multi_agent.py) | 4:16:38 |

## Setup

You need **Python 3.12 or newer**.

```bash
git clone https://github.com/alimudasirpcr/ai-engineering.git
cd ai-engineering
pip install pipenv
pipenv install          # or: pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your own keys:

| Key | Used in | Get it from |
|-----|---------|-------------|
| `GROQ_API_KEY` | projects 1, 4–10 | https://console.groq.com |
| `HF_TOKEN` | projects 1–4 (Hugging Face models) | https://huggingface.co/settings/tokens |
| `TAVILY_API_KEY` | project 5 | https://tavily.com |
| `DATABASE_URL` | projects 7–8 | your local PostgreSQL |

Then run any project from its folder, for example:

```bash
cd project-01-chatbot
pipenv run python chatbot.py
```

### Notes
- **Project 1:** `meta-llama/Llama-3.3-70B-Instruct` is a gated model. Accept its licence on Hugging Face first, or the tokenizer won't download. The prompt limit of 10 tokens is deliberately tiny for the demo; raise it to use the bot for real.
- **Project 4** comes with a sample [`symptoms.pdf`](project-04-rag/symptoms.pdf): a short guide to common symptoms, for practice only and not medical advice. Run `rag.py` from inside `project-04-rag`. To use your own documents, put a PDF there and change the file name in `main()`.
- **Projects 7–8** need PostgreSQL running and an empty database named in `DATABASE_URL`. `checkpointer.setup()` creates the tables on the first run.
- Never commit your `.env` file. It's already in `.gitignore`.

## Licence

MIT. Use it, change it, build on it.
