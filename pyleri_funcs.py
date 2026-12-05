"""مولّد تلقائياً — مكتبة pyleri لـ APL.

مكتبة pyleri للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyleri، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLERI_FUNCS = {
    "بيليري_بريو_بريو": "pyleri.prio.Prio",
    "بيليري_تسلسل_تسلسل": "pyleri.sequence.Sequence",
    "بيليري_تشويك_تشويك": "pyleri.choice.Choice",
    "بيليري_توكين_توكين": "pyleri.token.Token",
    "بيليري_توكينس_توكينس": "pyleri.tokens.Tokens",
    "بيليري_ثيس_ثيس": "pyleri.this.This",
    "بيليري_جرامار_إنشاء_جرامار": "pyleri.grammar.create_grammar",
    "بيليري_جرامار_جرامار": "pyleri.grammar.Grammar",
    "بيليري_جرامار_جرامار_بارس": "pyleri.grammar.Grammar.parse",
    "بيليري_جرامار_جرامار_يكسبورت_بي": "pyleri.grammar.Grammar.export_py",
    "بيليري_جرامار_جرامار_يكسبورت_جافا": "pyleri.grammar.Grammar.export_java",
    "بيليري_جرامار_جرامار_يكسبورت_جس": "pyleri.grammar.Grammar.export_js",
    "بيليري_جرامار_جرامار_يكسبورت_جو": "pyleri.grammar.Grammar.export_go",
    "بيليري_جرامار_جرامار_يكسبورت_ك": "pyleri.grammar.Grammar.export_c",
    "بيليري_رول_رول": "pyleri.rule.Rule",
    "بيليري_ريجيكس_ريجيكس": "pyleri.regex.Regex",
    "بيليري_ريف_ريف": "pyleri.ref.Ref",
    "بيليري_قائمة_قائمة": "pyleri.list.List",
    "بيليري_كرر_كرر": "pyleri.repeat.Repeat",
    "بيليري_كيورد_كيورد": "pyleri.keyword.Keyword",
    "بيليري_نتيجة_نتيجة": "pyleri.result.Result",
    "بيليري_نتيجة_نتيجة_اس_نص": "pyleri.result.Result.as_str",
    "بيليري_نود_نود": "pyleri.node.Node",
    "بيليري_وبتيونال_وبتيونال": "pyleri.optional.Optional",
    "بيليري_يكسبيكتينج_يكسبيكتينج": "pyleri.expecting.Expecting",
    "بيليري_يكسبيكتينج_يكسبيكتينج_جلب_يكسبيكتينج": "pyleri.expecting.Expecting.get_expecting",
    "بيليري_يكسبيكتينج_يكسبيكتينج_حدّث": "pyleri.expecting.Expecting.update",
    "بيليري_يكسبيكتينج_يكسبيكتينج_ضبط_نمط_ريكويريد": "pyleri.expecting.Expecting.set_mode_required",
    "بيليري_يكسبيكتينج_يكسبيكتينج_يمبتي": "pyleri.expecting.Expecting.empty",
    "بيليري_يكسيبتيونس_أقصى_ريكورسيون_خطأ": "pyleri.exceptions.MaxRecursionError",
    "بيليري_يكسيبتيونس_اسم_اسيجنيد_خطأ": "pyleri.exceptions.NameAssignedError",
    "بيليري_يكسيبتيونس_بارس_خطأ": "pyleri.exceptions.ParseError",
    "بيليري_يكسيبتيونس_ري_كيوردس_تشانجيد_خطأ": "pyleri.exceptions.ReKeywordsChangedError",
    "بيليري_يكسيبتيونس_كومبيل_خطأ": "pyleri.exceptions.CompileError",
    "بيليري_يكسيبتيونس_كيورد_خطأ": "pyleri.exceptions.KeywordError",
    "بيليري_يكسيبتيونس_ميسينج_بدء_خطأ": "pyleri.exceptions.MissingStartError",
    "بيليري_يكسيبتيونس_ميسينج_ريف_خطأ": "pyleri.exceptions.MissingRefError",
    "بيليري_يكسيبتيونس_ونوسيد_يليمينت_خطأ": "pyleri.exceptions.UnusedElementError",
    "بيليري_يليمينتس_جافا_يكسبورت": "pyleri.elements.java_export",
    "بيليري_يليمينتس_جو_يكسبورت": "pyleri.elements.go_export",
    "بيليري_يليمينتس_ك_يكسبورت": "pyleri.elements.c_export",
    "بيليري_يليمينتس_كاب_كاس": "pyleri.elements.cap_case",
    "بيليري_يليمينتس_كاميل_كاس": "pyleri.elements.camel_case",
    "بيليري_يليمينتس_ناميد_يليمينت": "pyleri.elements.NamedElement",
    "بيليري_يليمينتس_يليمينت": "pyleri.elements.Element",
}

PYLERI_CONSTS = {
    "بيليري_جرامار_جرامار_C_تارجيت": "pyleri.grammar.Grammar.C_TARGET",
    "بيليري_جرامار_جرامار_C_تيمبلات_C": "pyleri.grammar.Grammar.C_TEMPLATE_C",
    "بيليري_جرامار_جرامار_C_تيمبلات_H": "pyleri.grammar.Grammar.C_TEMPLATE_H",
    "بيليري_جرامار_جرامار_C_يندينتاتيون": "pyleri.grammar.Grammar.C_INDENTATION",
    "بيليري_جرامار_جرامار_GO_باكاج": "pyleri.grammar.Grammar.GO_PACKAGE",
    "بيليري_جرامار_جرامار_GO_تيمبلات": "pyleri.grammar.Grammar.GO_TEMPLATE",
    "بيليري_جرامار_جرامار_GO_يندينتاتيون": "pyleri.grammar.Grammar.GO_INDENTATION",
    "بيليري_جرامار_جرامار_JAVA_تيمبلات": "pyleri.grammar.Grammar.JAVA_TEMPLATE",
    "بيليري_جرامار_جرامار_JAVA_يندينتاتيون": "pyleri.grammar.Grammar.JAVA_INDENTATION",
    "بيليري_جرامار_جرامار_JS_ES6_يمبورت_يكسبورت_تيمبلات": "pyleri.grammar.Grammar.JS_ES6_IMPORT_EXPORT_TEMPLATE",
    "بيليري_جرامار_جرامار_JS_مودول_NAME": "pyleri.grammar.Grammar.JS_MODULE_NAME",
    "بيليري_جرامار_جرامار_JS_نافذة_تيمبلات": "pyleri.grammar.Grammar.JS_WINDOW_TEMPLATE",
    "بيليري_جرامار_جرامار_JS_يندينتاتيون": "pyleri.grammar.Grammar.JS_INDENTATION",
    "بيليري_جرامار_جرامار_PY_تيمبلات": "pyleri.grammar.Grammar.PY_TEMPLATE",
    "بيليري_جرامار_جرامار_PY_مودول_NAME": "pyleri.grammar.Grammar.PY_MODULE_NAME",
    "بيليري_جرامار_جرامار_PY_يندينتاتيون": "pyleri.grammar.Grammar.PY_INDENTATION",
}

IMPORT_MODULES = ['pyleri', 'pyleri.choice', 'pyleri.elements', 'pyleri.exceptions', 'pyleri.expecting', 'pyleri.grammar', 'pyleri.keyword', 'pyleri.list', 'pyleri.node', 'pyleri.optional', 'pyleri.prio', 'pyleri.ref', 'pyleri.regex', 'pyleri.repeat', 'pyleri.result', 'pyleri.rule', 'pyleri.sequence', 'pyleri.this', 'pyleri.token', 'pyleri.tokens']
IMPORT_CHECK = r"(?<![\w.])(?:pyleri)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLERI_HELP = [
    "# pyleri - مكتبة pyleri للغة APL",
]

_PYLERI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyleri_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLERI_CONSTS:
        return PYLERI_CONSTS[word]
    if word in PYLERI_FUNCS:
        return PYLERI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLERI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLERI_TOKEN.sub(_pyleri_replace, text)
