"""مولّد تلقائياً — مكتبة genson لـ APL.

مكتبة genson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية genson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GENSON_FUNCS = {
    "جينسون_ستشيما_بويلدير_ستشيما": "genson.schema.builder.Schema",
    "جينسون_ستشيما_بويلدير_ستشيما_إلى_قاموس": "genson.schema.builder.Schema.to_dict",
    "جينسون_ستشيما_بويلدير_ستشيما_بويلدير": "genson.schema.builder.SchemaBuilder",
    "جينسون_ستشيما_بويلدير_ستشيما_بويلدير_أضف_ستشيما": "genson.schema.builder.SchemaBuilder.add_schema",
    "جينسون_ستشيما_بويلدير_ستشيما_بويلدير_أضف_وبجيكت": "genson.schema.builder.SchemaBuilder.add_object",
    "جينسون_ستشيما_بويلدير_ستشيما_بويلدير_إلى_جسون": "genson.schema.builder.SchemaBuilder.to_json",
    "جينسون_ستشيما_بويلدير_ستشيما_بويلدير_إلى_ستشيما": "genson.schema.builder.SchemaBuilder.to_schema",
    "جينسون_ستشيما_ستراتيجيس_أساس_تيبيد_ستشيما_ستراتيجي": "genson.schema.strategies.base.TypedSchemaStrategy",
    "جينسون_ستشيما_ستراتيجيس_أساس_تيبيد_ستشيما_ستراتيجي_إلى_ستشيما": "genson.schema.strategies.base.TypedSchemaStrategy.to_schema",
    "جينسون_ستشيما_ستراتيجيس_أساس_تيبيد_ستشيما_ستراتيجي_طابق_ستشيما": "genson.schema.strategies.base.TypedSchemaStrategy.match_schema",
    "جينسون_ستشيما_ستراتيجيس_أساس_تيبيد_ستشيما_ستراتيجي_طابق_وبجيكت": "genson.schema.strategies.base.TypedSchemaStrategy.match_object",
    "جينسون_ستشيما_ستراتيجيس_أساس_ستشيما_ستراتيجي": "genson.schema.strategies.base.SchemaStrategy",
    "جينسون_ستشيما_ستراتيجيس_أساس_ستشيما_ستراتيجي_أضف_ستشيما": "genson.schema.strategies.base.SchemaStrategy.add_schema",
    "جينسون_ستشيما_ستراتيجيس_أساس_ستشيما_ستراتيجي_أضف_وبجيكت": "genson.schema.strategies.base.SchemaStrategy.add_object",
    "جينسون_ستشيما_ستراتيجيس_أساس_ستشيما_ستراتيجي_إلى_ستشيما": "genson.schema.strategies.base.SchemaStrategy.to_schema",
    "جينسون_ستشيما_ستراتيجيس_أساس_ستشيما_ستراتيجي_طابق_ستشيما": "genson.schema.strategies.base.SchemaStrategy.match_schema",
    "جينسون_ستشيما_ستراتيجيس_أساس_ستشيما_ستراتيجي_طابق_وبجيكت": "genson.schema.strategies.base.SchemaStrategy.match_object",
    "جينسون_ستشيما_ستراتيجيس_اري_أساس_اري": "genson.schema.strategies.array.BaseArray",
    "جينسون_ستشيما_ستراتيجيس_اري_أساس_اري_إلى_ستشيما": "genson.schema.strategies.array.BaseArray.to_schema",
    "جينسون_ستشيما_ستراتيجيس_اري_أساس_اري_طابق_وبجيكت": "genson.schema.strategies.array.BaseArray.match_object",
    "جينسون_ستشيما_ستراتيجيس_اري_صف": "genson.schema.strategies.array.Tuple",
    "جينسون_ستشيما_ستراتيجيس_اري_صف_أضف_ستشيما": "genson.schema.strategies.array.Tuple.add_schema",
    "جينسون_ستشيما_ستراتيجيس_اري_صف_أضف_وبجيكت": "genson.schema.strategies.array.Tuple.add_object",
    "جينسون_ستشيما_ستراتيجيس_اري_صف_طابق_ستشيما": "genson.schema.strategies.array.Tuple.match_schema",
    "جينسون_ستشيما_ستراتيجيس_اري_صف_عناصر_إلى_ستشيما": "genson.schema.strategies.array.Tuple.items_to_schema",
    "جينسون_ستشيما_ستراتيجيس_اري_قائمة": "genson.schema.strategies.array.List",
    "جينسون_ستشيما_ستراتيجيس_اري_قائمة_أضف_ستشيما": "genson.schema.strategies.array.List.add_schema",
    "جينسون_ستشيما_ستراتيجيس_اري_قائمة_أضف_وبجيكت": "genson.schema.strategies.array.List.add_object",
    "جينسون_ستشيما_ستراتيجيس_اري_قائمة_طابق_ستشيما": "genson.schema.strategies.array.List.match_schema",
    "جينسون_ستشيما_ستراتيجيس_اري_قائمة_عناصر_إلى_ستشيما": "genson.schema.strategies.array.List.items_to_schema",
    "جينسون_ستشيما_ستراتيجيس_سكالار_بولين": "genson.schema.strategies.scalar.Boolean",
    "جينسون_ستشيما_ستراتيجيس_سكالار_تيبيليس": "genson.schema.strategies.scalar.Typeless",
    "جينسون_ستشيما_ستراتيجيس_سكالار_تيبيليس_طابق_ستشيما": "genson.schema.strategies.scalar.Typeless.match_schema",
    "جينسون_ستشيما_ستراتيجيس_سكالار_تيبيليس_طابق_وبجيكت": "genson.schema.strategies.scalar.Typeless.match_object",
    "جينسون_ستشيما_ستراتيجيس_سكالار_رقم": "genson.schema.strategies.scalar.Number",
    "جينسون_ستشيما_ستراتيجيس_سكالار_رقم_أضف_ستشيما": "genson.schema.strategies.scalar.Number.add_schema",
    "جينسون_ستشيما_ستراتيجيس_سكالار_رقم_أضف_وبجيكت": "genson.schema.strategies.scalar.Number.add_object",
    "جينسون_ستشيما_ستراتيجيس_سكالار_رقم_إلى_ستشيما": "genson.schema.strategies.scalar.Number.to_schema",
    "جينسون_ستشيما_ستراتيجيس_سكالار_رقم_طابق_ستشيما": "genson.schema.strategies.scalar.Number.match_schema",
    "جينسون_ستشيما_ستراتيجيس_سكالار_رقم_طابق_وبجيكت": "genson.schema.strategies.scalar.Number.match_object",
    "جينسون_ستشيما_ستراتيجيس_سكالار_نص": "genson.schema.strategies.scalar.String",
    "جينسون_ستشيما_ستراتيجيس_سكالار_نول": "genson.schema.strategies.scalar.Null",
    "جينسون_ستشيما_ستراتيجيس_وبجيكت_وبجيكت": "genson.schema.strategies.object.Object",
    "جينسون_ستشيما_ستراتيجيس_وبجيكت_وبجيكت_أضف_ستشيما": "genson.schema.strategies.object.Object.add_schema",
    "جينسون_ستشيما_ستراتيجيس_وبجيكت_وبجيكت_أضف_وبجيكت": "genson.schema.strategies.object.Object.add_object",
    "جينسون_ستشيما_ستراتيجيس_وبجيكت_وبجيكت_إلى_ستشيما": "genson.schema.strategies.object.Object.to_schema",
    "جينسون_ستشيما_ستراتيجيس_وبجيكت_وبجيكت_طابق_ستشيما": "genson.schema.strategies.object.Object.match_schema",
    "جينسون_ستشيما_ستراتيجيس_وبجيكت_وبجيكت_طابق_وبجيكت": "genson.schema.strategies.object.Object.match_object",
    "جينسون_ستشيما_ستراتيجيس_ينوم_ينوم": "genson.schema.strategies.enum.Enum",
    "جينسون_ستشيما_ستراتيجيس_ينوم_ينوم_أضف_ستشيما": "genson.schema.strategies.enum.Enum.add_schema",
    "جينسون_ستشيما_ستراتيجيس_ينوم_ينوم_أضف_وبجيكت": "genson.schema.strategies.enum.Enum.add_object",
    "جينسون_ستشيما_ستراتيجيس_ينوم_ينوم_إلى_ستشيما": "genson.schema.strategies.enum.Enum.to_schema",
    "جينسون_ستشيما_ستراتيجيس_ينوم_ينوم_طابق_ستشيما": "genson.schema.strategies.enum.Enum.match_schema",
    "جينسون_ستشيما_ستراتيجيس_ينوم_ينوم_طابق_وبجيكت": "genson.schema.strategies.enum.Enum.match_object",
    "جينسون_ستشيما_نود_ستشيما_جينيراتيون_خطأ": "genson.schema.node.SchemaGenerationError",
    "جينسون_ستشيما_نود_ستشيما_نود": "genson.schema.node.SchemaNode",
    "جينسون_ستشيما_نود_ستشيما_نود_أضف_ستشيما": "genson.schema.node.SchemaNode.add_schema",
    "جينسون_ستشيما_نود_ستشيما_نود_أضف_وبجيكت": "genson.schema.node.SchemaNode.add_object",
    "جينسون_ستشيما_نود_ستشيما_نود_إلى_ستشيما": "genson.schema.node.SchemaNode.to_schema",
}

GENSON_CONSTS = {
    "جينسون_ستشيما_بويلدير_ستشيما_بويلدير_NULL_URI": "genson.schema.builder.SchemaBuilder.NULL_URI",
    "جينسون_ستشيما_بويلدير_ستشيما_بويلدير_افتراضي_URI": "genson.schema.builder.SchemaBuilder.DEFAULT_URI",
    "جينسون_ستشيما_ستراتيجيس_سكالار_بولين_JS_TYPE": "genson.schema.strategies.scalar.Boolean.JS_TYPE",
    "جينسون_ستشيما_ستراتيجيس_سكالار_نص_JS_TYPE": "genson.schema.strategies.scalar.String.JS_TYPE",
    "جينسون_ستشيما_ستراتيجيس_سكالار_نول_JS_TYPE": "genson.schema.strategies.scalar.Null.JS_TYPE",
}

IMPORT_MODULES = ['genson', 'genson.schema.builder', 'genson.schema.node', 'genson.schema.strategies.array', 'genson.schema.strategies.base', 'genson.schema.strategies.enum', 'genson.schema.strategies.object', 'genson.schema.strategies.scalar']
IMPORT_CHECK = r"(?<![\w.])(?:genson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GENSON_HELP = [
    "# genson - مكتبة genson للغة APL",
]

_GENSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _genson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GENSON_CONSTS:
        return GENSON_CONSTS[word]
    if word in GENSON_FUNCS:
        return GENSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GENSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GENSON_TOKEN.sub(_genson_replace, text)
