"""مولّد تلقائياً — مكتبة reverse_geocode لـ APL.

مكتبة reverse_geocode للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية reverse_geocode، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REVERSE_GEOCODE_FUNCS = {
    "اعكس_جيوكود_جلب": "reverse_geocode.get",
    "اعكس_جيوكود_جيوكود_بيانات": "reverse_geocode.GeocodeData",
    "اعكس_جيوكود_جيوكود_بيانات_كويري": "reverse_geocode.GeocodeData.query",
    "اعكس_جيوكود_سيرتش": "reverse_geocode.search",
    "اعكس_جيوكود_سينجليتون": "reverse_geocode.Singleton",
}

REVERSE_GEOCODE_CONSTS = {
    "اعكس_جيوكود_STATE_CODE_URL": "reverse_geocode.STATE_CODE_URL",
    "اعكس_جيوكود_جيوكود_URL": "reverse_geocode.GEOCODE_URL",
    "اعكس_جيوكود_جيوكود_فيلينام": "reverse_geocode.GEOCODE_FILENAME",
    "اعكس_جيوكود_كاونتي_CODE_URL": "reverse_geocode.COUNTY_CODE_URL",
}

IMPORT_MODULES = ['reverse_geocode']
IMPORT_CHECK = r"(?<![\w.])(?:reverse_geocode)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REVERSE_GEOCODE_HELP = [
    "# reverse_geocode - مكتبة reverse_geocode للغة APL",
]

_REVERSE_GEOCODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _reverse_geocode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REVERSE_GEOCODE_CONSTS:
        return REVERSE_GEOCODE_CONSTS[word]
    if word in REVERSE_GEOCODE_FUNCS:
        return REVERSE_GEOCODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REVERSE_GEOCODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REVERSE_GEOCODE_TOKEN.sub(_reverse_geocode_replace, text)
