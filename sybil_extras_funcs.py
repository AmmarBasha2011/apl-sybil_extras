"""مولّد تلقائياً — مكتبة sybil_extras لـ APL.

مكتبة sybil_extras للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sybil_extras، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SYBIL_EXTRAS_FUNCS = {
    "سيبيل_يكستراس_بارسيرس_دجوت_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير": "sybil_extras.parsers.djot.thread_safe_skip.ThreadSafeSkipParser",
    "سيبيل_يكستراس_بارسيرس_دجوت_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.djot.thread_safe_skip.ThreadSafeSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_دجوت_جمّع_كل_جمّع_كل_بارسير": "sybil_extras.parsers.djot.group_all.GroupAllParser",
    "سيبيل_يكستراس_بارسيرس_دجوت_كوديبلوك_دجوت_راو_فينسيد_كود_بلوك_ليكسير": "sybil_extras.parsers.djot.codeblock.DjotRawFencedCodeBlockLexer",
    "سيبيل_يكستراس_بارسيرس_دجوت_كوديبلوك_دجوت_راو_فينسيد_كود_بلوك_ليكسير_ماك_ريجيون": "sybil_extras.parsers.djot.codeblock.DjotRawFencedCodeBlockLexer.make_region",
    "سيبيل_يكستراس_بارسيرس_دجوت_كوديبلوك_دجوت_فينسيد_كود_بلوك_ليكسير": "sybil_extras.parsers.djot.codeblock.DjotFencedCodeBlockLexer",
    "سيبيل_يكستراس_بارسيرس_دجوت_كوديبلوك_كود_بلوك_بارسير": "sybil_extras.parsers.djot.codeblock.CodeBlockParser",
    "سيبيل_يكستراس_بارسيرس_دجوت_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير": "sybil_extras.parsers.djot.custom_directive_skip.CustomDirectiveSkipParser",
    "سيبيل_يكستراس_بارسيرس_دجوت_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.djot.custom_directive_skip.CustomDirectiveSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_دجوت_ليكسيرس_ديريكتيف_ين_دجوت_كومينت_ليكسير": "sybil_extras.parsers.djot.lexers.DirectiveInDjotCommentLexer",
    "سيبيل_يكستراس_بارسيرس_دجوت_مجمّع_ساورك_مجمّع_ساورك_بارسير": "sybil_extras.parsers.djot.grouped_source.GroupedSourceParser",
    "سيبيل_يكستراس_بارسيرس_ريست_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير": "sybil_extras.parsers.rest.thread_safe_skip.ThreadSafeSkipParser",
    "سيبيل_يكستراس_بارسيرس_ريست_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.rest.thread_safe_skip.ThreadSafeSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_ريست_جمّع_كل_جمّع_كل_بارسير": "sybil_extras.parsers.rest.group_all.GroupAllParser",
    "سيبيل_يكستراس_بارسيرس_ريست_سفينكس_جينجا_2_سفينكس_جينجا_2_بارسير": "sybil_extras.parsers.rest.sphinx_jinja2.SphinxJinja2Parser",
    "سيبيل_يكستراس_بارسيرس_ريست_كوديبلوك_كود_بلوك_بارسير": "sybil_extras.parsers.rest.codeblock.CodeBlockParser",
    "سيبيل_يكستراس_بارسيرس_ريست_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير": "sybil_extras.parsers.rest.custom_directive_skip.CustomDirectiveSkipParser",
    "سيبيل_يكستراس_بارسيرس_ريست_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.rest.custom_directive_skip.CustomDirectiveSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_ريست_مجمّع_ساورك_مجمّع_ساورك_بارسير": "sybil_extras.parsers.rest.grouped_source.GroupedSourceParser",
    "سيبيل_يكستراس_بارسيرس_ماركدون_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير": "sybil_extras.parsers.markdown.thread_safe_skip.ThreadSafeSkipParser",
    "سيبيل_يكستراس_بارسيرس_ماركدون_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.markdown.thread_safe_skip.ThreadSafeSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_ماركدون_جمّع_كل_جمّع_كل_بارسير": "sybil_extras.parsers.markdown.group_all.GroupAllParser",
    "سيبيل_يكستراس_بارسيرس_ماركدون_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير": "sybil_extras.parsers.markdown.custom_directive_skip.CustomDirectiveSkipParser",
    "سيبيل_يكستراس_بارسيرس_ماركدون_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.markdown.custom_directive_skip.CustomDirectiveSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_ماركدون_مجمّع_ساورك_مجمّع_ساورك_بارسير": "sybil_extras.parsers.markdown.grouped_source.GroupedSourceParser",
    "سيبيل_يكستراس_بارسيرس_ماركدون_يت_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير": "sybil_extras.parsers.markdown_it.thread_safe_skip.ThreadSafeSkipParser",
    "سيبيل_يكستراس_بارسيرس_ماركدون_يت_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.markdown_it.thread_safe_skip.ThreadSafeSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_ماركدون_يت_جمّع_كل_جمّع_كل_بارسير": "sybil_extras.parsers.markdown_it.group_all.GroupAllParser",
    "سيبيل_يكستراس_بارسيرس_ماركدون_يت_كوديبلوك_كود_بلوك_بارسير": "sybil_extras.parsers.markdown_it.codeblock.CodeBlockParser",
    "سيبيل_يكستراس_بارسيرس_ماركدون_يت_كوديبلوك_كود_بلوك_بارسير_يفالوات": "sybil_extras.parsers.markdown_it.codeblock.CodeBlockParser.evaluate",
    "سيبيل_يكستراس_بارسيرس_ماركدون_يت_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير": "sybil_extras.parsers.markdown_it.custom_directive_skip.CustomDirectiveSkipParser",
    "سيبيل_يكستراس_بارسيرس_ماركدون_يت_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.markdown_it.custom_directive_skip.CustomDirectiveSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_ماركدون_يت_ليكسيرس_ديريكتيف_ين_HTML_كومينت_ليكسير": "sybil_extras.parsers.markdown_it.lexers.DirectiveInHTMLCommentLexer",
    "سيبيل_يكستراس_بارسيرس_ماركدون_يت_مجمّع_ساورك_مجمّع_ساورك_بارسير": "sybil_extras.parsers.markdown_it.grouped_source.GroupedSourceParser",
    "سيبيل_يكستراس_بارسيرس_مجرد_اتريبوت_مجمّع_ساورك_مجرد_اتريبوت_مجمّع_ساورك_بارسير": "sybil_extras.parsers.abstract.attribute_grouped_source.AbstractAttributeGroupedSourceParser",
    "سيبيل_يكستراس_بارسيرس_مجرد_جمّع_كل_مجرد_جمّع_كل_بارسير": "sybil_extras.parsers.abstract.group_all.AbstractGroupAllParser",
    "سيبيل_يكستراس_بارسيرس_مجرد_مجمّع_ساورك_مجرد_مجمّع_ساورك_بارسير": "sybil_extras.parsers.abstract.grouped_source.AbstractGroupedSourceParser",
    "سيبيل_يكستراس_بارسيرس_مدكس_اتريبوت_مجمّع_ساورك_اتريبوت_مجمّع_ساورك_بارسير": "sybil_extras.parsers.mdx.attribute_grouped_source.AttributeGroupedSourceParser",
    "سيبيل_يكستراس_بارسيرس_مدكس_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير": "sybil_extras.parsers.mdx.thread_safe_skip.ThreadSafeSkipParser",
    "سيبيل_يكستراس_بارسيرس_مدكس_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.mdx.thread_safe_skip.ThreadSafeSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_مدكس_جمّع_كل_جمّع_كل_بارسير": "sybil_extras.parsers.mdx.group_all.GroupAllParser",
    "سيبيل_يكستراس_بارسيرس_مدكس_كوديبلوك_كود_بلوك_بارسير": "sybil_extras.parsers.mdx.codeblock.CodeBlockParser",
    "سيبيل_يكستراس_بارسيرس_مدكس_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير": "sybil_extras.parsers.mdx.custom_directive_skip.CustomDirectiveSkipParser",
    "سيبيل_يكستراس_بارسيرس_مدكس_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.mdx.custom_directive_skip.CustomDirectiveSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_مدكس_ليكسيرس_ديريكتيف_ين_JSX_كومينت_ليكسير": "sybil_extras.parsers.mdx.lexers.DirectiveInJSXCommentLexer",
    "سيبيل_يكستراس_بارسيرس_مدكس_مجمّع_ساورك_مجمّع_ساورك_بارسير": "sybil_extras.parsers.mdx.grouped_source.GroupedSourceParser",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير": "sybil_extras.parsers.myst_parser.thread_safe_skip.ThreadSafeSkipParser",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.myst_parser.thread_safe_skip.ThreadSafeSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_جمّع_كل_جمّع_كل_بارسير": "sybil_extras.parsers.myst_parser.group_all.GroupAllParser",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_سفينكس_جينجا_2_سفينكس_جينجا_2_بارسير": "sybil_extras.parsers.myst_parser.sphinx_jinja2.SphinxJinja2Parser",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_كوديبلوك_كود_بلوك_بارسير": "sybil_extras.parsers.myst_parser.codeblock.CodeBlockParser",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_كوديبلوك_كود_بلوك_بارسير_يفالوات": "sybil_extras.parsers.myst_parser.codeblock.CodeBlockParser.evaluate",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير": "sybil_extras.parsers.myst_parser.custom_directive_skip.CustomDirectiveSkipParser",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.myst_parser.custom_directive_skip.CustomDirectiveSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_ليكسيرس_ديريكتيف_ين_HTML_كومينت_ليكسير": "sybil_extras.parsers.myst_parser.lexers.DirectiveInHTMLCommentLexer",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_ليكسيرس_ديريكتيف_ين_بيرسينت_كومينت_ليكسير": "sybil_extras.parsers.myst_parser.lexers.DirectiveInPercentCommentLexer",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_مجمّع_ساورك_مجمّع_ساورك_بارسير": "sybil_extras.parsers.myst_parser.grouped_source.GroupedSourceParser",
    "سيبيل_يكستراس_بارسيرس_ميست_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير": "sybil_extras.parsers.myst.thread_safe_skip.ThreadSafeSkipParser",
    "سيبيل_يكستراس_بارسيرس_ميست_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.myst.thread_safe_skip.ThreadSafeSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_ميست_جمّع_كل_جمّع_كل_بارسير": "sybil_extras.parsers.myst.group_all.GroupAllParser",
    "سيبيل_يكستراس_بارسيرس_ميست_سفينكس_جينجا_2_سفينكس_جينجا_2_بارسير": "sybil_extras.parsers.myst.sphinx_jinja2.SphinxJinja2Parser",
    "سيبيل_يكستراس_بارسيرس_ميست_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير": "sybil_extras.parsers.myst.custom_directive_skip.CustomDirectiveSkipParser",
    "سيبيل_يكستراس_بارسيرس_ميست_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.myst.custom_directive_skip.CustomDirectiveSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_ميست_مجمّع_ساورك_مجمّع_ساورك_بارسير": "sybil_extras.parsers.myst.grouped_source.GroupedSourceParser",
    "سيبيل_يكستراس_بارسيرس_نورج_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير": "sybil_extras.parsers.norg.thread_safe_skip.ThreadSafeSkipParser",
    "سيبيل_يكستراس_بارسيرس_نورج_ثريد_ساف_سكيب_ثريد_ساف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.norg.thread_safe_skip.ThreadSafeSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_نورج_جمّع_كل_جمّع_كل_بارسير": "sybil_extras.parsers.norg.group_all.GroupAllParser",
    "سيبيل_يكستراس_بارسيرس_نورج_كوديبلوك_كود_بلوك_بارسير": "sybil_extras.parsers.norg.codeblock.CodeBlockParser",
    "سيبيل_يكستراس_بارسيرس_نورج_كوديبلوك_نورج_فيرباتيم_رانجيد_تاج_ليكسير": "sybil_extras.parsers.norg.codeblock.NorgVerbatimRangedTagLexer",
    "سيبيل_يكستراس_بارسيرس_نورج_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير": "sybil_extras.parsers.norg.custom_directive_skip.CustomDirectiveSkipParser",
    "سيبيل_يكستراس_بارسيرس_نورج_كوستوم_ديريكتيف_سكيب_كوستوم_ديريكتيف_سكيب_بارسير_جلب_سكيبير": "sybil_extras.parsers.norg.custom_directive_skip.CustomDirectiveSkipParser.get_skipper",
    "سيبيل_يكستراس_بارسيرس_نورج_ليكسيرس_ديريكتيف_ين_نورج_كومينت_ليكسير": "sybil_extras.parsers.norg.lexers.DirectiveInNorgCommentLexer",
    "سيبيل_يكستراس_بارسيرس_نورج_مجمّع_ساورك_مجمّع_ساورك_بارسير": "sybil_extras.parsers.norg.grouped_source.GroupedSourceParser",
    "سيبيل_يكستراس_لانجواجيس_جينجا_بلوك_بويلدير": "sybil_extras.languages.JinjaBlockBuilder",
    "سيبيل_يكستراس_لانجواجيس_ديريكتيف_بويلدير": "sybil_extras.languages.DirectiveBuilder",
    "سيبيل_يكستراس_لانجواجيس_كود_بلوك_بويلدير": "sybil_extras.languages.CodeBlockBuilder",
    "سيبيل_يكستراس_لانجواجيس_ماركوب_لانجواج": "sybil_extras.languages.MarkupLanguage",
    "سيبيل_يكستراس_يفالواتورس_بلوك_اكومولاتور_بلوك_اكومولاتور_يفالواتور": "sybil_extras.evaluators.block_accumulator.BlockAccumulatorEvaluator",
    "سيبيل_يكستراس_يفالواتورس_ثريد_ساف_سكيب_ثريد_ساف_سكيبير": "sybil_extras.evaluators.thread_safe_skip.ThreadSafeSkipper",
    "سيبيل_يكستراس_يفالواتورس_ثريد_ساف_سكيب_ثريد_ساف_سكيبير_يفالوات_سكيب_يكسامبل": "sybil_extras.evaluators.thread_safe_skip.ThreadSafeSkipper.evaluate_skip_example",
    "سيبيل_يكستراس_يفالواتورس_ثريد_ساف_سكيب_ثريد_ساف_سكيبير_يفالوات_وثير_يكسامبل": "sybil_extras.evaluators.thread_safe_skip.ThreadSafeSkipper.evaluate_other_example",
    "سيبيل_يكستراس_يفالواتورس_شيل_يفالواتور_تيمب_ملف_مسار_ماكير": "sybil_extras.evaluators.shell_evaluator.TempFilePathMaker",
    "سيبيل_يكستراس_يفالواتورس_شيل_يفالواتور_ساورك_بريبارير_بيكون_ساورك_بريبارير": "sybil_extras.evaluators.shell_evaluator.source_preparer.PyconSourcePreparer",
    "سيبيل_يكستراس_يفالواتورس_شيل_يفالواتور_ساورك_بريبارير_ساورك_بريبارير": "sybil_extras.evaluators.shell_evaluator.source_preparer.SourcePreparer",
    "سيبيل_يكستراس_يفالواتورس_شيل_يفالواتور_ساورك_بريبارير_نو_وب_ساورك_بريبارير": "sybil_extras.evaluators.shell_evaluator.source_preparer.NoOpSourcePreparer",
    "سيبيل_يكستراس_يفالواتورس_شيل_يفالواتور_شيل_كوماند_يفالواتور": "sybil_extras.evaluators.shell_evaluator.ShellCommandEvaluator",
    "سيبيل_يكستراس_يفالواتورس_شيل_يفالواتور_نتيجة_ترانسفورمير_بيكون_نتيجة_ترانسفورمير": "sybil_extras.evaluators.shell_evaluator.result_transformer.PyconResultTransformer",
    "سيبيل_يكستراس_يفالواتورس_شيل_يفالواتور_نتيجة_ترانسفورمير_نتيجة_ترانسفورمير": "sybil_extras.evaluators.shell_evaluator.result_transformer.ResultTransformer",
    "سيبيل_يكستراس_يفالواتورس_شيل_يفالواتور_نتيجة_ترانسفورمير_نو_وب_نتيجة_ترانسفورمير": "sybil_extras.evaluators.shell_evaluator.result_transformer.NoOpResultTransformer",
    "سيبيل_يكستراس_يفالواتورس_شيل_يفالواتور_يكسيبتيونس_بيكون_اوتبوت_ميسماتش_خطأ": "sybil_extras.evaluators.shell_evaluator.exceptions.PyconOutputMismatchError",
    "سيبيل_يكستراس_يفالواتورس_شيل_يفالواتور_يكسيبتيونس_ينفاليد_بيكون_خطأ": "sybil_extras.evaluators.shell_evaluator.exceptions.InvalidPyconError",
    "سيبيل_يكستراس_يفالواتورس_كود_بلوك_وريتير_كود_بلوك_وريتير_يفالواتور": "sybil_extras.evaluators.code_block_writer.CodeBlockWriterEvaluator",
    "سيبيل_يكستراس_يفالواتورس_مولتي_مولتي_يفالواتور": "sybil_extras.evaluators.multi.MultiEvaluator",
    "سيبيل_يكستراس_يفالواتورس_نو_وب_نو_وب_يفالواتور": "sybil_extras.evaluators.no_op.NoOpEvaluator",
    "سيبيل_يكستراس_ينتيجراتيونس_كارفا_جينيرات_كارفا_تيستس": "sybil_extras.integrations.karva.generate_karva_tests",
}

SYBIL_EXTRAS_CONSTS = {
    "سيبيل_يكستراس_بارسيرس_مدكس_ليكسيرس_ديريكتيف_IN_JSX_كومينت_END": "sybil_extras.parsers.mdx.lexers.DIRECTIVE_IN_JSX_COMMENT_END",
    "سيبيل_يكستراس_بارسيرس_مدكس_ليكسيرس_ديريكتيف_IN_JSX_كومينت_START": "sybil_extras.parsers.mdx.lexers.DIRECTIVE_IN_JSX_COMMENT_START",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_كوستوم_ديريكتيف_سكيب_TYPE_تشيكينج": "sybil_extras.parsers.myst_parser.custom_directive_skip.TYPE_CHECKING",
    "سيبيل_يكستراس_بارسيرس_ميست_بارسير_مجمّع_ساورك_TYPE_تشيكينج": "sybil_extras.parsers.myst_parser.grouped_source.TYPE_CHECKING",
    "سيبيل_يكستراس_يفالواتورس_كود_بلوك_وريتير_كونتينت_سيباراتور_ليكسيم": "sybil_extras.evaluators.code_block_writer.CONTENT_SEPARATOR_LEXEME",
    "سيبيل_يكستراس_يفالواتورس_كود_بلوك_وريتير_كونتينت_يندينت_ليكسيم": "sybil_extras.evaluators.code_block_writer.CONTENT_INDENT_LEXEME",
}

IMPORT_MODULES = ['sybil_extras', 'sybil_extras.evaluators.block_accumulator', 'sybil_extras.evaluators.code_block_writer', 'sybil_extras.evaluators.multi', 'sybil_extras.evaluators.no_op', 'sybil_extras.evaluators.shell_evaluator', 'sybil_extras.evaluators.shell_evaluator.exceptions', 'sybil_extras.evaluators.shell_evaluator.result_transformer', 'sybil_extras.evaluators.shell_evaluator.source_preparer', 'sybil_extras.evaluators.thread_safe_skip', 'sybil_extras.integrations.karva', 'sybil_extras.languages', 'sybil_extras.parsers.abstract.attribute_grouped_source', 'sybil_extras.parsers.abstract.group_all', 'sybil_extras.parsers.abstract.grouped_source', 'sybil_extras.parsers.djot.codeblock', 'sybil_extras.parsers.djot.custom_directive_skip', 'sybil_extras.parsers.djot.group_all', 'sybil_extras.parsers.djot.grouped_source', 'sybil_extras.parsers.djot.lexers', 'sybil_extras.parsers.djot.thread_safe_skip', 'sybil_extras.parsers.markdown.custom_directive_skip', 'sybil_extras.parsers.markdown.group_all', 'sybil_extras.parsers.markdown.grouped_source', 'sybil_extras.parsers.markdown.thread_safe_skip', 'sybil_extras.parsers.markdown_it.codeblock', 'sybil_extras.parsers.markdown_it.custom_directive_skip', 'sybil_extras.parsers.markdown_it.group_all', 'sybil_extras.parsers.markdown_it.grouped_source', 'sybil_extras.parsers.markdown_it.lexers', 'sybil_extras.parsers.markdown_it.thread_safe_skip', 'sybil_extras.parsers.mdx.attribute_grouped_source', 'sybil_extras.parsers.mdx.codeblock', 'sybil_extras.parsers.mdx.custom_directive_skip', 'sybil_extras.parsers.mdx.group_all', 'sybil_extras.parsers.mdx.grouped_source', 'sybil_extras.parsers.mdx.lexers', 'sybil_extras.parsers.mdx.thread_safe_skip', 'sybil_extras.parsers.myst.custom_directive_skip', 'sybil_extras.parsers.myst.group_all', 'sybil_extras.parsers.myst.grouped_source', 'sybil_extras.parsers.myst.sphinx_jinja2', 'sybil_extras.parsers.myst.thread_safe_skip', 'sybil_extras.parsers.myst_parser.codeblock', 'sybil_extras.parsers.myst_parser.custom_directive_skip', 'sybil_extras.parsers.myst_parser.group_all', 'sybil_extras.parsers.myst_parser.grouped_source', 'sybil_extras.parsers.myst_parser.lexers', 'sybil_extras.parsers.myst_parser.sphinx_jinja2', 'sybil_extras.parsers.myst_parser.thread_safe_skip', 'sybil_extras.parsers.norg.codeblock', 'sybil_extras.parsers.norg.custom_directive_skip', 'sybil_extras.parsers.norg.group_all', 'sybil_extras.parsers.norg.grouped_source', 'sybil_extras.parsers.norg.lexers', 'sybil_extras.parsers.norg.thread_safe_skip', 'sybil_extras.parsers.rest.codeblock', 'sybil_extras.parsers.rest.custom_directive_skip', 'sybil_extras.parsers.rest.group_all', 'sybil_extras.parsers.rest.grouped_source', 'sybil_extras.parsers.rest.sphinx_jinja2', 'sybil_extras.parsers.rest.thread_safe_skip']
IMPORT_CHECK = r"(?<![\w.])(?:sybil_extras)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SYBIL_EXTRAS_HELP = [
    "# sybil_extras - مكتبة sybil_extras للغة APL",
]

_SYBIL_EXTRAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sybil_extras_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SYBIL_EXTRAS_CONSTS:
        return SYBIL_EXTRAS_CONSTS[word]
    if word in SYBIL_EXTRAS_FUNCS:
        return SYBIL_EXTRAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SYBIL_EXTRAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SYBIL_EXTRAS_TOKEN.sub(_sybil_extras_replace, text)
