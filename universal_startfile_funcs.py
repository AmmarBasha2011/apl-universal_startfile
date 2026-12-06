"""مولّد تلقائياً — مكتبة universal_startfile لـ APL.

مكتبة startfile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية startfile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNIVERSAL_STARTFILE_FUNCS = {
    "ستارتفيل_وتيلس_ستارتفيل": "startfile.utils.startfile",
    "ستارتفيل_وتيلس_ستارتفيل_كوماند": "startfile.utils.startfile_command",
    "ستارتفيل_وتيلس_ستارتفيل_لينوكس": "startfile.utils.startfile_linux",
    "ستارتفيل_وتيلس_ستارتفيل_ماكوس": "startfile.utils.startfile_macos",
    "ستارتفيل_وتيلس_ستارتفيل_نوافذ": "startfile.utils.startfile_windows",
}

UNIVERSAL_STARTFILE_CONSTS = {
}

IMPORT_MODULES = ['startfile', 'startfile.utils']
IMPORT_CHECK = r"(?<![\w.])(?:startfile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNIVERSAL_STARTFILE_HELP = [
    "# universal_startfile - مكتبة startfile للغة APL",
]

_UNIVERSAL_STARTFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _universal_startfile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNIVERSAL_STARTFILE_CONSTS:
        return UNIVERSAL_STARTFILE_CONSTS[word]
    if word in UNIVERSAL_STARTFILE_FUNCS:
        return UNIVERSAL_STARTFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNIVERSAL_STARTFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNIVERSAL_STARTFILE_TOKEN.sub(_universal_startfile_replace, text)
