"""مولّد تلقائياً — مكتبة slicerator لـ APL.

مكتبة slicerator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية slicerator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SLICERATOR_FUNCS = {
    "سليسيراتور_بروباجات_اتر": "slicerator.propagate_attr",
    "سليسيراتور_بيبيلين": "slicerator.Pipeline",
    "سليسيراتور_بيبيلين_2": "slicerator.pipeline",
    "سليسيراتور_سليسيبل_اتريبوت": "slicerator.SliceableAttribute",
    "سليسيراتور_سليسيراتور": "slicerator.Slicerator",
    "سليسيراتور_سليسيراتور_فروم_فونك": "slicerator.Slicerator.from_func",
    "سليسيراتور_سليسيراتور_فروم_كلاس": "slicerator.Slicerator.from_class",
    "سليسيراتور_فهرس_اتر": "slicerator.index_attr",
    "سليسيراتور_مفتاح_إلى_ينديسيس": "slicerator.key_to_indices",
}

SLICERATOR_CONSTS = {
}

IMPORT_MODULES = ['slicerator']
IMPORT_CHECK = r"(?<![\w.])(?:slicerator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SLICERATOR_HELP = [
    "# slicerator - مكتبة slicerator للغة APL",
]

_SLICERATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _slicerator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SLICERATOR_CONSTS:
        return SLICERATOR_CONSTS[word]
    if word in SLICERATOR_FUNCS:
        return SLICERATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SLICERATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SLICERATOR_TOKEN.sub(_slicerator_replace, text)
