"""مولّد تلقائياً — مكتبة dirprint لـ APL.

مكتبة dir_print للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dir_print، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIRPRINT_FUNCS = {
    "دير_برينت_مين_باتيرن_مطابقات": "dir_print.main.pattern_matches",
    "دير_برينت_مين_برينت_دير_ستروكتور": "dir_print.main.print_dir_structure",
    "دير_برينت_مين_برينت_ملف_كونتينتس": "dir_print.main.print_file_contents",
    "دير_برينت_مين_حمّل_جيتيجنور_باتيرنس": "dir_print.main.load_gitignore_patterns",
    "دير_برينت_مين_دير_برينت": "dir_print.main.dir_print",
    "دير_برينت_مين_كالكولات_سطر_كاونتس": "dir_print.main.calculate_line_counts",
    "دير_برينت_مين_مين": "dir_print.main.main",
}

DIRPRINT_CONSTS = {
}

IMPORT_MODULES = ['dir_print', 'dir_print.main']
IMPORT_CHECK = r"(?<![\w.])(?:dir_print)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIRPRINT_HELP = [
    "# dirprint - مكتبة dir_print للغة APL",
]

_DIRPRINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dirprint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIRPRINT_CONSTS:
        return DIRPRINT_CONSTS[word]
    if word in DIRPRINT_FUNCS:
        return DIRPRINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIRPRINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIRPRINT_TOKEN.sub(_dirprint_replace, text)
