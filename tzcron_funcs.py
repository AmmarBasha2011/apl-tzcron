"""مولّد تلقائياً — مكتبة tzcron لـ APL.

مكتبة tzcron للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tzcron، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TZCRON_FUNCS = {
    "تزكرون_أسبوع_يوم_بارسير": "tzcron.WeekDayParser",
    "تزكرون_بارس_كرون": "tzcron.parse_cron",
    "تزكرون_بارسير": "tzcron.Parser",
    "تزكرون_بارسير_بارس": "tzcron.Parser.parse",
    "تزكرون_بروسيس": "tzcron.process",
    "تزكرون_جلب_سنة_صفّي": "tzcron.get_year_filter",
    "تزكرون_دقيقة_بارسير": "tzcron.MinuteParser",
    "تزكرون_ساعة_بارسير": "tzcron.HourParser",
    "تزكرون_ستشيدول": "tzcron.Schedule",
    "تزكرون_شهر_بارسير": "tzcron.MonthParser",
    "تزكرون_شهر_يوم_بارسير": "tzcron.MonthDayParser",
    "تزكرون_ينفاليد_يكسبريسيون": "tzcron.InvalidExpression",
}

TZCRON_CONSTS = {
    "تزكرون_أسبوع_يوم_بارسير_MAX_VALUE": "tzcron.WeekDayParser.MAX_VALUE",
    "تزكرون_أسبوع_يوم_بارسير_MIN_VALUE": "tzcron.WeekDayParser.MIN_VALUE",
    "تزكرون_دقيقة_بارسير_MAX_VALUE": "tzcron.MinuteParser.MAX_VALUE",
    "تزكرون_دقيقة_بارسير_MIN_VALUE": "tzcron.MinuteParser.MIN_VALUE",
    "تزكرون_ساعة_بارسير_MAX_VALUE": "tzcron.HourParser.MAX_VALUE",
    "تزكرون_ساعة_بارسير_MIN_VALUE": "tzcron.HourParser.MIN_VALUE",
    "تزكرون_شهر_بارسير_MAX_VALUE": "tzcron.MonthParser.MAX_VALUE",
    "تزكرون_شهر_بارسير_MIN_VALUE": "tzcron.MonthParser.MIN_VALUE",
    "تزكرون_شهر_يوم_بارسير_MAX_VALUE": "tzcron.MonthDayParser.MAX_VALUE",
    "تزكرون_شهر_يوم_بارسير_MIN_VALUE": "tzcron.MonthDayParser.MIN_VALUE",
}

IMPORT_MODULES = ['tzcron']
IMPORT_CHECK = r"(?<![\w.])(?:tzcron)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TZCRON_HELP = [
    "# tzcron - مكتبة tzcron للغة APL",
]

_TZCRON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tzcron_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TZCRON_CONSTS:
        return TZCRON_CONSTS[word]
    if word in TZCRON_FUNCS:
        return TZCRON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TZCRON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TZCRON_TOKEN.sub(_tzcron_replace, text)
