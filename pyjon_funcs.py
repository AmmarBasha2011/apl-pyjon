"""مولّد تلقائياً — مكتبة pyjon لـ APL.

مكتبة pyjon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyjon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYJON_FUNCS = {
    "بيجون_وتيلس_أساس_كونفيرتير_ديسيمال_إلى_ن": "pyjon.utils.base_converter.decimal_to_n",
    "بيجون_وتيلس_أساس_كونفيرتير_ن_إلى_م": "pyjon.utils.base_converter.n_to_m",
    "بيجون_وتيلس_مين_إنشاء_فونكتيون": "pyjon.utils.main.create_function",
    "بيجون_وتيلس_مين_جلب_سيكور_فيلينام": "pyjon.utils.main.get_secure_filename",
    "بيجون_وتيلس_مين_سوبستيتوت": "pyjon.utils.main.substitute",
    "بيجون_وتيلس_مين_سينجليتون": "pyjon.utils.main.Singleton",
    "بيجون_وتيلس_مين_يندينت": "pyjon.utils.main.indent",
}

PYJON_CONSTS = {
}

IMPORT_MODULES = ['pyjon', 'pyjon.utils.base_converter', 'pyjon.utils.main']
IMPORT_CHECK = r"(?<![\w.])(?:pyjon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYJON_HELP = [
    "# pyjon - مكتبة pyjon للغة APL",
]

_PYJON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyjon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYJON_CONSTS:
        return PYJON_CONSTS[word]
    if word in PYJON_FUNCS:
        return PYJON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYJON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYJON_TOKEN.sub(_pyjon_replace, text)
