import json
import os

class SemanticMemory:
    def __init__(self, file_path="data/semantic_kb.json"):
        self.file_path = file_path
        self.kb = self._load()

    def _load(self):
        if not os.path.exists(self.file_path):
            # Khởi tạo data mẫu
            os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
            data = {
                "docker service name": "Khi debug Docker, hãy dùng docker service name thay vì localhost.",
                "langgraph": "LangGraph là thư viện giúp xây dựng stateful agents dễ dàng."
            }
            with open(self.file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return data
        with open(self.file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def retrieve(self, query):
        hits = []
        for key, chunk in self.kb.items():
            if key in query.lower():
                hits.append(chunk)
        return hits