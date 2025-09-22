import re


class SyntacticLexicalProcessor:
    def __init__(self):
        self.contractions = {
            "don't": "do not",
            "can't": "cannot",
            "won't": "will not",
            "i'm": "i am",
            "it's": "it is",
            "you're": "you are",
            "didn't": "did not",
            "doesn't": "does not",
            "isn't": "is not",
            "aren't": "are not",
        }
        self.polite_phrases = [
            r"\bplease\b",
            r"\bcould you\b",
            r"\bcan you\b",
            r"\bwould you\b",
            r"\bkindly\b",
        ]
        self.num_map = {
            "zero": "0",
            "one": "1",
            "two": "2",
            "three": "3",
            "four": "4",
            "five": "5",
            "six": "6",
            "seven": "7",
            "eight": "8",
            "nine": "9",
            "ten": "10",
        }

    def _expand_contractions(self, text: str) -> str:
        for k, v in self.contractions.items():
            text = re.sub(r"\b" + re.escape(k) + r"\b", v, text, flags=re.I)
        return text

    def _strip_politeness(self, text: str) -> str:
        for p in self.polite_phrases:
            text = re.sub(p, "", text, flags=re.I)
        return text

    def _normalize_numbers(self, text: str) -> str:
        for w, d in self.num_map.items():
            text = re.sub(r"\b" + re.escape(w) + r"\b", d, text, flags=re.I)
        return text

    def _normalize_whitespace(self, text: str) -> str:
        return re.sub(r"\s+", " ", text).strip()

    def extract_entities(self, text: str):
        files = re.findall(r"\b[\w\-.]+\.[A-Za-z0-9]+\b", text)
        folders = []
        for m in re.finditer(
            r"(?:folder|directory)\s+(?:named|called\s+)?([\w\-_\.]+)",
            text,
            flags=re.I,
        ):
            folders.append(m.group(1))
        return {"files": files, "folders": folders}

    def process(self, text: str):
        if not text or not text.strip():
            return {"text": "", "entities": {"files": [], "folders": []}}
        t = text.lower()
        t = self._expand_contractions(t)
        t = self._strip_politeness(t)
        t = self._normalize_numbers(t)
        t = self._normalize_whitespace(t)
        entities = self.extract_entities(t)
        return {"text": t, "entities": entities}
