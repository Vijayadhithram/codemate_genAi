from syntactic_processor.py import SyntacticLexicalProcessor
from command_generator import CommandGenerator
import re


def is_safe_command(cmd: str) -> bool:
    if not cmd:
        return True
    bad_patterns = [
        r"rm\s+-rf\s+\/",
        r"rm\s+-rf\s+\*\s*$",
        r"rm\s+\/$",
    ]
    for p in bad_patterns:
        if re.search(p, cmd):
            return False
    if re.search(r"(^|[\s;&&])rm\s+.*\.\.\.|/\.\.|/\s|(^|[\s;&&])rm\s+[-\w]*\s*/\b", cmd):
        return False
    return True


class Pipeline:
    def __init__(self):
        self.proc = SyntacticLexicalProcessor()
        self.gen = CommandGenerator()

    def nl_to_command(self, text: str) -> dict:
        stage1 = self.proc.process(text)
        command = self.gen.generate(stage1["text"], stage1["entities"])
        safe = is_safe_command(command)
        return {
            "command": command,
            "normalized": stage1["text"],
            "entities": stage1["entities"],
            "safe": safe,
        }
