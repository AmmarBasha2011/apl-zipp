"""مولّد تلقائياً — مكتبة zipp لـ APL.

مسارات ملفات ZIP.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zipp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZIPP_FUNCS = {
    "زيب_جلوب_ترانسلاتور": "zipp.glob.Translator",
    "زيب_جلوب_ترانسلاتور_ترانسلات": "zipp.glob.Translator.translate",
    "زيب_جلوب_ترانسلاتور_ترانسلات_كور": "zipp.glob.Translator.translate_core",
    "زيب_جلوب_ترانسلاتور_ريبلاك": "zipp.glob.Translator.replace",
    "زيب_جلوب_ترانسلاتور_ريستريكت_رجلوب": "zipp.glob.Translator.restrict_rglob",
    "زيب_جلوب_ترانسلاتور_ستار_نوت_يمبتي": "zipp.glob.Translator.star_not_empty",
    "زيب_جلوب_ترانسلاتور_طابق_ديرس": "zipp.glob.Translator.match_dirs",
    "زيب_جلوب_ترانسلاتور_مدّد": "zipp.glob.Translator.extend",
    "زيب_جلوب_سيبارات": "zipp.glob.separate",
    "زيب_فاست_لوكوب": "zipp.FastLookup",
    "زيب_فاست_لوكوب_ناميليست": "zipp.FastLookup.namelist",
    "زيب_كومبات_بي_313_ابلي": "zipp.compat.py313.apply",
    "زيب_كومبات_بي_313_ريبلاك": "zipp.compat.py313.replace",
    "زيب_كومبات_بي_313_كومبوس": "zipp.compat.py313.compose",
    "زيب_كومبات_بي_313_يدينتيتي": "zipp.compat.py313.identity",
    "زيب_كومبات_وفيرلي_هاشابل_ناميسباك": "zipp.compat.overlay.HashableNamespace",
    "زيب_كومبليت_ديرس": "zipp.CompleteDirs",
    "زيب_كومبليت_ديرس_جيتينفو": "zipp.CompleteDirs.getinfo",
    "زيب_كومبليت_ديرس_ريسولف_دير": "zipp.CompleteDirs.resolve_dir",
    "زيب_كومبليت_ديرس_ماك": "zipp.CompleteDirs.make",
    "زيب_كومبليت_ديرس_ناميليست": "zipp.CompleteDirs.namelist",
    "زيب_كومبليت_ديرس_ينجيكت": "zipp.CompleteDirs.inject",
    "زيب_مسار": "zipp.Path",
    "زيب_مسار_افتح": "zipp.Path.open",
    "زيب_مسار_اقرأ_بايتات": "zipp.Path.read_bytes",
    "زيب_مسار_اقرأ_نص": "zipp.Path.read_text",
    "زيب_مسار_جلوب": "zipp.Path.glob",
    "زيب_مسار_جوينباث": "zipp.Path.joinpath",
    "زيب_مسار_رجلوب": "zipp.Path.rglob",
    "زيب_مسار_ريلاتيف_إلى": "zipp.Path.relative_to",
    "زيب_مسار_طابق": "zipp.Path.match",
    "زيب_مسار_هل_دير": "zipp.Path.is_dir",
    "زيب_مسار_هل_سيملينك": "zipp.Path.is_symlink",
    "زيب_مسار_هل_ملف": "zipp.Path.is_file",
    "زيب_مسار_يتيردير": "zipp.Path.iterdir",
    "زيب_مسار_يكسيستس": "zipp.Path.exists",
    "زيب_ينيتياليزيد_حالة": "zipp.InitializedState",
}

ZIPP_CONSTS = {
}

IMPORT_MODULES = ['zipp', 'zipp.compat.overlay', 'zipp.compat.py313', 'zipp.glob']
IMPORT_CHECK = r"(?<![\w.])(?:zipp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZIPP_HELP = [
    "# zipp - مسارات ملفات ZIP",
]

_ZIPP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zipp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZIPP_CONSTS:
        return ZIPP_CONSTS[word]
    if word in ZIPP_FUNCS:
        return ZIPP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZIPP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZIPP_TOKEN.sub(_zipp_replace, text)
