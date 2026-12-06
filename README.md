# AI Drive-Thru Ordering Assistant

BSc (Hons) Software Engineering final project, Anglia Ruskin University (2024–2025).

A prototype of how AI could take orders in a drive-thru, plus a tablet interface for staff.

| File | What it does |
|---|---|
| `ai_ordering_assistant_ollama.py` | Conversational ordering assistant on a locally hosted LLM (Ollama, llama3): takes the order, modifies it on request, suggests promotions, calculates the total and simulates payment. |
| `ai_ordering_assistant_openai.py` | The same idea using the OpenAI API. |
| `staff_tablet_gui.py` | Tablet interface for staff (Tkinter / CustomTkinter): menu browsing, order building and totals. |
| `screenshots/` | Screenshots of the GUI. |

## Running

```
pip install -r requirements.txt
```

- **Ollama version:** install [Ollama](https://ollama.com), run `ollama run llama3` once (or set `OLLAMA_MODEL` to any model you have), then `python ai_ordering_assistant_ollama.py`.
- **OpenAI version:** set the `OPENAI_API_KEY` environment variable (optional: `OPENAI_MODEL`, default `gpt-4o-mini`) (or copy `.env.example` to `.env`), then `python ai_ordering_assistant_openai.py`. Never commit your key.
- **Staff GUI:** `python staff_tablet_gui.py`.

The original setup notes are in the `Instruction for ... .txt` files.
