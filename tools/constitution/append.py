"""Replays the Constitution of Sierra Leone (Amendment) Act, 2022 (Act No. 22 of 2022) on constitution/.

Run from the repository root, with standard-library Python (pdftotext is used by --check only, when present):

    python tools/constitution/append.py                    # rewrite constitution/sec-034.md, sec-035.md, README.md
    python tools/constitution/append.py --commit           # and commit them on HEAD (two commits)
    python tools/constitution/append.py --check [--src D]  # compare the result with the sources

What it does:

1. Reads constitution/sec-034.md and sec-035.md as they stood before the Act, from git (--base, by default
   97b8474, the main branch before this replay). constitution/ then held the Constitution of Sierra Leone, 1991
   (Act No. 6 of 1991) with the amending Acts of 2001, 2008, 2013 and 2016 replayed.
2. Applies Act No. 22 of 2022, which repeals and replaces whole subsections: section 34(1) and (3), section 35(3),
   (5) and (7). The new subsections are in NEW below, transcribed from the page images of the Act as printed
   (Supplement to the Sierra Leone Gazette No. 89 of 22nd December, 2022; the print is a scan). Each new subsection
   takes the place of the lines of the old one, from its "(n)" line to the line before the next subsection; the
   repository's layout is kept: one line per subsection, paragraph and proviso, paragraph labels as the Act prints
   them ("(a)"), and an em dash for the dash that opens a list. Nothing else is changed: the Act leaves the marginal
   note of section 34 ("Political Parties Registration Commission"), the heading here, as it was.
3. Writes constitution/README.md (the versions held, the sources and their sha256, what is open).
4. --commit: commits the two sections as the Act (author "Act No. 22 of 2022", dated noon Africa/Freetown on
   2022-12-22, the day of publication in the Gazette: the date of commencement is left blank, so the Act came into
   operation on publication, Constitution s. 106(3)); then README.md and this script as Lexifina. The committer is
   Lexifina, dated now and never before HEAD's committer date.
5. --check: (a) the Act's PDF (SierraLII; Parliament's copy is the same file) has the sha256 below; (b) each new
   subsection is found, as the share of its characters found in order, in the print's own text layer (pdftotext)
   and in the OCR of the same print in constitution-sierra-leone-amendment/text.md (both are poor, so this is a
   ratio, not equality); (c) each new subsection appears in the Constitute Project's "Sierra Leone 1991
   (reinst. 1996, rev. 2022)" text, a secondary consolidation, after normalising labels, dashes, quotes and spacing
   and putting right the three places where that text departs from the print (CONSTITUTE_DEPARTS); the rest of the
   two sections is compared too and the differences printed; (d) every line not in a replaced subsection is
   unchanged from --base. --src DIR reads the downloads from DIR
   (act-2022-22.pdf, constitute-sierra-leone-2022.html) instead of fetching them, and saves fetched ones there.
"""
from __future__ import annotations

import argparse
import datetime as dt
import difflib
import hashlib
import html
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

BASE = '97b84744619bde4371092e3e090e1d2eb1ddb4fa'
ACT_URL = 'https://sierralii.gov.sl/akn/sl/act/2022/22/eng@2022-12-22'
ACT_PDF = ACT_URL + '/source.pdf'
ACT_PDF_PARLIAMENT = ('https://web.archive.org/web/20230602052553id_/https://www.parliament.gov.sl/uploads/acts/'
                      'THE%20CONSTITUTION%20OF%20SIERRA%20LEONE(%20AMENDMENT)%20ACT,%202022%20SHORT%20-%202ND%20'
                      'DECEMBER,%202022..pdf')
ACT_SHA256 = 'ca1b50413b3e243019fad840344d0618fb93326b139efb88a0913463dc0e603e'
CONSTITUTE = 'https://www.constituteproject.org/constitution/Sierra_Leone_2022?lang=en'
RETRIEVED = '2026-12-10'

