from pathlib import Path
import re

class KnowledgeBase:
    def __init__(self):
        p = Path(__file__).parent / "documents" / "health_guidelines.txt"
        self.chunks = [x.strip() for x in p.read_text(encoding="utf-8").split("\n\n") if x.strip()]

    def search(self, query, top_k=3):
        terms = set(re.findall(r"[a-zA-Z]{3,}", query.lower()))
        scored = [(sum(t in c.lower() for t in terms), c) for c in self.chunks]
        scored.sort(reverse=True, key=lambda x: x[0])
        return [c for _, c in scored[:top_k]]
