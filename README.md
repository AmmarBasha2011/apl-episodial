Last updated: 2026-12-08

# مكتبة episodial للغة APL

مكتبة episodial للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `episodial`.

## التثبيت

```
عمار مكتبة تحميل episodial
```

أو من داخل مشروعك:

```apl
استورد episodial
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `episodial`، فلازم تكون متسطبة:

```
pip install episodial
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 66، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يبيسوديال_أنواع_بالانك_ريسبونس` | `episodial.types.BalanceResponse` | دالة |
| `يبيسوديال_أنواع_بروسيدور` | `episodial.types.Procedure` | دالة |
| `يبيسوديال_أنواع_بروسيدور_طابق_ريسبونس` | `episodial.types.ProcedureMatchResponse` | دالة |
| `يبيسوديال_أنواع_بريسينج_ريسبونس` | `episodial.types.PricingResponse` | دالة |
| `يبيسوديال_أنواع_توبوب_باك` | `episodial.types.TopupPack` | دالة |
| `يبيسوديال_أنواع_توبوب_ريسبونس` | `episodial.types.TopupResponse` | دالة |
| `يبيسوديال_أنواع_ديبيندينسي_ستاتوس` | `episodial.types.DependencyStatus` | دالة |
| `يبيسوديال_أنواع_ريتريفال_ريسبونس` | `episodial.types.RetrievalResponse` | دالة |
| `يبيسوديال_أنواع_فورجيت_ريسبونس` | `episodial.types.ForgetResponse` | دالة |
| `يبيسوديال_أنواع_فيدباك_ريسبونس` | `episodial.types.FeedbackResponse` | دالة |
| `يبيسوديال_أنواع_كونسوليدات_ريسبونس` | `episodial.types.ConsolidateResponse` | دالة |
| `يبيسوديال_أنواع_ميموري_بلوك` | `episodial.types.MemoryBlock` | دالة |
| `يبيسوديال_أنواع_هيلث_ريسبونس` | `episodial.types.HealthResponse` | دالة |
| `يبيسوديال_أنواع_وبيراتيون_بريسينج` | `episodial.types.OperationPricing` | دالة |
| `يبيسوديال_أنواع_يبيسوديك_يفينت` | `episodial.types.EpisodicEvent` | دالة |
| `يبيسوديال_أنواع_يكسبورت_ريسبونس` | `episodial.types.ExportResponse` | دالة |
| `يبيسوديال_أنواع_يمبورت_نتيجة` | `episodial.types.ImportResult` | دالة |
| `يبيسوديال_أنواع_ينجيست_ريسبونس` | `episodial.types.IngestResponse` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال` | `episodial.client.AsyncEpisodial` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_أغلق` | `episodial.client.AsyncEpisodial.close` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_توبوب` | `episodial.client.AsyncEpisodial.topup` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_جلب_بالانك` | `episodial.client.AsyncEpisodial.get_balance` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_جلب_بريسينج` | `episodial.client.AsyncEpisodial.get_pricing` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_ريتريف` | `episodial.client.AsyncEpisodial.retrieve` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_ريكال` | `episodial.client.AsyncEpisodial.recall` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_ريميمبير` | `episodial.client.AsyncEpisodial.remember` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_طابق_بروسيدوريس` | `episodial.client.AsyncEpisodial.match_procedures` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_فورجيت` | `episodial.client.AsyncEpisodial.forget` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_فيدباك` | `episodial.client.AsyncEpisodial.feedback` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_كونسوليدات` | `episodial.client.AsyncEpisodial.consolidate` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_ميجرات_فورماتس` | `episodial.client.AsyncEpisodial.migrate_formats` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_ميجرات_يكسبورت` | `episodial.client.AsyncEpisodial.migrate_export` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_ميجرات_يمبورت` | `episodial.client.AsyncEpisodial.migrate_import` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_ميجرات_يمبورت_زيب` | `episodial.client.AsyncEpisodial.migrate_import_zep` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_ميجرات_يمبورت_كونفيرساتيونس` | `episodial.client.AsyncEpisodial.migrate_import_conversations` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_ميجرات_يمبورت_ميم_0` | `episodial.client.AsyncEpisodial.migrate_import_mem0` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_مين_بروسيدوريس` | `episodial.client.AsyncEpisodial.mine_procedures` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_هيلبفول` | `episodial.client.AsyncEpisodial.helpful` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_هيلث` | `episodial.client.AsyncEpisodial.health` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_ونهيلبفول` | `episodial.client.AsyncEpisodial.unhelpful` | دالة |
| `يبيسوديال_كلينت_اسينك_يبيسوديال_ينجيست` | `episodial.client.AsyncEpisodial.ingest` | دالة |
| `يبيسوديال_كلينت_يبيسوديال` | `episodial.client.Episodial` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_أغلق` | `episodial.client.Episodial.close` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_توبوب` | `episodial.client.Episodial.topup` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_جلب_بالانك` | `episodial.client.Episodial.get_balance` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_جلب_بريسينج` | `episodial.client.Episodial.get_pricing` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_ريتريف` | `episodial.client.Episodial.retrieve` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_ريكال` | `episodial.client.Episodial.recall` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_ريميمبير` | `episodial.client.Episodial.remember` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_طابق_بروسيدوريس` | `episodial.client.Episodial.match_procedures` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_فورجيت` | `episodial.client.Episodial.forget` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_فيدباك` | `episodial.client.Episodial.feedback` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_كونسوليدات` | `episodial.client.Episodial.consolidate` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_ميجرات_فورماتس` | `episodial.client.Episodial.migrate_formats` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_ميجرات_يكسبورت` | `episodial.client.Episodial.migrate_export` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_ميجرات_يمبورت` | `episodial.client.Episodial.migrate_import` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_ميجرات_يمبورت_زيب` | `episodial.client.Episodial.migrate_import_zep` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_ميجرات_يمبورت_كونفيرساتيونس` | `episodial.client.Episodial.migrate_import_conversations` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_ميجرات_يمبورت_ميم_0` | `episodial.client.Episodial.migrate_import_mem0` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_مين_بروسيدوريس` | `episodial.client.Episodial.mine_procedures` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_هيلبفول` | `episodial.client.Episodial.helpful` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_هيلث` | `episodial.client.Episodial.health` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_ونهيلبفول` | `episodial.client.Episodial.unhelpful` | دالة |
| `يبيسوديال_كلينت_يبيسوديال_ينجيست` | `episodial.client.Episodial.ingest` | دالة |
| `يبيسوديال_يكسيبتيونس_يبيسوديال_خطأ` | `episodial.exceptions.EpisodialError` | دالة |
| `يبيسوديال_يكسيبتيونس_ينسوفيسينت_بالانك_خطأ` | `episodial.exceptions.InsufficientBalanceError` | دالة |