# Act No. 22 of 2022, ss. 1-3: (file, subsection, new lines). Transcribed from the page images.
NEW = [
    ('sec-034.md', 1, [
        '(1) There shall be a Political Parties Regulation Commission which shall consist of 5 members appointed by '
        'the President, namely—',
        '(a) a Chairman;',
        '(b) the Chief Electoral Commissioner;',
        '(c) a legal practitioner nominated by the Sierra Leone Bar Association;',
        '(d) a member nominated by the Sierra Leone Labour Congress; and',
        '(e) a member nominated by the President, Institute of Chartered Accountants of Sierra Leone.',
    ]),
    ('sec-034.md', 3, [
        '(3) The Executive Secretary shall be the secretary to the Commission.',
    ]),
    ('sec-035.md', 3, [
        '(3) A statement of the sources of income and the audited accounts of a political party, together with a '
        'statement of its assets and liabilities, shall be submitted annually to the Political Parties Regulation '
        'Commission, but no such account shall be audited by a member of the political party whose account is '
        'submitted.',
    ]),
    ('sec-035.md', 5, [
        '(5) An association shall not be registered as a political party if the Political Parties Regulation '
        'Commission is satisfied that—',
        '(a) membership or leadership of the party is restricted to members of any particular tribal or ethnic group '
        'or religious faith;',
        '(b) the name, symbol, colour or motto of the party has exclusive or particular significance or connotation '
        'to members of any particular tribal or ethnic group or religious faith;',
        '(c) the party is formed for the sole purpose of securing or advancing the interests and welfare of a '
        'particular tribal or ethnic group, community, geographical area or religious faith; or',
        '(d) the party does not have a registered office in each of the Provincial Headquarter towns and the Western '
        'Area.',
    ]),
    ('sec-035.md', 7, [
        '(7) An association aggrieved by a decision of the Political Parties Regulation Commission under this section '
        'may appeal to the Supreme Court and the decision of the Supreme Court shall be final.',
    ]),
]
# The words each replaced subsection must hold before the Act (a guard against replaying on the wrong text).
OLD_GUARD = {('sec-034.md', 1): 'Political Parties Registration Commission which shall consist of four members',
             ('sec-034.md', 3): 'Administrator and Registrar-General shall be Secretary',
             ('sec-035.md', 3): 'Political Parties Registration Commission, but no such account',
             ('sec-035.md', 5): 'No association, by whatever name called',
             ('sec-035.md', 7): 'decision of the Court shall be final'}

# Where the Constitute Project's 2022 text departs from the Act as printed (checked on the page images):
# (file, Constitute's words, the Act's words). It adds "and" after paragraph (c) of s. 34(1), keeps the old s. 34(3)
# and reads "A state of" in s. 35(3).
CONSTITUTE_DEPARTS = [
    ('sec-034.md', 'Bar Association; and a member', 'Bar Association; a member'),
    ('sec-034.md', 'The Administrator and Registrar-General shall be Secretary to the Commission.',
     'The Executive Secretary shall be the secretary to the Commission.'),
    ('sec-035.md', 'A state of the sources', 'A statement of the sources'),
]

LAW_MESSAGE = """Constitution: Section 34, Section 35 (Act No. 22 of 2022)

The Constitution of Sierra Leone (Amendment) Act, 2022

Constitution, changed: Section 34, Section 35

Act No. 22 of 2022, replayed on the text before it: subsections (1) and (3) of section 34 and subsections (3), (5)
and (7) of section 35 repealed and replaced. The Political Parties Registration Commission becomes the Political
Parties Regulation Commission, of 5 members, and the Executive Secretary replaces the Administrator and
Registrar-General as its secretary. In force 2022-12-22: date of commencement left blank; Supplement to the Sierra
Leone Gazette Vol. CXLXIII (as printed), No. 89 dated 22nd December, 2022, so in force on publication under
s. 106(3); signed 11th November, 2022.

The print is a page scan: the new subsections were transcribed from its page images and checked against the
print's text layer, the OCR in constitution-sierra-leone-amendment/, and the Constitute Project's 2022
consolidation. The Act does not amend the marginal note of section 34, so its heading still reads "Political
Parties Registration Commission". Paragraph (e) of section 34(1) is as printed ("a member nominated by the
President, Institute of Chartered Accountants of Sierra Leone."). The same print is on Parliament's site:
{parliament}

Law: Act No. 22 of 2022
Kind: constitution
Enacted: 2022-11-11
Published: 2022-12-22
In-force: 2022-12-22
Source: {source}
Source-sha256: {sha}
Words-changed: yes
Affecting: Constitution Section 34, Section 35
In-force-basis: commencement left blank in Act No. 22 of 2022; Gazette No. 89 of 22 December 2022, in force on publication under Constitution s. 106(3)
"""

