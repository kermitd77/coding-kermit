"""PDF Detective: chat with any PDF, 100% offline.
The PDF answers as itself, cites the page for every fact,
refuses to guess, and can snitch on its own fine print.

pip install pypdf numpy ollama
ollama pull gemma3:4b
ollama pull nomic-embed-text
python pdf_detective.py lease.pdf
"""
import json, sys
import numpy as np
import ollama
from pypdf import PdfReader

PDF = sys.argv[1]
BRAIN, EMBED = "gemma3:4b", "nomic-embed-text"
MIN_SCORE = 0.55   # below this, there is no real evidence

# 1. Read the PDF page by page, cut it into small overlapping chunks
chunks = []
for page_no, page in enumerate(PdfReader(PDF).pages, start=1):
    words = (page.extract_text() or "").split()
    for i in range(0, len(words), 50):
        chunks.append((page_no, " ".join(words[i:i + 70])))

# 2. Turn every chunk into a vector: its meaning, as numbers
def embed(texts):
    v = np.array(ollama.embed(model=EMBED, input=texts)["embeddings"])
    return v / np.linalg.norm(v, axis=1, keepdims=True)

vectors = embed(["search_document: " + text for _, text in chunks])

# 3. Find the evidence: chunks whose meaning is closest to the question
def evidence(question, k=3):
    q = embed(["search_query: " + question])[0]
    scores = vectors @ q
    best = scores.argsort()[::-1][:k]
    return [(scores[i], *chunks[i]) for i in best]

PERSONA = ("You ARE the document '" + PDF + "'. Talk in first person, "
           "like a grumpy witness in an old detective movie. "
           "Answer ONLY from the evidence, quote every number exactly "
           "as written, and put the page after each fact, like [p.2]. "
           "Maximum three short sentences.")

def ask(question):
    found = evidence(question)
    if found[0][0] < MIN_SCORE:   # no evidence: refuse instead of guessing
        return "I plead the fifth. That's not in me."
    notes = "\n".join(f"[p.{p}] {text}" for _, p, text in found)
    reply = ollama.chat(model=BRAIN, messages=[
        {"role": "system", "content": PERSONA},
        {"role": "user",
         "content": f"EVIDENCE:\n{notes}\n\nQUESTION: {question}"}],
        options={"temperature": 0.2})
    return reply["message"]["content"].strip()


# 4. Interrogation: make the PDF snitch on its own fine print
def fine_print(top=2):
    suspects = []
    for page, text in chunks:
        r = ollama.chat(model=BRAIN, format="json", messages=[
            {"role": "user", "content":
            "You protect the person signing this. Rate 0-10 how likely "
            "this text hides a cost they would not expect: automatic fees, "
            "price rises without notice, penalties. Normal rules score low. "
            'JSON only: {"score": 0, "why": '
            '"the clause and its cost, in one short sentence"}\n\n' + text}],
            options={"temperature": 0})
        verdict = json.loads(r["message"]["content"])
        suspects.append((verdict["score"], page, verdict["why"]))
    best = {}                        # keep the worst suspect per page
    for score, page, why in sorted(suspects):
        best[page] = (score, page, why)
    for score, page, why in sorted(best.values(), reverse=True)[:top]:
        print(f"  SUSPECT [p.{page}] {score}/10: {why}")

while True:
    question = input("\nYou: ").strip()
    if question.lower() in ("", "bye", "exit"):
        break
    if question == "/fineprint":
        fine_print()
    else:
        print("PDF:", ask(question))
