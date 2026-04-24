class ShortTermMemory:
    def __init__(self, token_budget=1000):
        self.messages = []
        self.token_budget = token_budget

    def add_message(self, role, content):
        self.messages.append({"role": role, "content": content})
        self._trim_memory()

    def _trim_memory(self):
        # Giả lập token counting bằng word count theo yêu cầu
        while self._get_word_count() > self.token_budget and len(self.messages) > 1:
            self.messages.pop(0) # Remove oldest message

    def _get_word_count(self):
        return sum(len(m["content"].split()) for m in self.messages)

    def get_context(self):
        return self.messages