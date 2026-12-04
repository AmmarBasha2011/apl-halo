"""مولّد تلقائياً — مكتبة halo لـ APL.

مكتبة halo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية halo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HALO_FUNCS = {
    "هالو_كورسور_شو": "halo.cursor.show",
    "هالو_كورسور_هيد": "halo.cursor.hide",
    "هالو_هالو_نوتيبوك_هالو_نوتيبوك": "halo.halo_notebook.HaloNotebook",
    "هالو_هالو_نوتيبوك_هالو_نوتيبوك_إيقاف_اند_بيرسيست": "halo.halo_notebook.HaloNotebook.stop_and_persist",
    "هالو_هالو_نوتيبوك_هالو_نوتيبوك_امسح": "halo.halo_notebook.HaloNotebook.clear",
    "هالو_هالو_نوتيبوك_هالو_نوتيبوك_بدء": "halo.halo_notebook.HaloNotebook.start",
    "هالو_هالو_هالو": "halo.halo.Halo",
    "هالو_هالو_هالو_إيقاف": "halo.halo.Halo.stop",
    "هالو_هالو_هالو_إيقاف_اند_بيرسيست": "halo.halo.Halo.stop_and_persist",
    "هالو_هالو_هالو_امسح": "halo.halo.Halo.clear",
    "هالو_هالو_هالو_بدء": "halo.halo.Halo.start",
    "هالو_هالو_هالو_ريندير": "halo.halo.Halo.render",
    "هالو_هالو_هالو_سوكسيد": "halo.halo.Halo.succeed",
    "هالو_هالو_هالو_فرام": "halo.halo.Halo.frame",
    "هالو_هالو_هالو_فيل": "halo.halo.Halo.fail",
    "هالو_هالو_هالو_معلومات": "halo.halo.Halo.info",
    "هالو_هالو_هالو_نص_فرام": "halo.halo.Halo.text_frame",
    "هالو_هالو_هالو_وارن": "halo.halo.Halo.warn",
}

HALO_CONSTS = {
    "هالو_هالو_هالو_CLEAR_LINE": "halo.halo.Halo.CLEAR_LINE",
}

IMPORT_MODULES = ['halo', 'halo.cursor', 'halo.halo', 'halo.halo_notebook']
IMPORT_CHECK = r"(?<![\w.])(?:halo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HALO_HELP = [
    "# halo - مكتبة halo للغة APL",
]

_HALO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _halo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HALO_CONSTS:
        return HALO_CONSTS[word]
    if word in HALO_FUNCS:
        return HALO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HALO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HALO_TOKEN.sub(_halo_replace, text)
