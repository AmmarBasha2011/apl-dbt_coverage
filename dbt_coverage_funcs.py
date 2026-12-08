"""مولّد تلقائياً — مكتبة dbt_coverage لـ APL.

مكتبة dbt_coverage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dbt_coverage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DBT_COVERAGE_FUNCS = {
    "دبت_كوفيراج_اقرأ_كوفيراج_ريبورت": "dbt_coverage.read_coverage_report",
    "دبت_كوفيراج_اكتب_كوفيراج_ريبورت": "dbt_coverage.write_coverage_report",
    "دبت_كوفيراج_اوتبوت_فورمات": "dbt_coverage.OutputFormat",
    "دبت_كوفيراج_تابل": "dbt_coverage.Table",
    "دبت_كوفيراج_تابل_جلب_كولومن": "dbt_coverage.Table.get_column",
    "دبت_كوفيراج_تابل_فروم_نود": "dbt_coverage.Table.from_node",
    "دبت_كوفيراج_تشيك_مانيفيست_فيرسيون": "dbt_coverage.check_manifest_version",
    "دبت_كوفيراج_حمّل_فيليس": "dbt_coverage.load_files",
    "دبت_كوفيراج_حمّل_كاتالوج": "dbt_coverage.load_catalog",
    "دبت_كوفيراج_حمّل_مانيفيست": "dbt_coverage.load_manifest",
    "دبت_كوفيراج_دو_كومبار": "dbt_coverage.do_compare",
    "دبت_كوفيراج_دو_كومبوت": "dbt_coverage.do_compute",
    "دبت_كوفيراج_فيل_كومبار": "dbt_coverage.fail_compare",
    "دبت_كوفيراج_فيل_وندير": "dbt_coverage.fail_under",
    "دبت_كوفيراج_كاتالوج": "dbt_coverage.Catalog",
    "دبت_كوفيراج_كاتالوج_جلب_تابل": "dbt_coverage.Catalog.get_table",
    "دبت_كوفيراج_كاتالوج_صفّي_تابليس": "dbt_coverage.Catalog.filter_tables",
    "دبت_كوفيراج_كاتالوج_فروم_نوديس": "dbt_coverage.Catalog.from_nodes",
    "دبت_كوفيراج_كاتالوج_كل_تابليس": "dbt_coverage.Catalog.all_tables",
    "دبت_كوفيراج_كوفيراج_ديف": "dbt_coverage.CoverageDiff",
    "دبت_كوفيراج_كوفيراج_ديف_جد_جديد_ميسيس": "dbt_coverage.CoverageDiff.find_new_misses",
    "دبت_كوفيراج_كوفيراج_ديف_جديد_ميسيس_سوماري": "dbt_coverage.CoverageDiff.new_misses_summary",
    "دبت_كوفيراج_كوفيراج_ديف_سوماري": "dbt_coverage.CoverageDiff.summary",
    "دبت_كوفيراج_كوفيراج_ريبورت": "dbt_coverage.CoverageReport",
    "دبت_كوفيراج_كوفيراج_ريبورت_إلى_جسون": "dbt_coverage.CoverageReport.to_json",
    "دبت_كوفيراج_كوفيراج_ريبورت_إلى_فورماتيد_نص": "dbt_coverage.CoverageReport.to_formatted_string",
    "دبت_كوفيراج_كوفيراج_ريبورت_إلى_قاموس": "dbt_coverage.CoverageReport.to_dict",
    "دبت_كوفيراج_كوفيراج_ريبورت_إلى_ماركدون_تابل": "dbt_coverage.CoverageReport.to_markdown_table",
    "دبت_كوفيراج_كوفيراج_ريبورت_فروم_تابل": "dbt_coverage.CoverageReport.from_table",
    "دبت_كوفيراج_كوفيراج_ريبورت_فروم_قاموس": "dbt_coverage.CoverageReport.from_dict",
    "دبت_كوفيراج_كوفيراج_ريبورت_فروم_كاتالوج": "dbt_coverage.CoverageReport.from_catalog",
    "دبت_كوفيراج_كوفيراج_ريبورت_فروم_كولومن": "dbt_coverage.CoverageReport.from_column",
    "دبت_كوفيراج_كوفيراج_نوع": "dbt_coverage.CoverageType",
    "دبت_كوفيراج_كولومن": "dbt_coverage.Column",
    "دبت_كوفيراج_كولومن_فروم_نود": "dbt_coverage.Column.from_node",
    "دبت_كوفيراج_كولومن_نوم_تيستس": "dbt_coverage.Column.num_tests",
    "دبت_كوفيراج_كولومن_هل_فاليد_دوك": "dbt_coverage.Column.is_valid_doc",
    "دبت_كوفيراج_كومبار": "dbt_coverage.compare",
    "دبت_كوفيراج_كومبار_ريبورتس": "dbt_coverage.compare_reports",
    "دبت_كوفيراج_كومبوت": "dbt_coverage.compute",
    "دبت_كوفيراج_كومبوت_كوفيراج": "dbt_coverage.compute_coverage",
    "دبت_كوفيراج_مانيفيست": "dbt_coverage.Manifest",
    "دبت_كوفيراج_مانيفيست_جلب_تابل": "dbt_coverage.Manifest.get_table",
    "دبت_كوفيراج_مانيفيست_فروم_نوديس": "dbt_coverage.Manifest.from_nodes",
    "دبت_كوفيراج_مين": "dbt_coverage.main",
}

DBT_COVERAGE_CONSTS = {
    "دبت_كوفيراج_اوتبوت_فورمات_ماركدون_TABLE": "dbt_coverage.OutputFormat.MARKDOWN_TABLE",
    "دبت_كوفيراج_اوتبوت_فورمات_نص_TABLE": "dbt_coverage.OutputFormat.STRING_TABLE",
}

IMPORT_MODULES = ['dbt_coverage']
IMPORT_CHECK = r"(?<![\w.])(?:dbt_coverage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DBT_COVERAGE_HELP = [
    "# dbt_coverage - مكتبة dbt_coverage للغة APL",
]

_DBT_COVERAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dbt_coverage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DBT_COVERAGE_CONSTS:
        return DBT_COVERAGE_CONSTS[word]
    if word in DBT_COVERAGE_FUNCS:
        return DBT_COVERAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DBT_COVERAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DBT_COVERAGE_TOKEN.sub(_dbt_coverage_replace, text)
