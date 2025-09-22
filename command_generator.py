import re


class CommandGenerator:
    def __init__(self):
        self.patterns = [
            (
                re.compile(
                    r"create (?:a )?folder\s+([\w\-_\.]+)\s+and move\s+([\w\-.]+\.\w+|[\w\-_\.]+)\s+into it",
                    re.I,
                ),
                lambda m: f"mkdir {m.group(1)} && mv {m.group(2)} {m.group(1)}",
            ),
            (
                re.compile(
                    r"(?:create|make|new)\s+(?:folder|directory)\s+(?:named|called\s+)?([\w\-_\.]+)",
                    re.I,
                ),
                lambda m: f"mkdir {m.group(1)}",
            ),
            (
                re.compile(
                    r"move\s+([\w\-.]+\.\w+|[\w\-_\.]+)\s+(?:to|into)\s+([\w\-_\.\/]+)",
                    re.I,
                ),
                lambda m: f"mv {m.group(1)} {m.group(2)}",
            ),
            (
                re.compile(
                    r"copy\s+([\w\-.]+\.\w+|[\w\-_\.]+)\s+(?:to|into)\s+([\w\-.\/]+)",
                    re.I,
                ),
                lambda m: f"cp {m.group(1)} {m.group(2)}",
            ),
            (
                re.compile(
                    r"(?:delete|remove|del|erase)\s+(?:file\s+)?([\w\-.]+\.\w+)",
                    re.I,
                ),
                lambda m: f"rm {m.group(1)}",
            ),
            (
                re.compile(
                    r"(?:delete|remove|del)\s+(?:folder|directory)\s+([\w\-_\.]+)",
                    re.I,
                ),
                lambda m: f"rm -r {m.group(1)}",
            ),
            (
                re.compile(
                    r"(?:list|show)\s+(?:files|contents of|files in)\s*([\w\-/\.]*)",
                    re.I,
                ),
                lambda m: ("ls " + (m.group(1) or "")).strip(),
            ),
            (
                re.compile(r"(?:where am i|current directory|pwd)", re.I),
                lambda m: "pwd",
            ),
        ]

    def generate(self, normalized_text: str, entities: dict) -> str:
        if not normalized_text:
            return ""
        if re.match(
            r"^[a-z0-9_\-]+(\s+.*)?$",
            normalized_text,
        ) and any(
            normalized_text.startswith(cmd)
            for cmd in ("ls", "cd", "mkdir", "rm", "cp", "mv", "touch", "cat", "echo", "ps", "monitor")
        ):
            return normalized_text
        for pat, fn in self.patterns:
            m = pat.search(normalized_text)
            if m:
                return fn(m)
        if entities.get("files") and "move" in normalized_text and entities.get("folders"):
            return f"mv {entities['files'][0]} {entities['folders'][0]}"
        if entities.get("files") and "copy" in normalized_text and len(entities["files"]) >= 2:
            return f"cp {entities['files'][0]} {entities['files'][1]}"
        return f'echo "UNRECOGNIZED: {normalized_text}"'