DOCS_MESSAGE = """constitution/README.md and tools/constitution/append.py: the 2022 amendment

constitution/README.md lists the versions held, their sources and what is open; tools/constitution/append.py
replays Act No. 22 of 2022 on sections 34 and 35 and checks the result against the sources.

Kind: documentation
"""

README = """# The Constitution of Sierra Leone, 1991

The Constitution of Sierra Leone, 1991 (Act No. 6 of 1991), one file per section (`sec-NNN.md`, `sec-038a.md`),
schedule (`sch-N.md`) and the preamble, with its amending Acts replayed in git history, one commit each, dated
the day each came into force:

| In force | Act | Sections |
|---|---|---|
| 1991-10-01 | Act No. 6 of 1991, the Constitution as enacted | all |
| 2002-02-07 | The Constitution of Sierra Leone (Amendment) Act, 2001 (Act No. 15 of 2001) | 38A (new), 43 |
| 2008-07-31 | The Constitution of Sierra Leone (Amendment) Act, 2008 (Act No. 9 of 2008) | 64, 66 |
| 2014-01-09 | The Constitution of Sierra Leone (Amendment) Act, 2013 (Act No. 5 of 2013) | 79, 80 |
| 2016-06-16 | The Constitution of Sierra Leone (Amendment) Act, 2016 (Act No. 10 of 2016) | 38 |
| 2022-12-22 | The Constitution of Sierra Leone (Amendment) Act, 2022 (Act No. 22 of 2022) | 34, 35 |

**This version:** as amended to Act No. 22 of 2022, in force 2022-12-22 (Supplement to the Sierra Leone Gazette
No. 89 of 22nd December, 2022; no date of commencement, so in force on publication, s. 106(3)).

**Source of the 2022 amendment:** official text of Act No. 22 of 2022 as printed by the Government Printing
Department, from SierraLII, {source} ({pdf}), retrieved {retrieved}; sha256 `{sha}`. Parliament's copy is the
same file. It is a scan; the new subsections were transcribed from the page images. `tools/constitution/append.py`
recreates the change and checks it. The earlier versions name their sources in their commits.

**Open:**

- The Constitution of Sierra Leone (Amendment) Act, 2022 amending section 32(2) (five Electoral Commissioners
  besides the Chief Electoral Commissioner) and 32(8) ("gross misconduct" for "misbehaviour"), passed by Parliament
  in July 2022: the only print found is Parliament's unsigned copy of the Bill as passed, with no Act number, date
  of assent or Gazette date, and no Gazette publication was found. Section 32 is therefore held unamended.
- The Constitution of Sierra Leone (Amendment) Bill, 2025, passed by Parliament in August 2026: not assented as
  of {retrieved} (referred to the Supreme Court in September 2026), so not in force.
"""


def git(*args: str, env: dict | None = None) -> str:
    return subprocess.run(['git', *args], capture_output=True, text=True, encoding='utf-8', check=True,
                          env=env).stdout


def replay(text: str, subs: list[tuple[int, list[str]]], name: str) -> str:
    lines = text.split('\n')
    trailing = lines[-1] == ''
    if trailing:
        lines.pop()
    for n, new in subs:
        start = next(i for i, l in enumerate(lines) if re.match(rf'(?:\d+[A-Z]?\. )?\({n}\) ', l))
        end = next((i for i in range(start + 1, len(lines)) if re.match(r'\(\d+\) ', lines[i])), len(lines))
        old = ' '.join(lines[start:end])
        if OLD_GUARD[(name, n)] not in old:
            raise SystemExit(f'{name} ({n}): the text before the Act is not as expected')
        prefix = re.match(r'(\d+[A-Z]?\. )?', lines[start]).group(1) or ''
        lines[start:end] = [prefix + new[0], *new[1:]]
    return '\n'.join(lines) + ('\n' if trailing else '')


