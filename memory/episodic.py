import json
import os
import time

class EpisodicMemory:
    def __init__(self, file_path="data/episodes.json"):
        self.file_path = file_path
        self.episodes = self._load()

    def _load(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def save_episode(self, task, outcome):
        episode = {
            "timestamp": time.time(),
            "task": task,
            "outcome": outcome
        }
        self.episodes.append(episode)
        self._save()

    def _save(self):
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self.episodes, f, ensure_ascii=False, indent=2)

    def retrieve_relevant(self, query, top_k=2):
        # Giả lập retrieve dựa trên keyword match đơn giản
        scored = []
        for ep in self.episodes:
            score = sum(1 for word in query.lower().split() if word in ep["task"].lower() or word in ep["outcome"].lower())
            if score > 0:
                scored.append((score, ep))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [ep for score, ep in scored[:top_k]]