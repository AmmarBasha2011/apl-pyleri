# مكتبة pyleri للغة APL

مكتبة pyleri للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyleri`.

## التثبيت

```
عمار مكتبة تحميل pyleri
```

أو من داخل مشروعك:

```apl
استورد pyleri
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyleri`، فلازم تكون متسطبة:

```
pip install pyleri
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 45، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيليري_بريو_بريو` | `pyleri.prio.Prio` | دالة |
| `بيليري_تسلسل_تسلسل` | `pyleri.sequence.Sequence` | دالة |
| `بيليري_تشويك_تشويك` | `pyleri.choice.Choice` | دالة |
| `بيليري_توكين_توكين` | `pyleri.token.Token` | دالة |
| `بيليري_توكينس_توكينس` | `pyleri.tokens.Tokens` | دالة |
| `بيليري_ثيس_ثيس` | `pyleri.this.This` | دالة |
| `بيليري_جرامار_إنشاء_جرامار` | `pyleri.grammar.create_grammar` | دالة |
| `بيليري_جرامار_جرامار` | `pyleri.grammar.Grammar` | دالة |
| `بيليري_جرامار_جرامار_بارس` | `pyleri.grammar.Grammar.parse` | دالة |
| `بيليري_جرامار_جرامار_يكسبورت_بي` | `pyleri.grammar.Grammar.export_py` | دالة |
| `بيليري_جرامار_جرامار_يكسبورت_جافا` | `pyleri.grammar.Grammar.export_java` | دالة |
| `بيليري_جرامار_جرامار_يكسبورت_جس` | `pyleri.grammar.Grammar.export_js` | دالة |
| `بيليري_جرامار_جرامار_يكسبورت_جو` | `pyleri.grammar.Grammar.export_go` | دالة |
| `بيليري_جرامار_جرامار_يكسبورت_ك` | `pyleri.grammar.Grammar.export_c` | دالة |
| `بيليري_رول_رول` | `pyleri.rule.Rule` | دالة |
| `بيليري_ريجيكس_ريجيكس` | `pyleri.regex.Regex` | دالة |
| `بيليري_ريف_ريف` | `pyleri.ref.Ref` | دالة |
| `بيليري_قائمة_قائمة` | `pyleri.list.List` | دالة |
| `بيليري_كرر_كرر` | `pyleri.repeat.Repeat` | دالة |
| `بيليري_كيورد_كيورد` | `pyleri.keyword.Keyword` | دالة |
| `بيليري_نتيجة_نتيجة` | `pyleri.result.Result` | دالة |
| `بيليري_نتيجة_نتيجة_اس_نص` | `pyleri.result.Result.as_str` | دالة |
| `بيليري_نود_نود` | `pyleri.node.Node` | دالة |
| `بيليري_وبتيونال_وبتيونال` | `pyleri.optional.Optional` | دالة |
| `بيليري_يكسبيكتينج_يكسبيكتينج` | `pyleri.expecting.Expecting` | دالة |
| `بيليري_يكسبيكتينج_يكسبيكتينج_جلب_يكسبيكتينج` | `pyleri.expecting.Expecting.get_expecting` | دالة |
| `بيليري_يكسبيكتينج_يكسبيكتينج_حدّث` | `pyleri.expecting.Expecting.update` | دالة |
| `بيليري_يكسبيكتينج_يكسبيكتينج_ضبط_نمط_ريكويريد` | `pyleri.expecting.Expecting.set_mode_required` | دالة |
| `بيليري_يكسبيكتينج_يكسبيكتينج_يمبتي` | `pyleri.expecting.Expecting.empty` | دالة |
| `بيليري_يكسيبتيونس_أقصى_ريكورسيون_خطأ` | `pyleri.exceptions.MaxRecursionError` | دالة |
| `بيليري_يكسيبتيونس_اسم_اسيجنيد_خطأ` | `pyleri.exceptions.NameAssignedError` | دالة |
| `بيليري_يكسيبتيونس_بارس_خطأ` | `pyleri.exceptions.ParseError` | دالة |
| `بيليري_يكسيبتيونس_ري_كيوردس_تشانجيد_خطأ` | `pyleri.exceptions.ReKeywordsChangedError` | دالة |
| `بيليري_يكسيبتيونس_كومبيل_خطأ` | `pyleri.exceptions.CompileError` | دالة |
| `بيليري_يكسيبتيونس_كيورد_خطأ` | `pyleri.exceptions.KeywordError` | دالة |
| `بيليري_يكسيبتيونس_ميسينج_بدء_خطأ` | `pyleri.exceptions.MissingStartError` | دالة |
| `بيليري_يكسيبتيونس_ميسينج_ريف_خطأ` | `pyleri.exceptions.MissingRefError` | دالة |
| `بيليري_يكسيبتيونس_ونوسيد_يليمينت_خطأ` | `pyleri.exceptions.UnusedElementError` | دالة |
| `بيليري_يليمينتس_جافا_يكسبورت` | `pyleri.elements.java_export` | دالة |
| `بيليري_يليمينتس_جو_يكسبورت` | `pyleri.elements.go_export` | دالة |
| `بيليري_يليمينتس_ك_يكسبورت` | `pyleri.elements.c_export` | دالة |
| `بيليري_يليمينتس_كاب_كاس` | `pyleri.elements.cap_case` | دالة |
| `بيليري_يليمينتس_كاميل_كاس` | `pyleri.elements.camel_case` | دالة |
| `بيليري_يليمينتس_ناميد_يليمينت` | `pyleri.elements.NamedElement` | دالة |
| `بيليري_يليمينتس_يليمينت` | `pyleri.elements.Element` | دالة |
| `بيليري_جرامار_جرامار_C_تارجيت` | `pyleri.grammar.Grammar.C_TARGET` | ثابت |
| `بيليري_جرامار_جرامار_C_تيمبلات_C` | `pyleri.grammar.Grammar.C_TEMPLATE_C` | ثابت |
| `بيليري_جرامار_جرامار_C_تيمبلات_H` | `pyleri.grammar.Grammar.C_TEMPLATE_H` | ثابت |
| `بيليري_جرامار_جرامار_C_يندينتاتيون` | `pyleri.grammar.Grammar.C_INDENTATION` | ثابت |
| `بيليري_جرامار_جرامار_GO_باكاج` | `pyleri.grammar.Grammar.GO_PACKAGE` | ثابت |
| `بيليري_جرامار_جرامار_GO_تيمبلات` | `pyleri.grammar.Grammar.GO_TEMPLATE` | ثابت |
| `بيليري_جرامار_جرامار_GO_يندينتاتيون` | `pyleri.grammar.Grammar.GO_INDENTATION` | ثابت |
| `بيليري_جرامار_جرامار_JAVA_تيمبلات` | `pyleri.grammar.Grammar.JAVA_TEMPLATE` | ثابت |
| `بيليري_جرامار_جرامار_JAVA_يندينتاتيون` | `pyleri.grammar.Grammar.JAVA_INDENTATION` | ثابت |
| `بيليري_جرامار_جرامار_JS_ES6_يمبورت_يكسبورت_تيمبلات` | `pyleri.grammar.Grammar.JS_ES6_IMPORT_EXPORT_TEMPLATE` | ثابت |
| `بيليري_جرامار_جرامار_JS_مودول_NAME` | `pyleri.grammar.Grammar.JS_MODULE_NAME` | ثابت |
| `بيليري_جرامار_جرامار_JS_نافذة_تيمبلات` | `pyleri.grammar.Grammar.JS_WINDOW_TEMPLATE` | ثابت |
| `بيليري_جرامار_جرامار_JS_يندينتاتيون` | `pyleri.grammar.Grammar.JS_INDENTATION` | ثابت |
| `بيليري_جرامار_جرامار_PY_تيمبلات` | `pyleri.grammar.Grammar.PY_TEMPLATE` | ثابت |
| `بيليري_جرامار_جرامار_PY_مودول_NAME` | `pyleri.grammar.Grammar.PY_MODULE_NAME` | ثابت |
| `بيليري_جرامار_جرامار_PY_يندينتاتيون` | `pyleri.grammar.Grammar.PY_INDENTATION` | ثابت |
