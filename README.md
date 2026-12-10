# مكتبة genson للغة APL

مكتبة genson للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `genson`.

## التثبيت

```
عمار مكتبة تحميل genson
```

أو من داخل مشروعك:

```apl
استورد genson
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `genson`، فلازم تكون متسطبة:

```
pip install genson
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 59، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جينسون_ستشيما_بويلدير_ستشيما` | `genson.schema.builder.Schema` | دالة |
| `جينسون_ستشيما_بويلدير_ستشيما_إلى_قاموس` | `genson.schema.builder.Schema.to_dict` | دالة |
| `جينسون_ستشيما_بويلدير_ستشيما_بويلدير` | `genson.schema.builder.SchemaBuilder` | دالة |
| `جينسون_ستشيما_بويلدير_ستشيما_بويلدير_أضف_ستشيما` | `genson.schema.builder.SchemaBuilder.add_schema` | دالة |
| `جينسون_ستشيما_بويلدير_ستشيما_بويلدير_أضف_وبجيكت` | `genson.schema.builder.SchemaBuilder.add_object` | دالة |
| `جينسون_ستشيما_بويلدير_ستشيما_بويلدير_إلى_جسون` | `genson.schema.builder.SchemaBuilder.to_json` | دالة |
| `جينسون_ستشيما_بويلدير_ستشيما_بويلدير_إلى_ستشيما` | `genson.schema.builder.SchemaBuilder.to_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_أساس_تيبيد_ستشيما_ستراتيجي` | `genson.schema.strategies.base.TypedSchemaStrategy` | دالة |
| `جينسون_ستشيما_ستراتيجيس_أساس_تيبيد_ستشيما_ستراتيجي_إلى_ستشيما` | `genson.schema.strategies.base.TypedSchemaStrategy.to_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_أساس_تيبيد_ستشيما_ستراتيجي_طابق_ستشيما` | `genson.schema.strategies.base.TypedSchemaStrategy.match_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_أساس_تيبيد_ستشيما_ستراتيجي_طابق_وبجيكت` | `genson.schema.strategies.base.TypedSchemaStrategy.match_object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_أساس_ستشيما_ستراتيجي` | `genson.schema.strategies.base.SchemaStrategy` | دالة |
| `جينسون_ستشيما_ستراتيجيس_أساس_ستشيما_ستراتيجي_أضف_ستشيما` | `genson.schema.strategies.base.SchemaStrategy.add_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_أساس_ستشيما_ستراتيجي_أضف_وبجيكت` | `genson.schema.strategies.base.SchemaStrategy.add_object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_أساس_ستشيما_ستراتيجي_إلى_ستشيما` | `genson.schema.strategies.base.SchemaStrategy.to_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_أساس_ستشيما_ستراتيجي_طابق_ستشيما` | `genson.schema.strategies.base.SchemaStrategy.match_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_أساس_ستشيما_ستراتيجي_طابق_وبجيكت` | `genson.schema.strategies.base.SchemaStrategy.match_object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_أساس_اري` | `genson.schema.strategies.array.BaseArray` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_أساس_اري_إلى_ستشيما` | `genson.schema.strategies.array.BaseArray.to_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_أساس_اري_طابق_وبجيكت` | `genson.schema.strategies.array.BaseArray.match_object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_صف` | `genson.schema.strategies.array.Tuple` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_صف_أضف_ستشيما` | `genson.schema.strategies.array.Tuple.add_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_صف_أضف_وبجيكت` | `genson.schema.strategies.array.Tuple.add_object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_صف_طابق_ستشيما` | `genson.schema.strategies.array.Tuple.match_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_صف_عناصر_إلى_ستشيما` | `genson.schema.strategies.array.Tuple.items_to_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_قائمة` | `genson.schema.strategies.array.List` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_قائمة_أضف_ستشيما` | `genson.schema.strategies.array.List.add_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_قائمة_أضف_وبجيكت` | `genson.schema.strategies.array.List.add_object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_قائمة_طابق_ستشيما` | `genson.schema.strategies.array.List.match_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_اري_قائمة_عناصر_إلى_ستشيما` | `genson.schema.strategies.array.List.items_to_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_سكالار_بولين` | `genson.schema.strategies.scalar.Boolean` | دالة |
| `جينسون_ستشيما_ستراتيجيس_سكالار_تيبيليس` | `genson.schema.strategies.scalar.Typeless` | دالة |
| `جينسون_ستشيما_ستراتيجيس_سكالار_تيبيليس_طابق_ستشيما` | `genson.schema.strategies.scalar.Typeless.match_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_سكالار_تيبيليس_طابق_وبجيكت` | `genson.schema.strategies.scalar.Typeless.match_object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_سكالار_رقم` | `genson.schema.strategies.scalar.Number` | دالة |
| `جينسون_ستشيما_ستراتيجيس_سكالار_رقم_أضف_ستشيما` | `genson.schema.strategies.scalar.Number.add_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_سكالار_رقم_أضف_وبجيكت` | `genson.schema.strategies.scalar.Number.add_object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_سكالار_رقم_إلى_ستشيما` | `genson.schema.strategies.scalar.Number.to_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_سكالار_رقم_طابق_ستشيما` | `genson.schema.strategies.scalar.Number.match_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_سكالار_رقم_طابق_وبجيكت` | `genson.schema.strategies.scalar.Number.match_object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_سكالار_نص` | `genson.schema.strategies.scalar.String` | دالة |
| `جينسون_ستشيما_ستراتيجيس_سكالار_نول` | `genson.schema.strategies.scalar.Null` | دالة |
| `جينسون_ستشيما_ستراتيجيس_وبجيكت_وبجيكت` | `genson.schema.strategies.object.Object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_وبجيكت_وبجيكت_أضف_ستشيما` | `genson.schema.strategies.object.Object.add_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_وبجيكت_وبجيكت_أضف_وبجيكت` | `genson.schema.strategies.object.Object.add_object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_وبجيكت_وبجيكت_إلى_ستشيما` | `genson.schema.strategies.object.Object.to_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_وبجيكت_وبجيكت_طابق_ستشيما` | `genson.schema.strategies.object.Object.match_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_وبجيكت_وبجيكت_طابق_وبجيكت` | `genson.schema.strategies.object.Object.match_object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_ينوم_ينوم` | `genson.schema.strategies.enum.Enum` | دالة |
| `جينسون_ستشيما_ستراتيجيس_ينوم_ينوم_أضف_ستشيما` | `genson.schema.strategies.enum.Enum.add_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_ينوم_ينوم_أضف_وبجيكت` | `genson.schema.strategies.enum.Enum.add_object` | دالة |
| `جينسون_ستشيما_ستراتيجيس_ينوم_ينوم_إلى_ستشيما` | `genson.schema.strategies.enum.Enum.to_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_ينوم_ينوم_طابق_ستشيما` | `genson.schema.strategies.enum.Enum.match_schema` | دالة |
| `جينسون_ستشيما_ستراتيجيس_ينوم_ينوم_طابق_وبجيكت` | `genson.schema.strategies.enum.Enum.match_object` | دالة |
| `جينسون_ستشيما_نود_ستشيما_جينيراتيون_خطأ` | `genson.schema.node.SchemaGenerationError` | دالة |
| `جينسون_ستشيما_نود_ستشيما_نود` | `genson.schema.node.SchemaNode` | دالة |
| `جينسون_ستشيما_نود_ستشيما_نود_أضف_ستشيما` | `genson.schema.node.SchemaNode.add_schema` | دالة |
| `جينسون_ستشيما_نود_ستشيما_نود_أضف_وبجيكت` | `genson.schema.node.SchemaNode.add_object` | دالة |
| `جينسون_ستشيما_نود_ستشيما_نود_إلى_ستشيما` | `genson.schema.node.SchemaNode.to_schema` | دالة |
| `جينسون_ستشيما_بويلدير_ستشيما_بويلدير_NULL_URI` | `genson.schema.builder.SchemaBuilder.NULL_URI` | ثابت |
| `جينسون_ستشيما_بويلدير_ستشيما_بويلدير_افتراضي_URI` | `genson.schema.builder.SchemaBuilder.DEFAULT_URI` | ثابت |
| `جينسون_ستشيما_ستراتيجيس_سكالار_بولين_JS_TYPE` | `genson.schema.strategies.scalar.Boolean.JS_TYPE` | ثابت |
| `جينسون_ستشيما_ستراتيجيس_سكالار_نص_JS_TYPE` | `genson.schema.strategies.scalar.String.JS_TYPE` | ثابت |
| `جينسون_ستشيما_ستراتيجيس_سكالار_نول_JS_TYPE` | `genson.schema.strategies.scalar.Null.JS_TYPE` | ثابت |
