"""Turn raw job-posting text into a list of lowercase word tokens.

Try it:  python src/preprocess.py "Hello <b>World</b>"
"""

import re
import sys

# A token is a run of ASCII letters or digits. Everything else (spaces, punctuation,
# accented letters, emoji) separates tokens.
TOKEN_RE = re.compile(r"[A-Za-z0-9]+")


def tokenize(text):
    """Split into ASCII letter/digit runs, lowercase each one."""
    return [token.lower() for token in TOKEN_RE.findall(text)]


if __name__ == "__main__":
    print(" ".join(tokenize(" ".join(sys.argv[1:]))))
