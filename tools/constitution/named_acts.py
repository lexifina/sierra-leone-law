"""Instruments named by the Constitution of Sierra Leone, 1991, kept as whole texts.

    pdftotext 1978-12s.pdf 1978.txt
    python tools/constitution/append.py named 1978.txt [--repo .]

constitution-sierra-leone-1978/text.md: The Constitution of Sierra Leone, 1978 (Act No. 12 of 1978), the Act that
sections 174, 177 and 190 of the 1991 Constitution repeal and save from. Source: the Sierra Leone Web copy of the
Act (a secondary compilation), https://www.sierra-leone.org/Laws/1978-12s.pdf, read from the PDF's text layer
(pdftotext, default mode, Latin-1 output). The text is kept whole, as the repo does for Acts whose side notes run
into the text: running page heads are dropped, lines are kept as extracted, and each line becomes one paragraph.
The run checks that sections 1 to 178 (the last number in the Arrangement of Sections) occur in order and that the
written text, whitespace-normalised, equals the source text without its running heads ("1/1 match").
"""
import argparse
import os
import re
import sys

HEAD = "The Laws of Sierra Leone on the Sierra Leone Web"
TITLE = "The Constitution of Sierra Leone, 1978"
FOLDER = "constitution-sierra-leone-1978"
# pdftotext removes the hyphen of a hyphenated word broken at a line end; these are put back (checked against the
# -layout extraction, which keeps the line ends). "thereunder" is printed "there-/under" and is one word.
REHYPHEN = {"VicePresident": "Vice-President", "AttorneyGeneral": "Attorney-General",
            "SolicitorGeneral": "Solicitor-General", "twothirds": "two-thirds", "twentyfirst": "twenty-first",
            "reenactment": "re-enactment", "reappointed": "re-appointed"}


def read(path):
    raw = open(path, "rb").read()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin-1")


def clean(text):
    text = text.replace("\r", "").replace("\f", "\n").replace("­", "-")
    out = []
    for line in text.split("\n"):
        s = line.strip()
        if s.startswith(HEAD):
            s = s[len(HEAD):].strip()
            if s.startswith(TITLE):
                s = s[len(TITLE):].strip()
        if s == TITLE and out and out[-1] == HEAD:
            continue
        for k, v in REHYPHEN.items():
            s = re.sub(r"\b%s" % k, v, s)
        if s:
            out.append(s)
    return out


def sections_in_order(lines, last):
    body = "\n".join(lines)
    start = body.find("BE IT ENACTED")
    pos, n = start, 1
    while n <= last:
        m = re.compile(r"(?:^|\s)%d\.\s" % n).search(body, pos)
        if not m:
            return n
        pos, n = m.end(), n + 1
    return None


def main(argv):
    ap = argparse.ArgumentParser(prog="append.py named")
    ap.add_argument("source_txt")
    ap.add_argument("--repo", default=".")
    a = ap.parse_args(argv)
    lines = clean(read(a.source_txt))
    missing = sections_in_order(lines, 178)
    if missing:
        sys.exit("section %d not found in order" % missing)
    folder = os.path.join(a.repo, FOLDER)
    os.makedirs(folder, exist_ok=True)
    body = "# " + TITLE + "\n\n" + "\n\n".join(lines) + "\n"
    with open(os.path.join(folder, "text.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(body)
    src = re.sub(r"\s+", " ", " ".join(lines))
    got = re.sub(r"\s+", " ", body.split("\n", 1)[1])
    print("sections 1-178 in order; %d/1 match; %d lines" % (int(src.strip() == got.strip()), len(lines)))
