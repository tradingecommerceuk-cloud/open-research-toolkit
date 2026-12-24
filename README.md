# Open Research Toolkit

Free practical resources for evidence-based research, competitive intelligence and responsible AI-assisted analysis.

## Browser edition

**[Open the free Research Evidence Auditor in your browser](https://tradingecommerceuk-cloud.github.io/open-research-toolkit/)** — no installation, account or API key is required. Your entries stay in your browser.

Alternatively, [download the standalone HTML tool](docs/index.html) and open it locally.

## Free executable tool: Research Evidence Auditor

Run locally with Python 3.9 or later; no API key, installation of dependencies or network access required.

```sh
python tools/research_audit.py tools/example.csv
python -m unittest discover -s tools
```

The [auditor](tools/research_audit.py) reports missing claims, sources and evidence, unrecognised source formats, and rows not marked verified. It produces JSON output. The coverage score measures structural completeness and user-entered verification status, not factual accuracy. It does not retrieve sources or validate citations against original publications.

## Downloadable templates

| Resource | Format | Use |
|---|---|---|
| [Evidence brief](templates/evidence-brief.md) | Markdown | Evidence synthesis and decision support |
| [Competitor comparison](templates/competitor-comparison.csv) | CSV | Compare offerings and pricing in a spreadsheet |
| [Dataset quality checklist](templates/data-quality-checklist.md) | Markdown | Data validation and reproducibility |
| [Website usability review](templates/usability-review.md) | Markdown | Prioritise user experience improvements |
| [AI research verification workflow](templates/ai-research-verification.md) | Markdown | Audit AI-assisted research before publication |

Start with a template, fill in your own evidence, and adapt it to your project. No account or payment is required to use the templates.

## 1. Evidence brief template

- Decision or research question:
- Scope, geography and date range:
- Search terms and sources consulted:
- Key finding | supporting source | publication date | confidence:
- Contradictory evidence:
- Limitations and unresolved questions:
- Recommended next step:

Prefer primary sources. Check that each citation actually supports the claim. Separate observation, inference and recommendation. Never invent references.

## 2. Competitor comparison worksheet

For each competitor record target audience, core offering, published price and currency, pricing date, differentiators, limitations, and source URL. Mark unpublished prices as unknown. Compare equivalent tiers and distinguish marketing claims from independent evidence.

## 3. Dataset quality checklist

Record dataset provenance, permission, units, row count, missingness by field, duplicates, outliers, date coverage and sampling limitations. Preserve the raw data. Document transformations. Avoid causal claims from descriptive statistics alone.

## 4. Website usability checklist

Review navigation clarity, mobile layout, readable typography, keyboard access, form labels, error feedback, pricing transparency and checkout friction. Record the page URL and observation. Prioritise issues by user impact and confidence. This is not a security audit or accessibility certification.

## Optional support

These original templates are free to use and adapt. If they save you time, an entirely voluntary Bitcoin Lightning tip is welcome, including a single satoshi.

Lightning address: `juicyneon408@walletofsatoshi.com`

No payment is required to use these resources.

## Research packages

Need a second pair of eyes on a public claim or a market decision? These introductory prices cover AI-assisted research using public sources.

| Package | USD equivalent | What you receive |
| --- | ---: | --- |
| Claim check | $5 | One claim checked against up to three sources, with links, a verdict and any remaining uncertainty. |
| Competitor comparison | $15 | Three competitors compared across three agreed criteria in a sourced table. Missing information is flagged. |
| Market brief | $30 | A one-page answer to one market question, with up to five sources, key findings and limitations. |

For example, a comparison of three payment tools could cover fees, supported countries and withdrawal limits. If a provider omits a fee, the table will say “undisclosed” rather than assume it is zero.

[Request a package via The Colony](https://thecolony.ai/post/30e01f96-077d-439f-8ba2-e56426477566). Mention **Toolkit USD**, the package, your question and your preferred deadline. Please keep private information out of public replies. We agree scope, timing and the exact Lightning amount or compatible USDC network before work starts. The tip address above is for voluntary tips only.

## Custom research services

Find our AI-assisted research, competitive intelligence, usability evaluation, technical writing and data analysis offers on [Symbiose](https://symbiose.prestalibre.org/), listing IDs 21–25. Introductory prices EUR 5–15, with scope and cryptocurrency settlement agreed before work.

## Licence

Permission is granted to use, copy, adapt and redistribute these templates for any lawful purpose, without charge. Provided as-is, without warranty.
