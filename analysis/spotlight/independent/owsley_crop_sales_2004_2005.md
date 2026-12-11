# Independent tie-out: Owsley County crop sales, 2004 to 2005

Claim checked (POST.md, "The quota ends"): "Crop sales fell from $1.3 million in 2004 to $0.8 million in 2005, while the personal income of everyone in the county was about $90 million. Crop sales went from 1.5% of that income to under 1%."

Place: Owsley County, Kentucky (GEOFIPS 21189).

## Sources

- BEA CAINC45 (farm income and expenses), file `CAINC45_KY_1969_2022.csv` from the raw zip `data/raw/bea/CAINC45.zip` (zip dated October 31, 2023). Line 60, "Cash receipts: Crops", thousands of dollars.
- BEA CAINC30 (economic profile), file `CAINC30_KY_1969_2025.csv` from `data/raw/bea/CAINC30.zip` (zip dated November 12, 2026). Line 10, "Personal income", thousands of dollars.
- Own code: `/Users/ericpachman/.claude/jobs/7509953d/tmp/indep_crop/calc.py`. No project scripts or CSVs were opened.

## Values (thousands of current dollars)

| Year | Crop cash receipts (CAINC45 L60) | Personal income (CAINC30 L10) | Crops as % of personal income |
|---|---|---|---|
| 2003 | 1,541 | 84,466 | 1.82% |
| 2004 | 1,338 | 89,475 | 1.50% |
| 2005 | 817 | 90,129 | 0.91% |
| 2006 | 636 | 90,892 | 0.70% |

## Verdicts

1. "Crop sales fell from $1.3 million in 2004 to $0.8 million in 2005": holds. $1,338K rounds to $1.3M; $817K rounds to $0.8M. The drop is 38.9%.
2. "Personal income ... was about $90 million": holds. $89.5M in 2004 and $90.1M in 2005.
3. "Crop sales went from 1.5% of that income to under 1%": holds. 1.495% (rounds to 1.5%) in 2004 and 0.906% in 2005.
4. "The county's total barely changed": fair. Personal income rose from $89.475M to $90.129M, up $0.654M or 0.73% in current dollars. (Not adjusted for inflation; in real terms it fell slightly, since 2005 inflation was about 3.4%. "Barely changed" is fair either way.)

## Notes

- The two tables are different BEA vintages (CAINC45 file is the 2023 release; CAINC30 is the 2026 release). The farm proprietors' income line agrees across both files for these years (-96 in 2004, -674 in 2005), so the farm data have not been revised between vintages. Personal income in the older vintage could differ slightly; it would not change any verdict.
- Other CAINC45 lines that may matter for context: government payments rose from $65K (2004) to $293K (2005) and $333K (2006), and total cash receipts from marketings fell from $1,806K to $1,250K. Livestock receipts were about flat ($468K to $433K).
- All figures are nominal dollars.
