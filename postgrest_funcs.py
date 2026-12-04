"""مولّد تلقائياً — مكتبة postgrest لـ APL.

مكتبة postgrest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية postgrest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POSTGREST_FUNCS = {
    "بوستجريست_أساس_ريكويست_بويلدير_API_ريسبونس": "postgrest.base_request_builder.APIResponse",
    "بوستجريست_أساس_ريكويست_بويلدير_API_ريسبونس_فروم_هتب_ريكويست_ريسبونس": "postgrest.base_request_builder.APIResponse.from_http_request_response",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_RPC_ريكويست_بويلدير": "postgrest.base_request_builder.BaseRPCRequestBuilder",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_RPC_ريكويست_بويلدير_سيليكت": "postgrest.base_request_builder.BaseRPCRequestBuilder.select",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_RPC_ريكويست_بويلدير_سينجل": "postgrest.base_request_builder.BaseRPCRequestBuilder.single",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_RPC_ريكويست_بويلدير_كسف": "postgrest.base_request_builder.BaseRPCRequestBuilder.csv",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_سيليكت_ريكويست_بويلدير": "postgrest.base_request_builder.BaseSelectRequestBuilder",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_سيليكت_ريكويست_بويلدير_حد": "postgrest.base_request_builder.BaseSelectRequestBuilder.limit",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_سيليكت_ريكويست_بويلدير_ستريب_نولس": "postgrest.base_request_builder.BaseSelectRequestBuilder.strip_nulls",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_سيليكت_ريكويست_بويلدير_مدى": "postgrest.base_request_builder.BaseSelectRequestBuilder.range",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_سيليكت_ريكويست_بويلدير_وردير": "postgrest.base_request_builder.BaseSelectRequestBuilder.order",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_سيليكت_ريكويست_بويلدير_وفسيت": "postgrest.base_request_builder.BaseSelectRequestBuilder.offset",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير": "postgrest.base_request_builder.BaseFilterRequestBuilder",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_أقصى_افيكتيد": "postgrest.base_request_builder.BaseFilterRequestBuilder.max_affected",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_ادج": "postgrest.base_request_builder.BaseFilterRequestBuilder.adj",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_بلفتس": "postgrest.base_request_builder.BaseFilterRequestBuilder.plfts",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_جت": "postgrest.base_request_builder.BaseFilterRequestBuilder.gt",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_جت_2": "postgrest.base_request_builder.BaseFilterRequestBuilder.gte",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_سر": "postgrest.base_request_builder.BaseFilterRequestBuilder.sr",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_سل": "postgrest.base_request_builder.BaseFilterRequestBuilder.sl",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_صفّي": "postgrest.base_request_builder.BaseFilterRequestBuilder.filter",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_طابق": "postgrest.base_request_builder.BaseFilterRequestBuilder.match",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_فتس": "postgrest.base_request_builder.BaseFilterRequestBuilder.fts",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_فتس_2": "postgrest.base_request_builder.BaseFilterRequestBuilder.phfts",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_كد": "postgrest.base_request_builder.BaseFilterRequestBuilder.cd",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_كس": "postgrest.base_request_builder.BaseFilterRequestBuilder.cs",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_كونتينيد_حسب": "postgrest.base_request_builder.BaseFilterRequestBuilder.contained_by",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_لت": "postgrest.base_request_builder.BaseFilterRequestBuilder.lt",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_لت_2": "postgrest.base_request_builder.BaseFilterRequestBuilder.lte",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_ليك": "postgrest.base_request_builder.BaseFilterRequestBuilder.like",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_ليك_أي_من": "postgrest.base_request_builder.BaseFilterRequestBuilder.like_any_of",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_ليك_كل_من": "postgrest.base_request_builder.BaseFilterRequestBuilder.like_all_of",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_مدى_ادجاسينت": "postgrest.base_request_builder.BaseFilterRequestBuilder.range_adjacent",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_مدى_جت": "postgrest.base_request_builder.BaseFilterRequestBuilder.range_gt",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_مدى_جت_2": "postgrest.base_request_builder.BaseFilterRequestBuilder.range_gte",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_مدى_لت": "postgrest.base_request_builder.BaseFilterRequestBuilder.range_lt",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_مدى_لت_2": "postgrest.base_request_builder.BaseFilterRequestBuilder.range_lte",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_نكسر": "postgrest.base_request_builder.BaseFilterRequestBuilder.nxr",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_نكسل": "postgrest.base_request_builder.BaseFilterRequestBuilder.nxl",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_نيق": "postgrest.base_request_builder.BaseFilterRequestBuilder.neq",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_هل": "postgrest.base_request_builder.BaseFilterRequestBuilder.is_",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_ور": "postgrest.base_request_builder.BaseFilterRequestBuilder.or_",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_وف": "postgrest.base_request_builder.BaseFilterRequestBuilder.ov",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_وفتس": "postgrest.base_request_builder.BaseFilterRequestBuilder.wfts",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_وفيرلابس": "postgrest.base_request_builder.BaseFilterRequestBuilder.overlaps",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_يحتوي": "postgrest.base_request_builder.BaseFilterRequestBuilder.contains",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_يق": "postgrest.base_request_builder.BaseFilterRequestBuilder.eq",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_يليك": "postgrest.base_request_builder.BaseFilterRequestBuilder.ilike",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_يليك_أي_من": "postgrest.base_request_builder.BaseFilterRequestBuilder.ilike_any_of",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_يليك_كل_من": "postgrest.base_request_builder.BaseFilterRequestBuilder.ilike_all_of",
    "بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_ين": "postgrest.base_request_builder.BaseFilterRequestBuilder.in_",
    "بوستجريست_أساس_ريكويست_بويلدير_بر_أدرج": "postgrest.base_request_builder.pre_insert",
    "بوستجريست_أساس_ريكويست_بويلدير_بر_احذف": "postgrest.base_request_builder.pre_delete",
    "بوستجريست_أساس_ريكويست_بويلدير_بر_حدّث": "postgrest.base_request_builder.pre_update",
    "بوستجريست_أساس_ريكويست_بويلدير_بر_سيليكت": "postgrest.base_request_builder.pre_select",
    "بوستجريست_أساس_ريكويست_بويلدير_بر_وبسيرت": "postgrest.base_request_builder.pre_upsert",
    "بوستجريست_أساس_ريكويست_بويلدير_ريكويست_إعداد": "postgrest.base_request_builder.RequestConfig",
    "بوستجريست_أساس_ريكويست_بويلدير_ريكويست_إعداد_سيند": "postgrest.base_request_builder.RequestConfig.send",
    "بوستجريست_أساس_ريكويست_بويلدير_ريكويست_إعداد_شاولد_إعادة_محاولة": "postgrest.base_request_builder.RequestConfig.should_retry",
    "بوستجريست_أساس_ريكويست_بويلدير_سينجل_API_ريسبونس": "postgrest.base_request_builder.SingleAPIResponse",
    "بوستجريست_أساس_ريكويست_بويلدير_سينجل_API_ريسبونس_فروم_هتب_ريكويست_ريسبونس": "postgrest.base_request_builder.SingleAPIResponse.from_http_request_response",
    "بوستجريست_أساس_ريكويست_بويلدير_كويري_ارجس": "postgrest.base_request_builder.QueryArgs",
    "بوستجريست_أساس_كلينت_أساس_بوستجريست_كلينت": "postgrest.base_client.BasePostgrestClient",
    "بوستجريست_أساس_كلينت_أساس_بوستجريست_كلينت_اوث": "postgrest.base_client.BasePostgrestClient.auth",
    "بوستجريست_أنواع_ريتورن_ميثود": "postgrest.types.ReturnMethod",
    "بوستجريست_أنواع_ريكويست_ميثود": "postgrest.types.RequestMethod",
    "بوستجريست_أنواع_عدد_ميثود": "postgrest.types.CountMethod",
    "بوستجريست_أنواع_فيلتيرس": "postgrest.types.Filters",
    "بوستجريست_وتيلس_تزامن_كلينت": "postgrest.utils.SyncClient",
    "بوستجريست_وتيلس_تزامن_كلينت_اكلوس": "postgrest.utils.SyncClient.aclose",
    "بوستجريست_وتيلس_ربك_كويري_بارام": "postgrest.utils.rpc_query_param",
    "بوستجريست_وتيلس_سانيتيز_اري_بارام": "postgrest.utils.sanitize_array_param",
    "بوستجريست_وتيلس_سانيتيز_اري_يليمينت": "postgrest.utils.sanitize_array_element",
    "بوستجريست_وتيلس_سانيتيز_بارام": "postgrest.utils.sanitize_param",
    "بوستجريست_وتيلس_هل_هتب_ورل": "postgrest.utils.is_http_url",
    "بوستجريست_يكسيبتيونس_API_خطأ": "postgrest.exceptions.APIError",
    "بوستجريست_يكسيبتيونس_API_خطأ_جسون": "postgrest.exceptions.APIError.json",
    "بوستجريست_يكسيبتيونس_API_خطأ_فروم_JSON": "postgrest.exceptions.APIErrorFromJSON",
    "بوستجريست_يكسيبتيونس_جينيرات_افتراضي_خطأ_ميساج": "postgrest.exceptions.generate_default_error_message",
}

POSTGREST_CONSTS = {
    "بوستجريست_أساس_ريكويست_بويلدير_MAX_ريتريس": "postgrest.base_request_builder.MAX_RETRIES",
    "بوستجريست_أنواع_ريكويست_ميثود_GET": "postgrest.types.RequestMethod.GET",
    "بوستجريست_أنواع_ريكويست_ميثود_HEAD": "postgrest.types.RequestMethod.HEAD",
    "بوستجريست_أنواع_ريكويست_ميثود_PATCH": "postgrest.types.RequestMethod.PATCH",
    "بوستجريست_أنواع_ريكويست_ميثود_POST": "postgrest.types.RequestMethod.POST",
    "بوستجريست_أنواع_ريكويست_ميثود_PUT": "postgrest.types.RequestMethod.PUT",
    "بوستجريست_أنواع_ريكويست_ميثود_احذف": "postgrest.types.RequestMethod.DELETE",
    "بوستجريست_أنواع_فيلتيرس_ADJ": "postgrest.types.Filters.ADJ",
    "بوستجريست_أنواع_فيلتيرس_CD": "postgrest.types.Filters.CD",
    "بوستجريست_أنواع_فيلتيرس_CS": "postgrest.types.Filters.CS",
    "بوستجريست_أنواع_فيلتيرس_EQ": "postgrest.types.Filters.EQ",
    "بوستجريست_أنواع_فيلتيرس_FTS": "postgrest.types.Filters.FTS",
    "بوستجريست_أنواع_فيلتيرس_GT": "postgrest.types.Filters.GT",
    "بوستجريست_أنواع_فيلتيرس_GTE": "postgrest.types.Filters.GTE",
    "بوستجريست_أنواع_فيلتيرس_ILIKE": "postgrest.types.Filters.ILIKE",
    "بوستجريست_أنواع_فيلتيرس_ILIKE_ALL": "postgrest.types.Filters.ILIKE_ALL",
    "بوستجريست_أنواع_فيلتيرس_ILIKE_ANY": "postgrest.types.Filters.ILIKE_ANY",
    "بوستجريست_أنواع_فيلتيرس_IN": "postgrest.types.Filters.IN",
    "بوستجريست_أنواع_فيلتيرس_IS": "postgrest.types.Filters.IS",
    "بوستجريست_أنواع_فيلتيرس_LIKE": "postgrest.types.Filters.LIKE",
    "بوستجريست_أنواع_فيلتيرس_LIKE_ALL": "postgrest.types.Filters.LIKE_ALL",
    "بوستجريست_أنواع_فيلتيرس_LIKE_ANY": "postgrest.types.Filters.LIKE_ANY",
    "بوستجريست_أنواع_فيلتيرس_LT": "postgrest.types.Filters.LT",
    "بوستجريست_أنواع_فيلتيرس_LTE": "postgrest.types.Filters.LTE",
    "بوستجريست_أنواع_فيلتيرس_NEQ": "postgrest.types.Filters.NEQ",
    "بوستجريست_أنواع_فيلتيرس_NOT": "postgrest.types.Filters.NOT",
    "بوستجريست_أنواع_فيلتيرس_NXL": "postgrest.types.Filters.NXL",
    "بوستجريست_أنواع_فيلتيرس_NXR": "postgrest.types.Filters.NXR",
    "بوستجريست_أنواع_فيلتيرس_OV": "postgrest.types.Filters.OV",
    "بوستجريست_أنواع_فيلتيرس_PHFTS": "postgrest.types.Filters.PHFTS",
    "بوستجريست_أنواع_فيلتيرس_PLFTS": "postgrest.types.Filters.PLFTS",
    "بوستجريست_أنواع_فيلتيرس_SL": "postgrest.types.Filters.SL",
    "بوستجريست_أنواع_فيلتيرس_SR": "postgrest.types.Filters.SR",
    "بوستجريست_أنواع_فيلتيرس_WFTS": "postgrest.types.Filters.WFTS",
    "بوستجريست_كونستانتس_افتراضي_بوستجريست_كلينت_مهلة": "postgrest.constants.DEFAULT_POSTGREST_CLIENT_TIMEOUT",
}

IMPORT_MODULES = ['postgrest', 'postgrest.base_client', 'postgrest.base_request_builder', 'postgrest.constants', 'postgrest.exceptions', 'postgrest.types', 'postgrest.utils']
IMPORT_CHECK = r"(?<![\w.])(?:postgrest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POSTGREST_HELP = [
    "# postgrest - مكتبة postgrest للغة APL",
]

_POSTGREST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _postgrest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POSTGREST_CONSTS:
        return POSTGREST_CONSTS[word]
    if word in POSTGREST_FUNCS:
        return POSTGREST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POSTGREST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POSTGREST_TOKEN.sub(_postgrest_replace, text)
