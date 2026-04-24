import json
import os

class LongTermProfile:
    def __init__(self, file_path="data/profile.json"):
        self.file_path = file_path
        self.profile = self._load()

    def _load(self):
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except json.JSONDecodeError:
                # Nếu file tồn tại nhưng bị trống hoặc lỗi format, trả về dict rỗng
                return {}
        return {}

    def _save(self):
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self.profile, f, ensure_ascii=False, indent=2)

    def update_fact(self, key, value):
        self.profile[key] = value
        self._save()

    def get_profile(self):
        return self.profile