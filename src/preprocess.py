"""Turn raw job-posting text into a list of lowercase word tokens.

IMPORTANT: web/predict.js repeats exactly these steps in JavaScript so the live app gives the
same answers as Python. If you change anything here, change predict.js too; tests/test_parity.py
checks that they agree.

Try it:  python src/preprocess.py "Hello <b>World</b>"
"""

import re
import sys

# An HTML tag: "<", then anything except ">", then ">". (Not "<.*>", which would also
# swallow the text *between* two tags.)
TAG_RE = re.compile(r"<[^>]*>")

# The dataset replaced links, emails and phone numbers with placeholders like #URL_9f86d0…#.
# Each one becomes a single token (urltoken, emailtoken, phonetoken) instead of a run of hex digits.
PLACEHOLDER_RE = re.compile(r"#(URL|EMAIL|PHONE)_[0-9A-Fa-f]+#")

# A token is a run of ASCII letters or digits. Everything else (spaces, punctuation,
# accented letters, emoji) separates tokens.
TOKEN_RE = re.compile(r"[A-Za-z0-9]+")


def strip_html(text):
    """Replace every HTML tag with a space."""
    return TAG_RE.sub(" ", text)


def normalize_placeholders(text):
    """Replace #URL_…#, #EMAIL_…# and #PHONE_…# with urltoken, emailtoken and phonetoken."""
    return PLACEHOLDER_RE.sub(lambda m: f" {m.group(1).lower()}token ", text)


def tokenize(text):
    """Strip HTML, normalize placeholders, split into ASCII letter/digit runs, lowercase each one."""
    return [token.lower() for token in TOKEN_RE.findall(normalize_placeholders(strip_html(text)))]


if __name__ == "__main__":
    print(" ".join(tokenize(" ".join(sys.argv[1:]))))
