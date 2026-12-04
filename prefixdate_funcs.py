"""مولّد تلقائياً — مكتبة prefixdate لـ APL.

مكتبة prefixdate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prefixdate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREFIXDATE_FUNCS = {
    "بريفيكسدات_بارس": "prefixdate.parse",
    "بريفيكسدات_بارس_أجزاء": "prefixdate.parse_parts",
    "بريفيكسدات_بريسيسيون_بريسيسيون": "prefixdate.precision.Precision",
    "بريفيكسدات_فورماتس_بارس_فورمات": "prefixdate.formats.parse_format",
    "بريفيكسدات_فورماتس_بارس_فورماتس": "prefixdate.formats.parse_formats",
    "بريفيكسدات_فورماتس_ريسولف_تو_ديجيت_سنة": "prefixdate.formats.resolve_two_digit_year",
    "بريفيكسدات_نورماليز_تاريخ": "prefixdate.normalize_date",
}

PREFIXDATE_CONSTS = {
}

IMPORT_MODULES = ['prefixdate', 'prefixdate.formats', 'prefixdate.parse', 'prefixdate.precision']
IMPORT_CHECK = r"(?<![\w.])(?:prefixdate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREFIXDATE_HELP = [
    "# prefixdate - مكتبة prefixdate للغة APL",
]

_PREFIXDATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prefixdate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREFIXDATE_CONSTS:
        return PREFIXDATE_CONSTS[word]
    if word in PREFIXDATE_FUNCS:
        return PREFIXDATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREFIXDATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREFIXDATE_TOKEN.sub(_prefixdate_replace, text)