def build(base: str) -> dict[str, str]:
    out = {}
    for name in sorted({f for f, _, _ in NEW}):
        before = git('show', f'{base}:constitution/{name}')
        out[name] = replay(before, [(n, new) for f, n, new in NEW if f == name], name)
    return out


def readme() -> str:
    return README.format(source=ACT_URL, pdf=ACT_PDF, retrieved=RETRIEVED, sha=ACT_SHA256)


def write(files: dict[str, str]) -> None:
    for name, text in {**files, 'README.md': readme()}.items():
        Path('constitution', name).write_text(text, encoding='utf-8', newline='\n')


def commit(files: dict[str, str]) -> None:
    head_ct = int(git('log', '-1', '--format=%ct', 'HEAD').strip())
    now = max(int(dt.datetime.now(dt.timezone.utc).timestamp()), head_ct)
    ident = ['-c', 'user.name=Lexifina', '-c', 'user.email=sierra-leone-law@lexifina.com']
    env = {**os.environ, 'GIT_AUTHOR_NAME': 'Act No. 22 of 2022', 'GIT_AUTHOR_EMAIL': 'act-2022-22@sierralii.invalid',
           'GIT_AUTHOR_DATE': '2022-12-22T12:00:00+00:00', 'GIT_COMMITTER_NAME': 'Lexifina',
           'GIT_COMMITTER_EMAIL': 'sierra-leone-law@lexifina.com', 'GIT_COMMITTER_DATE': f'@{now} +0000'}
    git('add', '--', *[f'constitution/{n}' for n in files])
    git(*ident, 'commit', '-q', '-m', LAW_MESSAGE.format(source=ACT_URL, sha=ACT_SHA256,
                                                         parliament=ACT_PDF_PARLIAMENT), env=env)
    env.update({'GIT_AUTHOR_NAME': 'Lexifina', 'GIT_AUTHOR_EMAIL': 'sierra-leone-law@lexifina.com',
                'GIT_AUTHOR_DATE': f'@{now} +0000'})
    git('add', '--', 'constitution/README.md', 'tools/constitution/append.py')
    git(*ident, 'commit', '-q', '-m', DOCS_MESSAGE, env=env)


def fetch(url: str, src: Path | None, name: str) -> bytes:
    if src and (src / name).exists():
        return (src / name).read_bytes()
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    data = urllib.request.urlopen(req, timeout=120).read()
    if src:
        src.mkdir(parents=True, exist_ok=True)
        (src / name).write_bytes(data)
    return data


def norm(s: str) -> str:
    s = html.unescape(s).replace('—', ' ').replace('–', ' ').replace('�', ' ')
    s = re.sub(r'[‘’“”"\']', '', s)
    s = re.sub(r'(?m)^\s*(?:\d+[A-Z]?\.\s+)?\((?:\d+|[a-z])\)\s*', ' ', s)  # (1) (a) at the start of a line
    s = re.sub(r'(?m)^\s*[a-z]\.\s+', ' ', s)                                # a. at the start of a line
    s = re.sub(r'\s+-\s*$|\s+-\s+', ' ', s, flags=re.M)
    return re.sub(r'\s+', ' ', s).strip()


def constitute_sections(page: str) -> dict[str, str]:
    page = re.sub(r'<div class="section-topic">.*?</div>', ' ', page, flags=re.S)
    out = {}
    for n in ('34', '35'):
        m = re.search(rf'<h3[^>]*>{n}\. [^<]*</h3>(.*?)<h3[^>]*>{int(n) + 1}\. ', page, re.S)
        body = re.sub(r'<li[^>]*>', '\n', m.group(1))
        body = re.sub(r'<p[^>]*>', '\n', body)
        out[f'sec-0{n}.md'] = norm(re.sub(r'<[^>]+>', ' ', body))
    return out


