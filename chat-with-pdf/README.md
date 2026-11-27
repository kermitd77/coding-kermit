# Chat With Your PDF Offline (Python + Ollama)

A from-scratch RAG app: the PDF answers as itself, cites a page for every fact, and refuses to guess. Type /fineprint for fine print mode.

Video: Chat With PDF Locally in Python (Coding Kermit on YouTube)

## Run it
Needs Ollama (ollama.com).
```
pip install pypdf numpy ollama
ollama pull gemma3:4b
ollama pull nomic-embed-text
python pdf_detective.py lease.pdf
```

lease.pdf is a fictional demo lease made for the video. Point it at your own PDF instead.
