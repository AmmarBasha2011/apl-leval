"""مولّد تلقائياً — مكتبة leval لـ APL.

مكتبة leval للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية leval، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LEVAL_FUNCS = {
    "ليفال_ريوريتير_وتيلس_توكينس_ار_ادجاسينت": "leval.rewriter_utils.tokens_are_adjacent",
    "ليفال_ريوريتير_وتيلس_جلب_أجزاء_فروم_داشيد_يدينتيفير_توكينس": "leval.rewriter_utils.get_parts_from_dashed_identifier_tokens",
    "ليفال_ريوريتير_وتيلس_كونفيرت_داش_يدينتيفيرس": "leval.rewriter_utils.convert_dash_identifiers",
    "ليفال_ريوريتير_وتيلس_ماك_جلويد_اسم_توكين": "leval.rewriter_utils.make_glued_name_token",
    "ليفال_ريوريتير_يفالواتور_ريوريتير_يفالواتور": "leval.rewriter_evaluator.RewriterEvaluator",
    "ليفال_ريوريتير_يفالواتور_ريوريتير_يفالواتور_بارس": "leval.rewriter_evaluator.RewriterEvaluator.parse",
    "ليفال_ريوريتير_يفالواتور_ريوريتير_يفالواتور_بروسيس_توكينس": "leval.rewriter_evaluator.RewriterEvaluator.process_tokens",
    "ليفال_ريوريتير_يفالواتور_ريوريتير_يفالواتور_ريوريت_كيورد": "leval.rewriter_evaluator.RewriterEvaluator.rewrite_keyword",
    "ليفال_ريوريتير_يفالواتور_ريوريتير_يفالواتور_ريوريت_كيوردس": "leval.rewriter_evaluator.RewriterEvaluator.rewrite_keywords",
    "ليفال_ريوريتير_يفالواتور_ريوريتير_يفالواتور_ريوريت_يكسبريسيون": "leval.rewriter_evaluator.RewriterEvaluator.rewrite_expression",
    "ليفال_سيمبل_سيمبل_يفال": "leval.simple.simple_eval",
    "ليفال_وتيلس_توكينيز_يكسبريسيون": "leval.utils.tokenize_expression",
    "ليفال_وتيلس_يكسباند_اسم": "leval.utils.expand_name",
    "ليفال_ونيفيرس_أساس_أساس_يفالواتيون_ونيفيرس": "leval.universe.base.BaseEvaluationUniverse",
    "ليفال_ونيفيرس_أساس_أساس_يفالواتيون_ونيفيرس_جلب_قيمة": "leval.universe.base.BaseEvaluationUniverse.get_value",
    "ليفال_ونيفيرس_أساس_أساس_يفالواتيون_ونيفيرس_يفالوات_بيناري_وب": "leval.universe.base.BaseEvaluationUniverse.evaluate_binary_op",
    "ليفال_ونيفيرس_أساس_أساس_يفالواتيون_ونيفيرس_يفالوات_فونكتيون": "leval.universe.base.BaseEvaluationUniverse.evaluate_function",
    "ليفال_ونيفيرس_أساس_أساس_يفالواتيون_ونيفيرس_يفالوات_منطقي_وب": "leval.universe.base.BaseEvaluationUniverse.evaluate_bool_op",
    "ليفال_ونيفيرس_افتراضي_أرقام_فقط_بينوب": "leval.universe.default.numbers_only_binop",
    "ليفال_ونيفيرس_افتراضي_يفالواتيون_ونيفيرس": "leval.universe.default.EvaluationUniverse",
    "ليفال_ونيفيرس_افتراضي_يفالواتيون_ونيفيرس_يفالوات_بيناري_وب": "leval.universe.default.EvaluationUniverse.evaluate_binary_op",
    "ليفال_ونيفيرس_افتراضي_يفالواتيون_ونيفيرس_يفالوات_منطقي_وب": "leval.universe.default.EvaluationUniverse.evaluate_bool_op",
    "ليفال_ونيفيرس_سيمبل_سيمبل_ونيفيرس": "leval.universe.simple.SimpleUniverse",
    "ليفال_ونيفيرس_سيمبل_سيمبل_ونيفيرس_جلب_قيمة": "leval.universe.simple.SimpleUniverse.get_value",
    "ليفال_ونيفيرس_سيمبل_سيمبل_ونيفيرس_يفالوات_فونكتيون": "leval.universe.simple.SimpleUniverse.evaluate_function",
    "ليفال_ونيفيرس_فيريفير_فيريفير_ونيفيرس": "leval.universe.verifier.VerifierUniverse",
    "ليفال_ونيفيرس_فيريفير_فيريفير_ونيفيرس_جلب_قيمة": "leval.universe.verifier.VerifierUniverse.get_value",
    "ليفال_ونيفيرس_فيريفير_فيريفير_ونيفيرس_يفالوات_بيناري_وب": "leval.universe.verifier.VerifierUniverse.evaluate_binary_op",
    "ليفال_ونيفيرس_فيريفير_فيريفير_ونيفيرس_يفالوات_فونكتيون": "leval.universe.verifier.VerifierUniverse.evaluate_function",
    "ليفال_ونيفيرس_فيريفير_فيريفير_ونيفيرس_يفالوات_منطقي_وب": "leval.universe.verifier.VerifierUniverse.evaluate_bool_op",
    "ليفال_ونيفيرس_ويكلي_تيبيد_جوارد_أرقام_فقط_مول": "leval.universe.weakly_typed.guard_numbers_only_mul",
    "ليفال_ونيفيرس_ويكلي_تيبيد_جوارد_نو_نص_مول": "leval.universe.weakly_typed.guard_no_string_mul",
    "ليفال_ونيفيرس_ويكلي_تيبيد_ويكلي_تيبيد_سيمبل_ونيفيرس": "leval.universe.weakly_typed.WeaklyTypedSimpleUniverse",
    "ليفال_ونيفيرس_ويكلي_تيبيد_ويكلي_تيبيد_وبيراتيون": "leval.universe.weakly_typed.weakly_typed_operation",
    "ليفال_ونيفيرس_ويكلي_تيبيد_ويكلي_تيبيد_يفالواتيون_ونيفيرس": "leval.universe.weakly_typed.WeaklyTypedEvaluationUniverse",
    "ليفال_يفالواتور_يفالواتور": "leval.evaluator.Evaluator",
    "ليفال_يفالواتور_يفالواتور_بارس": "leval.evaluator.Evaluator.parse",
    "ليفال_يفالواتور_يفالواتور_فيسيت": "leval.evaluator.Evaluator.visit",
    "ليفال_يفالواتور_يفالواتور_فيسيت_اتريبوت": "leval.evaluator.Evaluator.visit_Attribute",
    "ليفال_يفالواتور_يفالواتور_فيسيت_استدعاء": "leval.evaluator.Evaluator.visit_Call",
    "ليفال_يفالواتور_يفالواتور_فيسيت_اسم": "leval.evaluator.Evaluator.visit_Name",
    "ليفال_يفالواتور_يفالواتور_فيسيت_بين_وب": "leval.evaluator.Evaluator.visit_BinOp",
    "ليفال_يفالواتور_يفالواتور_فيسيت_صف": "leval.evaluator.Evaluator.visit_Tuple",
    "ليفال_يفالواتور_يفالواتور_فيسيت_ضبط": "leval.evaluator.Evaluator.visit_Set",
    "ليفال_يفالواتور_يفالواتور_فيسيت_كومبار": "leval.evaluator.Evaluator.visit_Compare",
    "ليفال_يفالواتور_يفالواتور_فيسيت_كونستانت": "leval.evaluator.Evaluator.visit_Constant",
    "ليفال_يفالواتور_يفالواتور_فيسيت_منطقي_وب": "leval.evaluator.Evaluator.visit_BoolOp",
    "ليفال_يفالواتور_يفالواتور_فيسيت_نص": "leval.evaluator.Evaluator.visit_Str",
    "ليفال_يفالواتور_يفالواتور_فيسيت_نوم": "leval.evaluator.Evaluator.visit_Num",
    "ليفال_يفالواتور_يفالواتور_فيسيت_وناري_وب": "leval.evaluator.Evaluator.visit_UnaryOp",
    "ليفال_يفالواتور_يفالواتور_فيسيت_يكسبريسيون": "leval.evaluator.Evaluator.visit_Expression",
    "ليفال_يفالواتور_يفالواتور_يفالوات_يكسبريسيون": "leval.evaluator.Evaluator.evaluate_expression",
    "ليفال_يكستراس_كومون_بولين_يفالواتور_كومون_بولين_يفالواتور": "leval.extras.common_boolean_evaluator.CommonBooleanEvaluator",
    "ليفال_يكستراس_كومون_بولين_يفالواتور_كومون_بولين_يفالواتور_فيريفي": "leval.extras.common_boolean_evaluator.CommonBooleanEvaluator.verify",
    "ليفال_يكستراس_كومون_بولين_يفالواتور_كومون_بولين_يفالواتور_يفالوات": "leval.extras.common_boolean_evaluator.CommonBooleanEvaluator.evaluate",
    "ليفال_يكسكس_تو_كومبليكس": "leval.excs.TooComplex",
    "ليفال_يكسكس_مهلة": "leval.excs.Timeout",
    "ليفال_يكسكس_نو_سوتش_فونكتيون": "leval.excs.NoSuchFunction",
    "ليفال_يكسكس_نو_سوتش_قيمة": "leval.excs.NoSuchValue",
    "ليفال_يكسكس_يفالواتور_خطأ": "leval.excs.EvaluatorError",
    "ليفال_يكسكس_ينفاليد_اتريبوت": "leval.excs.InvalidAttribute",
    "ليفال_يكسكس_ينفاليد_كونستانت": "leval.excs.InvalidConstant",
    "ليفال_يكسكس_ينفاليد_نود": "leval.excs.InvalidNode",
    "ليفال_يكسكس_ينفاليد_وبيراتيون": "leval.excs.InvalidOperation",
    "ليفال_يكسكس_ينفاليد_وبيراندس": "leval.excs.InvalidOperands",
}

LEVAL_CONSTS = {
    "ليفال_يكستراس_كومون_بولين_يفالواتور_DASH_SEP": "leval.extras.common_boolean_evaluator.DASH_SEP",
    "ليفال_يكستراس_كومون_بولين_يفالواتور_كيورد_بريفيكس": "leval.extras.common_boolean_evaluator.KEYWORD_PREFIX",
}

IMPORT_MODULES = ['leval', 'leval.evaluator', 'leval.excs', 'leval.extras.common_boolean_evaluator', 'leval.rewriter_evaluator', 'leval.rewriter_utils', 'leval.simple', 'leval.universe.base', 'leval.universe.default', 'leval.universe.simple', 'leval.universe.verifier', 'leval.universe.weakly_typed', 'leval.utils']
IMPORT_CHECK = r"(?<![\w.])(?:leval)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LEVAL_HELP = [
    "# leval - مكتبة leval للغة APL",
]

_LEVAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _leval_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LEVAL_CONSTS:
        return LEVAL_CONSTS[word]
    if word in LEVAL_FUNCS:
        return LEVAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LEVAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LEVAL_TOKEN.sub(_leval_replace, text)
