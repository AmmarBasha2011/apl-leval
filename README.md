Last updated: 2026-12-08

# مكتبة leval للغة APL

مكتبة leval للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `leval`.

## التثبيت

```
عمار مكتبة تحميل leval
```

أو من داخل مشروعك:

```apl
استورد leval
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `leval`، فلازم تكون متسطبة:

```
pip install leval
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 65، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليفال_ريوريتير_وتيلس_توكينس_ار_ادجاسينت` | `leval.rewriter_utils.tokens_are_adjacent` | دالة |
| `ليفال_ريوريتير_وتيلس_جلب_أجزاء_فروم_داشيد_يدينتيفير_توكينس` | `leval.rewriter_utils.get_parts_from_dashed_identifier_tokens` | دالة |
| `ليفال_ريوريتير_وتيلس_كونفيرت_داش_يدينتيفيرس` | `leval.rewriter_utils.convert_dash_identifiers` | دالة |
| `ليفال_ريوريتير_وتيلس_ماك_جلويد_اسم_توكين` | `leval.rewriter_utils.make_glued_name_token` | دالة |
| `ليفال_ريوريتير_يفالواتور_ريوريتير_يفالواتور` | `leval.rewriter_evaluator.RewriterEvaluator` | دالة |
| `ليفال_ريوريتير_يفالواتور_ريوريتير_يفالواتور_بارس` | `leval.rewriter_evaluator.RewriterEvaluator.parse` | دالة |
| `ليفال_ريوريتير_يفالواتور_ريوريتير_يفالواتور_بروسيس_توكينس` | `leval.rewriter_evaluator.RewriterEvaluator.process_tokens` | دالة |
| `ليفال_ريوريتير_يفالواتور_ريوريتير_يفالواتور_ريوريت_كيورد` | `leval.rewriter_evaluator.RewriterEvaluator.rewrite_keyword` | دالة |
| `ليفال_ريوريتير_يفالواتور_ريوريتير_يفالواتور_ريوريت_كيوردس` | `leval.rewriter_evaluator.RewriterEvaluator.rewrite_keywords` | دالة |
| `ليفال_ريوريتير_يفالواتور_ريوريتير_يفالواتور_ريوريت_يكسبريسيون` | `leval.rewriter_evaluator.RewriterEvaluator.rewrite_expression` | دالة |
| `ليفال_سيمبل_سيمبل_يفال` | `leval.simple.simple_eval` | دالة |
| `ليفال_وتيلس_توكينيز_يكسبريسيون` | `leval.utils.tokenize_expression` | دالة |
| `ليفال_وتيلس_يكسباند_اسم` | `leval.utils.expand_name` | دالة |
| `ليفال_ونيفيرس_أساس_أساس_يفالواتيون_ونيفيرس` | `leval.universe.base.BaseEvaluationUniverse` | دالة |
| `ليفال_ونيفيرس_أساس_أساس_يفالواتيون_ونيفيرس_جلب_قيمة` | `leval.universe.base.BaseEvaluationUniverse.get_value` | دالة |
| `ليفال_ونيفيرس_أساس_أساس_يفالواتيون_ونيفيرس_يفالوات_بيناري_وب` | `leval.universe.base.BaseEvaluationUniverse.evaluate_binary_op` | دالة |
| `ليفال_ونيفيرس_أساس_أساس_يفالواتيون_ونيفيرس_يفالوات_فونكتيون` | `leval.universe.base.BaseEvaluationUniverse.evaluate_function` | دالة |
| `ليفال_ونيفيرس_أساس_أساس_يفالواتيون_ونيفيرس_يفالوات_منطقي_وب` | `leval.universe.base.BaseEvaluationUniverse.evaluate_bool_op` | دالة |
| `ليفال_ونيفيرس_افتراضي_أرقام_فقط_بينوب` | `leval.universe.default.numbers_only_binop` | دالة |
| `ليفال_ونيفيرس_افتراضي_يفالواتيون_ونيفيرس` | `leval.universe.default.EvaluationUniverse` | دالة |
| `ليفال_ونيفيرس_افتراضي_يفالواتيون_ونيفيرس_يفالوات_بيناري_وب` | `leval.universe.default.EvaluationUniverse.evaluate_binary_op` | دالة |
| `ليفال_ونيفيرس_افتراضي_يفالواتيون_ونيفيرس_يفالوات_منطقي_وب` | `leval.universe.default.EvaluationUniverse.evaluate_bool_op` | دالة |
| `ليفال_ونيفيرس_سيمبل_سيمبل_ونيفيرس` | `leval.universe.simple.SimpleUniverse` | دالة |
| `ليفال_ونيفيرس_سيمبل_سيمبل_ونيفيرس_جلب_قيمة` | `leval.universe.simple.SimpleUniverse.get_value` | دالة |
| `ليفال_ونيفيرس_سيمبل_سيمبل_ونيفيرس_يفالوات_فونكتيون` | `leval.universe.simple.SimpleUniverse.evaluate_function` | دالة |
| `ليفال_ونيفيرس_فيريفير_فيريفير_ونيفيرس` | `leval.universe.verifier.VerifierUniverse` | دالة |
| `ليفال_ونيفيرس_فيريفير_فيريفير_ونيفيرس_جلب_قيمة` | `leval.universe.verifier.VerifierUniverse.get_value` | دالة |
| `ليفال_ونيفيرس_فيريفير_فيريفير_ونيفيرس_يفالوات_بيناري_وب` | `leval.universe.verifier.VerifierUniverse.evaluate_binary_op` | دالة |
| `ليفال_ونيفيرس_فيريفير_فيريفير_ونيفيرس_يفالوات_فونكتيون` | `leval.universe.verifier.VerifierUniverse.evaluate_function` | دالة |
| `ليفال_ونيفيرس_فيريفير_فيريفير_ونيفيرس_يفالوات_منطقي_وب` | `leval.universe.verifier.VerifierUniverse.evaluate_bool_op` | دالة |
| `ليفال_ونيفيرس_ويكلي_تيبيد_جوارد_أرقام_فقط_مول` | `leval.universe.weakly_typed.guard_numbers_only_mul` | دالة |
| `ليفال_ونيفيرس_ويكلي_تيبيد_جوارد_نو_نص_مول` | `leval.universe.weakly_typed.guard_no_string_mul` | دالة |
| `ليفال_ونيفيرس_ويكلي_تيبيد_ويكلي_تيبيد_سيمبل_ونيفيرس` | `leval.universe.weakly_typed.WeaklyTypedSimpleUniverse` | دالة |
| `ليفال_ونيفيرس_ويكلي_تيبيد_ويكلي_تيبيد_وبيراتيون` | `leval.universe.weakly_typed.weakly_typed_operation` | دالة |
| `ليفال_ونيفيرس_ويكلي_تيبيد_ويكلي_تيبيد_يفالواتيون_ونيفيرس` | `leval.universe.weakly_typed.WeaklyTypedEvaluationUniverse` | دالة |
| `ليفال_يفالواتور_يفالواتور` | `leval.evaluator.Evaluator` | دالة |
| `ليفال_يفالواتور_يفالواتور_بارس` | `leval.evaluator.Evaluator.parse` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت` | `leval.evaluator.Evaluator.visit` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_اتريبوت` | `leval.evaluator.Evaluator.visit_Attribute` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_استدعاء` | `leval.evaluator.Evaluator.visit_Call` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_اسم` | `leval.evaluator.Evaluator.visit_Name` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_بين_وب` | `leval.evaluator.Evaluator.visit_BinOp` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_صف` | `leval.evaluator.Evaluator.visit_Tuple` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_ضبط` | `leval.evaluator.Evaluator.visit_Set` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_كومبار` | `leval.evaluator.Evaluator.visit_Compare` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_كونستانت` | `leval.evaluator.Evaluator.visit_Constant` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_منطقي_وب` | `leval.evaluator.Evaluator.visit_BoolOp` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_نص` | `leval.evaluator.Evaluator.visit_Str` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_نوم` | `leval.evaluator.Evaluator.visit_Num` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_وناري_وب` | `leval.evaluator.Evaluator.visit_UnaryOp` | دالة |
| `ليفال_يفالواتور_يفالواتور_فيسيت_يكسبريسيون` | `leval.evaluator.Evaluator.visit_Expression` | دالة |
| `ليفال_يفالواتور_يفالواتور_يفالوات_يكسبريسيون` | `leval.evaluator.Evaluator.evaluate_expression` | دالة |
| `ليفال_يكستراس_كومون_بولين_يفالواتور_كومون_بولين_يفالواتور` | `leval.extras.common_boolean_evaluator.CommonBooleanEvaluator` | دالة |
| `ليفال_يكستراس_كومون_بولين_يفالواتور_كومون_بولين_يفالواتور_فيريفي` | `leval.extras.common_boolean_evaluator.CommonBooleanEvaluator.verify` | دالة |
| `ليفال_يكستراس_كومون_بولين_يفالواتور_كومون_بولين_يفالواتور_يفالوات` | `leval.extras.common_boolean_evaluator.CommonBooleanEvaluator.evaluate` | دالة |
| `ليفال_يكسكس_تو_كومبليكس` | `leval.excs.TooComplex` | دالة |
| `ليفال_يكسكس_مهلة` | `leval.excs.Timeout` | دالة |
| `ليفال_يكسكس_نو_سوتش_فونكتيون` | `leval.excs.NoSuchFunction` | دالة |
| `ليفال_يكسكس_نو_سوتش_قيمة` | `leval.excs.NoSuchValue` | دالة |
| `ليفال_يكسكس_يفالواتور_خطأ` | `leval.excs.EvaluatorError` | دالة |
| `ليفال_يكسكس_ينفاليد_اتريبوت` | `leval.excs.InvalidAttribute` | دالة |
| `ليفال_يكسكس_ينفاليد_كونستانت` | `leval.excs.InvalidConstant` | دالة |
| `ليفال_يكسكس_ينفاليد_نود` | `leval.excs.InvalidNode` | دالة |
| `ليفال_يكسكس_ينفاليد_وبيراتيون` | `leval.excs.InvalidOperation` | دالة |
| `ليفال_يكسكس_ينفاليد_وبيراندس` | `leval.excs.InvalidOperands` | دالة |
| `ليفال_يكستراس_كومون_بولين_يفالواتور_DASH_SEP` | `leval.extras.common_boolean_evaluator.DASH_SEP` | ثابت |
| `ليفال_يكستراس_كومون_بولين_يفالواتور_كيورد_بريفيكس` | `leval.extras.common_boolean_evaluator.KEYWORD_PREFIX` | ثابت |
