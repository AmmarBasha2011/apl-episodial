"""مولّد تلقائياً — مكتبة episodial لـ APL.

مكتبة episodial للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية episodial، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EPISODIAL_FUNCS = {
    "يبيسوديال_أنواع_بالانك_ريسبونس": "episodial.types.BalanceResponse",
    "يبيسوديال_أنواع_بروسيدور": "episodial.types.Procedure",
    "يبيسوديال_أنواع_بروسيدور_طابق_ريسبونس": "episodial.types.ProcedureMatchResponse",
    "يبيسوديال_أنواع_بريسينج_ريسبونس": "episodial.types.PricingResponse",
    "يبيسوديال_أنواع_توبوب_باك": "episodial.types.TopupPack",
    "يبيسوديال_أنواع_توبوب_ريسبونس": "episodial.types.TopupResponse",
    "يبيسوديال_أنواع_ديبيندينسي_ستاتوس": "episodial.types.DependencyStatus",
    "يبيسوديال_أنواع_ريتريفال_ريسبونس": "episodial.types.RetrievalResponse",
    "يبيسوديال_أنواع_فورجيت_ريسبونس": "episodial.types.ForgetResponse",
    "يبيسوديال_أنواع_فيدباك_ريسبونس": "episodial.types.FeedbackResponse",
    "يبيسوديال_أنواع_كونسوليدات_ريسبونس": "episodial.types.ConsolidateResponse",
    "يبيسوديال_أنواع_ميموري_بلوك": "episodial.types.MemoryBlock",
    "يبيسوديال_أنواع_هيلث_ريسبونس": "episodial.types.HealthResponse",
    "يبيسوديال_أنواع_وبيراتيون_بريسينج": "episodial.types.OperationPricing",
    "يبيسوديال_أنواع_يبيسوديك_يفينت": "episodial.types.EpisodicEvent",
    "يبيسوديال_أنواع_يكسبورت_ريسبونس": "episodial.types.ExportResponse",
    "يبيسوديال_أنواع_يمبورت_نتيجة": "episodial.types.ImportResult",
    "يبيسوديال_أنواع_ينجيست_ريسبونس": "episodial.types.IngestResponse",
    "يبيسوديال_كلينت_اسينك_يبيسوديال": "episodial.client.AsyncEpisodial",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_أغلق": "episodial.client.AsyncEpisodial.close",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_توبوب": "episodial.client.AsyncEpisodial.topup",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_جلب_بالانك": "episodial.client.AsyncEpisodial.get_balance",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_جلب_بريسينج": "episodial.client.AsyncEpisodial.get_pricing",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_ريتريف": "episodial.client.AsyncEpisodial.retrieve",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_ريكال": "episodial.client.AsyncEpisodial.recall",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_ريميمبير": "episodial.client.AsyncEpisodial.remember",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_طابق_بروسيدوريس": "episodial.client.AsyncEpisodial.match_procedures",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_فورجيت": "episodial.client.AsyncEpisodial.forget",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_فيدباك": "episodial.client.AsyncEpisodial.feedback",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_كونسوليدات": "episodial.client.AsyncEpisodial.consolidate",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_ميجرات_فورماتس": "episodial.client.AsyncEpisodial.migrate_formats",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_ميجرات_يكسبورت": "episodial.client.AsyncEpisodial.migrate_export",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_ميجرات_يمبورت": "episodial.client.AsyncEpisodial.migrate_import",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_ميجرات_يمبورت_زيب": "episodial.client.AsyncEpisodial.migrate_import_zep",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_ميجرات_يمبورت_كونفيرساتيونس": "episodial.client.AsyncEpisodial.migrate_import_conversations",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_ميجرات_يمبورت_ميم_0": "episodial.client.AsyncEpisodial.migrate_import_mem0",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_مين_بروسيدوريس": "episodial.client.AsyncEpisodial.mine_procedures",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_هيلبفول": "episodial.client.AsyncEpisodial.helpful",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_هيلث": "episodial.client.AsyncEpisodial.health",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_ونهيلبفول": "episodial.client.AsyncEpisodial.unhelpful",
    "يبيسوديال_كلينت_اسينك_يبيسوديال_ينجيست": "episodial.client.AsyncEpisodial.ingest",
    "يبيسوديال_كلينت_يبيسوديال": "episodial.client.Episodial",
    "يبيسوديال_كلينت_يبيسوديال_أغلق": "episodial.client.Episodial.close",
    "يبيسوديال_كلينت_يبيسوديال_توبوب": "episodial.client.Episodial.topup",
    "يبيسوديال_كلينت_يبيسوديال_جلب_بالانك": "episodial.client.Episodial.get_balance",
    "يبيسوديال_كلينت_يبيسوديال_جلب_بريسينج": "episodial.client.Episodial.get_pricing",
    "يبيسوديال_كلينت_يبيسوديال_ريتريف": "episodial.client.Episodial.retrieve",
    "يبيسوديال_كلينت_يبيسوديال_ريكال": "episodial.client.Episodial.recall",
    "يبيسوديال_كلينت_يبيسوديال_ريميمبير": "episodial.client.Episodial.remember",
    "يبيسوديال_كلينت_يبيسوديال_طابق_بروسيدوريس": "episodial.client.Episodial.match_procedures",
    "يبيسوديال_كلينت_يبيسوديال_فورجيت": "episodial.client.Episodial.forget",
    "يبيسوديال_كلينت_يبيسوديال_فيدباك": "episodial.client.Episodial.feedback",
    "يبيسوديال_كلينت_يبيسوديال_كونسوليدات": "episodial.client.Episodial.consolidate",
    "يبيسوديال_كلينت_يبيسوديال_ميجرات_فورماتس": "episodial.client.Episodial.migrate_formats",
    "يبيسوديال_كلينت_يبيسوديال_ميجرات_يكسبورت": "episodial.client.Episodial.migrate_export",
    "يبيسوديال_كلينت_يبيسوديال_ميجرات_يمبورت": "episodial.client.Episodial.migrate_import",
    "يبيسوديال_كلينت_يبيسوديال_ميجرات_يمبورت_زيب": "episodial.client.Episodial.migrate_import_zep",
    "يبيسوديال_كلينت_يبيسوديال_ميجرات_يمبورت_كونفيرساتيونس": "episodial.client.Episodial.migrate_import_conversations",
    "يبيسوديال_كلينت_يبيسوديال_ميجرات_يمبورت_ميم_0": "episodial.client.Episodial.migrate_import_mem0",
    "يبيسوديال_كلينت_يبيسوديال_مين_بروسيدوريس": "episodial.client.Episodial.mine_procedures",
    "يبيسوديال_كلينت_يبيسوديال_هيلبفول": "episodial.client.Episodial.helpful",
    "يبيسوديال_كلينت_يبيسوديال_هيلث": "episodial.client.Episodial.health",
    "يبيسوديال_كلينت_يبيسوديال_ونهيلبفول": "episodial.client.Episodial.unhelpful",
    "يبيسوديال_كلينت_يبيسوديال_ينجيست": "episodial.client.Episodial.ingest",
    "يبيسوديال_يكسيبتيونس_يبيسوديال_خطأ": "episodial.exceptions.EpisodialError",
    "يبيسوديال_يكسيبتيونس_ينسوفيسينت_بالانك_خطأ": "episodial.exceptions.InsufficientBalanceError",
}

EPISODIAL_CONSTS = {
}

IMPORT_MODULES = ['episodial', 'episodial.client', 'episodial.exceptions', 'episodial.types']
IMPORT_CHECK = r"(?<![\w.])(?:episodial)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EPISODIAL_HELP = [
    "# episodial - مكتبة episodial للغة APL",
]

_EPISODIAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _episodial_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EPISODIAL_CONSTS:
        return EPISODIAL_CONSTS[word]
    if word in EPISODIAL_FUNCS:
        return EPISODIAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EPISODIAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EPISODIAL_TOKEN.sub(_episodial_replace, text)
