# مكتبة postgrest للغة APL

مكتبة postgrest للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `postgrest`.

## التثبيت

```
عمار مكتبة تحميل postgrest
```

أو من داخل مشروعك:

```apl
استورد postgrest
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `postgrest`، فلازم تكون متسطبة:

```
pip install postgrest
```

## الكلمات اللي بتضيفها

**114 عنصراً عربياً** (الدوال: 79، الثوابت: 35).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوستجريست_أساس_ريكويست_بويلدير_API_ريسبونس` | `postgrest.base_request_builder.APIResponse` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_API_ريسبونس_فروم_هتب_ريكويست_ريسبونس` | `postgrest.base_request_builder.APIResponse.from_http_request_response` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_RPC_ريكويست_بويلدير` | `postgrest.base_request_builder.BaseRPCRequestBuilder` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_RPC_ريكويست_بويلدير_سيليكت` | `postgrest.base_request_builder.BaseRPCRequestBuilder.select` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_RPC_ريكويست_بويلدير_سينجل` | `postgrest.base_request_builder.BaseRPCRequestBuilder.single` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_RPC_ريكويست_بويلدير_كسف` | `postgrest.base_request_builder.BaseRPCRequestBuilder.csv` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_سيليكت_ريكويست_بويلدير` | `postgrest.base_request_builder.BaseSelectRequestBuilder` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_سيليكت_ريكويست_بويلدير_حد` | `postgrest.base_request_builder.BaseSelectRequestBuilder.limit` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_سيليكت_ريكويست_بويلدير_ستريب_نولس` | `postgrest.base_request_builder.BaseSelectRequestBuilder.strip_nulls` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_سيليكت_ريكويست_بويلدير_مدى` | `postgrest.base_request_builder.BaseSelectRequestBuilder.range` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_سيليكت_ريكويست_بويلدير_وردير` | `postgrest.base_request_builder.BaseSelectRequestBuilder.order` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_سيليكت_ريكويست_بويلدير_وفسيت` | `postgrest.base_request_builder.BaseSelectRequestBuilder.offset` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير` | `postgrest.base_request_builder.BaseFilterRequestBuilder` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_أقصى_افيكتيد` | `postgrest.base_request_builder.BaseFilterRequestBuilder.max_affected` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_ادج` | `postgrest.base_request_builder.BaseFilterRequestBuilder.adj` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_بلفتس` | `postgrest.base_request_builder.BaseFilterRequestBuilder.plfts` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_جت` | `postgrest.base_request_builder.BaseFilterRequestBuilder.gt` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_جت_2` | `postgrest.base_request_builder.BaseFilterRequestBuilder.gte` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_سر` | `postgrest.base_request_builder.BaseFilterRequestBuilder.sr` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_سل` | `postgrest.base_request_builder.BaseFilterRequestBuilder.sl` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_صفّي` | `postgrest.base_request_builder.BaseFilterRequestBuilder.filter` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_طابق` | `postgrest.base_request_builder.BaseFilterRequestBuilder.match` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_فتس` | `postgrest.base_request_builder.BaseFilterRequestBuilder.fts` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_فتس_2` | `postgrest.base_request_builder.BaseFilterRequestBuilder.phfts` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_كد` | `postgrest.base_request_builder.BaseFilterRequestBuilder.cd` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_كس` | `postgrest.base_request_builder.BaseFilterRequestBuilder.cs` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_كونتينيد_حسب` | `postgrest.base_request_builder.BaseFilterRequestBuilder.contained_by` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_لت` | `postgrest.base_request_builder.BaseFilterRequestBuilder.lt` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_لت_2` | `postgrest.base_request_builder.BaseFilterRequestBuilder.lte` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_ليك` | `postgrest.base_request_builder.BaseFilterRequestBuilder.like` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_ليك_أي_من` | `postgrest.base_request_builder.BaseFilterRequestBuilder.like_any_of` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_ليك_كل_من` | `postgrest.base_request_builder.BaseFilterRequestBuilder.like_all_of` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_مدى_ادجاسينت` | `postgrest.base_request_builder.BaseFilterRequestBuilder.range_adjacent` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_مدى_جت` | `postgrest.base_request_builder.BaseFilterRequestBuilder.range_gt` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_مدى_جت_2` | `postgrest.base_request_builder.BaseFilterRequestBuilder.range_gte` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_مدى_لت` | `postgrest.base_request_builder.BaseFilterRequestBuilder.range_lt` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_مدى_لت_2` | `postgrest.base_request_builder.BaseFilterRequestBuilder.range_lte` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_نكسر` | `postgrest.base_request_builder.BaseFilterRequestBuilder.nxr` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_نكسل` | `postgrest.base_request_builder.BaseFilterRequestBuilder.nxl` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_نيق` | `postgrest.base_request_builder.BaseFilterRequestBuilder.neq` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_هل` | `postgrest.base_request_builder.BaseFilterRequestBuilder.is_` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_ور` | `postgrest.base_request_builder.BaseFilterRequestBuilder.or_` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_وف` | `postgrest.base_request_builder.BaseFilterRequestBuilder.ov` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_وفتس` | `postgrest.base_request_builder.BaseFilterRequestBuilder.wfts` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_وفيرلابس` | `postgrest.base_request_builder.BaseFilterRequestBuilder.overlaps` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_يحتوي` | `postgrest.base_request_builder.BaseFilterRequestBuilder.contains` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_يق` | `postgrest.base_request_builder.BaseFilterRequestBuilder.eq` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_يليك` | `postgrest.base_request_builder.BaseFilterRequestBuilder.ilike` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_يليك_أي_من` | `postgrest.base_request_builder.BaseFilterRequestBuilder.ilike_any_of` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_يليك_كل_من` | `postgrest.base_request_builder.BaseFilterRequestBuilder.ilike_all_of` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_أساس_صفّي_ريكويست_بويلدير_ين` | `postgrest.base_request_builder.BaseFilterRequestBuilder.in_` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_بر_أدرج` | `postgrest.base_request_builder.pre_insert` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_بر_احذف` | `postgrest.base_request_builder.pre_delete` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_بر_حدّث` | `postgrest.base_request_builder.pre_update` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_بر_سيليكت` | `postgrest.base_request_builder.pre_select` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_بر_وبسيرت` | `postgrest.base_request_builder.pre_upsert` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_ريكويست_إعداد` | `postgrest.base_request_builder.RequestConfig` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_ريكويست_إعداد_سيند` | `postgrest.base_request_builder.RequestConfig.send` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_ريكويست_إعداد_شاولد_إعادة_محاولة` | `postgrest.base_request_builder.RequestConfig.should_retry` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_سينجل_API_ريسبونس` | `postgrest.base_request_builder.SingleAPIResponse` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_سينجل_API_ريسبونس_فروم_هتب_ريكويست_ريسبونس` | `postgrest.base_request_builder.SingleAPIResponse.from_http_request_response` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_كويري_ارجس` | `postgrest.base_request_builder.QueryArgs` | دالة |
| `بوستجريست_أساس_كلينت_أساس_بوستجريست_كلينت` | `postgrest.base_client.BasePostgrestClient` | دالة |
| `بوستجريست_أساس_كلينت_أساس_بوستجريست_كلينت_اوث` | `postgrest.base_client.BasePostgrestClient.auth` | دالة |
| `بوستجريست_أنواع_ريتورن_ميثود` | `postgrest.types.ReturnMethod` | دالة |
| `بوستجريست_أنواع_ريكويست_ميثود` | `postgrest.types.RequestMethod` | دالة |
| `بوستجريست_أنواع_عدد_ميثود` | `postgrest.types.CountMethod` | دالة |
| `بوستجريست_أنواع_فيلتيرس` | `postgrest.types.Filters` | دالة |
| `بوستجريست_وتيلس_تزامن_كلينت` | `postgrest.utils.SyncClient` | دالة |
| `بوستجريست_وتيلس_تزامن_كلينت_اكلوس` | `postgrest.utils.SyncClient.aclose` | دالة |
| `بوستجريست_وتيلس_ربك_كويري_بارام` | `postgrest.utils.rpc_query_param` | دالة |
| `بوستجريست_وتيلس_سانيتيز_اري_بارام` | `postgrest.utils.sanitize_array_param` | دالة |
| `بوستجريست_وتيلس_سانيتيز_اري_يليمينت` | `postgrest.utils.sanitize_array_element` | دالة |
| `بوستجريست_وتيلس_سانيتيز_بارام` | `postgrest.utils.sanitize_param` | دالة |
| `بوستجريست_وتيلس_هل_هتب_ورل` | `postgrest.utils.is_http_url` | دالة |
| `بوستجريست_يكسيبتيونس_API_خطأ` | `postgrest.exceptions.APIError` | دالة |
| `بوستجريست_يكسيبتيونس_API_خطأ_جسون` | `postgrest.exceptions.APIError.json` | دالة |
| `بوستجريست_يكسيبتيونس_API_خطأ_فروم_JSON` | `postgrest.exceptions.APIErrorFromJSON` | دالة |
| `بوستجريست_يكسيبتيونس_جينيرات_افتراضي_خطأ_ميساج` | `postgrest.exceptions.generate_default_error_message` | دالة |
| `بوستجريست_أساس_ريكويست_بويلدير_MAX_ريتريس` | `postgrest.base_request_builder.MAX_RETRIES` | ثابت |
| `بوستجريست_أنواع_ريكويست_ميثود_GET` | `postgrest.types.RequestMethod.GET` | ثابت |
| `بوستجريست_أنواع_ريكويست_ميثود_HEAD` | `postgrest.types.RequestMethod.HEAD` | ثابت |
| `بوستجريست_أنواع_ريكويست_ميثود_PATCH` | `postgrest.types.RequestMethod.PATCH` | ثابت |
| `بوستجريست_أنواع_ريكويست_ميثود_POST` | `postgrest.types.RequestMethod.POST` | ثابت |
| `بوستجريست_أنواع_ريكويست_ميثود_PUT` | `postgrest.types.RequestMethod.PUT` | ثابت |
| `بوستجريست_أنواع_ريكويست_ميثود_احذف` | `postgrest.types.RequestMethod.DELETE` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_ADJ` | `postgrest.types.Filters.ADJ` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_CD` | `postgrest.types.Filters.CD` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_CS` | `postgrest.types.Filters.CS` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_EQ` | `postgrest.types.Filters.EQ` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_FTS` | `postgrest.types.Filters.FTS` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_GT` | `postgrest.types.Filters.GT` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_GTE` | `postgrest.types.Filters.GTE` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_ILIKE` | `postgrest.types.Filters.ILIKE` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_ILIKE_ALL` | `postgrest.types.Filters.ILIKE_ALL` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_ILIKE_ANY` | `postgrest.types.Filters.ILIKE_ANY` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_IN` | `postgrest.types.Filters.IN` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_IS` | `postgrest.types.Filters.IS` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_LIKE` | `postgrest.types.Filters.LIKE` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_LIKE_ALL` | `postgrest.types.Filters.LIKE_ALL` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_LIKE_ANY` | `postgrest.types.Filters.LIKE_ANY` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_LT` | `postgrest.types.Filters.LT` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_LTE` | `postgrest.types.Filters.LTE` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_NEQ` | `postgrest.types.Filters.NEQ` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_NOT` | `postgrest.types.Filters.NOT` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_NXL` | `postgrest.types.Filters.NXL` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_NXR` | `postgrest.types.Filters.NXR` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_OV` | `postgrest.types.Filters.OV` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_PHFTS` | `postgrest.types.Filters.PHFTS` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_PLFTS` | `postgrest.types.Filters.PLFTS` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_SL` | `postgrest.types.Filters.SL` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_SR` | `postgrest.types.Filters.SR` | ثابت |
| `بوستجريست_أنواع_فيلتيرس_WFTS` | `postgrest.types.Filters.WFTS` | ثابت |
| `بوستجريست_كونستانتس_افتراضي_بوستجريست_كلينت_مهلة` | `postgrest.constants.DEFAULT_POSTGREST_CLIENT_TIMEOUT` | ثابت |
