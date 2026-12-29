Last updated: 2026-12-08

# مكتبة dbt_coverage للغة APL

مكتبة dbt_coverage للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dbt_coverage`.

## التثبيت

```
عمار مكتبة تحميل dbt_coverage
```

أو من داخل مشروعك:

```apl
استورد dbt_coverage
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dbt_coverage`، فلازم تكون متسطبة:

```
pip install dbt-coverage
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 45، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دبت_كوفيراج_اقرأ_كوفيراج_ريبورت` | `dbt_coverage.read_coverage_report` | دالة |
| `دبت_كوفيراج_اكتب_كوفيراج_ريبورت` | `dbt_coverage.write_coverage_report` | دالة |
| `دبت_كوفيراج_اوتبوت_فورمات` | `dbt_coverage.OutputFormat` | دالة |
| `دبت_كوفيراج_تابل` | `dbt_coverage.Table` | دالة |
| `دبت_كوفيراج_تابل_جلب_كولومن` | `dbt_coverage.Table.get_column` | دالة |
| `دبت_كوفيراج_تابل_فروم_نود` | `dbt_coverage.Table.from_node` | دالة |
| `دبت_كوفيراج_تشيك_مانيفيست_فيرسيون` | `dbt_coverage.check_manifest_version` | دالة |
| `دبت_كوفيراج_حمّل_فيليس` | `dbt_coverage.load_files` | دالة |
| `دبت_كوفيراج_حمّل_كاتالوج` | `dbt_coverage.load_catalog` | دالة |
| `دبت_كوفيراج_حمّل_مانيفيست` | `dbt_coverage.load_manifest` | دالة |
| `دبت_كوفيراج_دو_كومبار` | `dbt_coverage.do_compare` | دالة |
| `دبت_كوفيراج_دو_كومبوت` | `dbt_coverage.do_compute` | دالة |
| `دبت_كوفيراج_فيل_كومبار` | `dbt_coverage.fail_compare` | دالة |
| `دبت_كوفيراج_فيل_وندير` | `dbt_coverage.fail_under` | دالة |
| `دبت_كوفيراج_كاتالوج` | `dbt_coverage.Catalog` | دالة |
| `دبت_كوفيراج_كاتالوج_جلب_تابل` | `dbt_coverage.Catalog.get_table` | دالة |
| `دبت_كوفيراج_كاتالوج_صفّي_تابليس` | `dbt_coverage.Catalog.filter_tables` | دالة |
| `دبت_كوفيراج_كاتالوج_فروم_نوديس` | `dbt_coverage.Catalog.from_nodes` | دالة |
| `دبت_كوفيراج_كاتالوج_كل_تابليس` | `dbt_coverage.Catalog.all_tables` | دالة |
| `دبت_كوفيراج_كوفيراج_ديف` | `dbt_coverage.CoverageDiff` | دالة |
| `دبت_كوفيراج_كوفيراج_ديف_جد_جديد_ميسيس` | `dbt_coverage.CoverageDiff.find_new_misses` | دالة |
| `دبت_كوفيراج_كوفيراج_ديف_جديد_ميسيس_سوماري` | `dbt_coverage.CoverageDiff.new_misses_summary` | دالة |
| `دبت_كوفيراج_كوفيراج_ديف_سوماري` | `dbt_coverage.CoverageDiff.summary` | دالة |
| `دبت_كوفيراج_كوفيراج_ريبورت` | `dbt_coverage.CoverageReport` | دالة |
| `دبت_كوفيراج_كوفيراج_ريبورت_إلى_جسون` | `dbt_coverage.CoverageReport.to_json` | دالة |
| `دبت_كوفيراج_كوفيراج_ريبورت_إلى_فورماتيد_نص` | `dbt_coverage.CoverageReport.to_formatted_string` | دالة |
| `دبت_كوفيراج_كوفيراج_ريبورت_إلى_قاموس` | `dbt_coverage.CoverageReport.to_dict` | دالة |
| `دبت_كوفيراج_كوفيراج_ريبورت_إلى_ماركدون_تابل` | `dbt_coverage.CoverageReport.to_markdown_table` | دالة |
| `دبت_كوفيراج_كوفيراج_ريبورت_فروم_تابل` | `dbt_coverage.CoverageReport.from_table` | دالة |
| `دبت_كوفيراج_كوفيراج_ريبورت_فروم_قاموس` | `dbt_coverage.CoverageReport.from_dict` | دالة |
| `دبت_كوفيراج_كوفيراج_ريبورت_فروم_كاتالوج` | `dbt_coverage.CoverageReport.from_catalog` | دالة |
| `دبت_كوفيراج_كوفيراج_ريبورت_فروم_كولومن` | `dbt_coverage.CoverageReport.from_column` | دالة |
| `دبت_كوفيراج_كوفيراج_نوع` | `dbt_coverage.CoverageType` | دالة |
| `دبت_كوفيراج_كولومن` | `dbt_coverage.Column` | دالة |
| `دبت_كوفيراج_كولومن_فروم_نود` | `dbt_coverage.Column.from_node` | دالة |
| `دبت_كوفيراج_كولومن_نوم_تيستس` | `dbt_coverage.Column.num_tests` | دالة |
| `دبت_كوفيراج_كولومن_هل_فاليد_دوك` | `dbt_coverage.Column.is_valid_doc` | دالة |
| `دبت_كوفيراج_كومبار` | `dbt_coverage.compare` | دالة |
| `دبت_كوفيراج_كومبار_ريبورتس` | `dbt_coverage.compare_reports` | دالة |
| `دبت_كوفيراج_كومبوت` | `dbt_coverage.compute` | دالة |
| `دبت_كوفيراج_كومبوت_كوفيراج` | `dbt_coverage.compute_coverage` | دالة |
| `دبت_كوفيراج_مانيفيست` | `dbt_coverage.Manifest` | دالة |
| `دبت_كوفيراج_مانيفيست_جلب_تابل` | `dbt_coverage.Manifest.get_table` | دالة |
| `دبت_كوفيراج_مانيفيست_فروم_نوديس` | `dbt_coverage.Manifest.from_nodes` | دالة |
| `دبت_كوفيراج_مين` | `dbt_coverage.main` | دالة |
| `دبت_كوفيراج_اوتبوت_فورمات_ماركدون_TABLE` | `dbt_coverage.OutputFormat.MARKDOWN_TABLE` | ثابت |
| `دبت_كوفيراج_اوتبوت_فورمات_نص_TABLE` | `dbt_coverage.OutputFormat.STRING_TABLE` | ثابت |
