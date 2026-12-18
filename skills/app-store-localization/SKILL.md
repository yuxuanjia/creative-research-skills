---
name: app-store-localization
description: "Adapt store copy across locales and check placeholders and length budgets. Use for app store localization."
---

Build a glossary from approved UI labels. Preserve plan names, feature scope and how data enters the app. For each locale write natural copy, a literal back-translation of ambiguous promises and notes about terminology. Keep numbers and units consistent with the market.

Fill copy.csv with locale,field,source,target,limit. Leave limit blank if unknown. Compare simple placeholders like {price}, %@ and %1$d. Review plural rules, variable order and truncation manually. For instance, use “Log prices manually” when automatic lookup might be inferred. Deliver a field-by-locale table and a list of uncertain translations.

The example uses a custom budget of 24 Unicode code points. The helper checks simple placeholders. Verify storefront limits separately.

    python3 scripts/compare.py copy.csv
