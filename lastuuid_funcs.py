"""مولّد تلقائياً — مكتبة lastuuid لـ APL.

مكتبة lastuuid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lastuuid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LASTUUID_FUNCS = {
    "لاستويد_دوميس_جين_يد": "lastuuid.dummies.gen_id",
    "لاستويد_فاكتوريس_آخر_UUID_فاكتوري": "lastuuid.factories.LastUUIDFactory",
    "لاستويد_فاكتوريس_آخر_UUID_فاكتوري_آخر": "lastuuid.factories.LastUUIDFactory.last",
    "لاستويد_فاكتوريس_جديد_نوع_فاكتوري": "lastuuid.factories.NewTypeFactory",
    "لاستويد_لاستويد_ويد_7": "lastuuid.lastuuid.uuid7",
    "لاستويد_لاستويد_ويد_7_إلى_تاريخ_ووقت": "lastuuid.lastuuid.uuid7_to_datetime",
    "لاستويد_وتيلس_ويد_7_باوندس_فروم_تاريخ": "lastuuid.utils.uuid7_bounds_from_date",
    "لاستويد_وتيلس_ويد_7_باوندس_فروم_تاريخ_ووقت": "lastuuid.utils.uuid7_bounds_from_datetime",
}

LASTUUID_CONSTS = {
}

IMPORT_MODULES = ['lastuuid', 'lastuuid.dummies', 'lastuuid.factories', 'lastuuid.lastuuid', 'lastuuid.utils']
IMPORT_CHECK = r"(?<![\w.])(?:lastuuid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LASTUUID_HELP = [
    "# lastuuid - مكتبة lastuuid للغة APL",
]

_LASTUUID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lastuuid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LASTUUID_CONSTS:
        return LASTUUID_CONSTS[word]
    if word in LASTUUID_FUNCS:
        return LASTUUID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LASTUUID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LASTUUID_TOKEN.sub(_lastuuid_replace, text)