def check(files: dict[str, str], base: str, src: Path | None) -> bool:
    ok = True
    pdf = fetch(ACT_PDF, src, 'act-2022-22.pdf')
    sha = hashlib.sha256(pdf).hexdigest()
    print(f'(a) Act PDF sha256 {"ok" if sha == ACT_SHA256 else "DIFFERS: " + sha}')
    ok &= sha == ACT_SHA256
    if shutil.which('pdftotext') and src:
        layer = subprocess.run(['pdftotext', str(src / 'act-2022-22.pdf'), '-'], capture_output=True, text=True,
                               encoding='utf-8', errors='replace').stdout
        flat = re.sub(r'[^a-z0-9]+', ' ', layer.lower())
        for f, n, new in NEW:
            want = re.sub(r'[^a-z0-9]+', ' ', norm('\n'.join(new)).lower()).strip()
            sm = difflib.SequenceMatcher(None, flat, want, autojunk=False)
            blocks = sum(b.size for b in sm.get_matching_blocks())
            print(f'(b) {f} ({n}): {blocks / len(want):.2f} of its characters found in order in the print text layer')
    else:
        print('(b) skipped: needs pdftotext and --src')
    ocr = git('show', f'{base}:constitution-sierra-leone-amendment/text.md')
    flat = re.sub(r'[^a-z0-9]+', ' ', ocr.lower())
    for f, n, new in NEW:
        want = re.sub(r'[^a-z0-9]+', ' ', norm('\n'.join(new)).lower()).strip()
        blocks = sum(b.size for b in difflib.SequenceMatcher(None, flat, want, autojunk=False).get_matching_blocks())
        print(f'(b) {f} ({n}): {blocks / len(want):.2f} found in order in the OCR in constitution-sierra-leone-amendment/')
    page = fetch(CONSTITUTE, src, 'constitute-sierra-leone-2022.html').decode('utf-8', 'replace')
    cons = constitute_sections(page)
    for f, theirs, act in CONSTITUTE_DEPARTS:
        if theirs not in cons[f]:
            print(f'(c) listed departure not found in Constitute {f}: {theirs!r}')
            ok = False
        cons[f] = cons[f].replace(theirs, act)
    print(f'(c) Constitute departs from the Act print in {len(CONSTITUTE_DEPARTS)} places, put right before comparing')
    matched = 0
    for f, n, new in NEW:
        piece = norm('\n'.join(new))
        hit = piece in cons[f]
        matched += hit
        print(f'(c) {f} ({n}) in Constitute rev. 2022: {"match" if hit else "DIFFERS"}')
    print(f'(c) {matched}/{len(NEW)} replaced subsections match')
    ok &= matched == len(NEW)
    for f, text in files.items():
        whole = norm('\n'.join(text.split('\n')[1:]))
        print(f'(c) {f} whole section vs Constitute: {"match" if whole == cons[f] else "differs"}')
        if whole != cons[f]:
            for op in difflib.SequenceMatcher(None, whole.split(), cons[f].split()).get_opcodes():
                if op[0] != 'equal':
                    print('    ', op[0], ' '.join(whole.split()[op[1]:op[2]])[:120], '|',
                          ' '.join(cons[f].split()[op[3]:op[4]])[:120])
    for f, text in files.items():
        before = git('show', f'{base}:constitution/{f}').split('\n')
        new_lines = {l for _, _, new in NEW for l in new}
        kept = [l for l in text.split('\n') if re.sub(r'^\d+[A-Z]?\. (?=\(1\) )', '', l) not in new_lines]
        gone = [l for l in kept if l not in before]
        print(f'(d) {f}: {"other lines unchanged" if not gone else "CHANGED: " + repr(gone[:2])}')
        ok &= not gone
    return ok


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == 'named':
        # Instruments named by the Constitution, kept as whole texts: see named_acts.py.
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import named_acts
        return named_acts.main(sys.argv[2:])
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--base', default=BASE, help='the commit holding the text before the Act')
    ap.add_argument('--commit', action='store_true')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', type=Path, help='directory for the downloads')
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    files = build(args.base)
    if args.check:
        raise SystemExit(0 if check(files, args.base, args.src) else 1)
    write(files)
    if args.commit:
        commit(files)


if __name__ == '__main__':
    main()
