# G3.2 — Proposed data and margin sensitivity

Frozen 2ef source comparison. Read [the later source supplement](SOURCE_DELTA_OBSERVED.md) and use candidate_observed/ for observed 32a source; the earlier candidate is retained for reproduction.

| File / field | Current | Proposed | Basis |
| --- | --- | --- | --- |
| materials.json: value_in_barley.per_kg.charcoal | 150 | 500 | Experienced-worker cost sensitivity, not an observed market price |
| materials.json: value_in_barley.per_kg.ale | 300 | 450 | Experienced-worker cost sensitivity, not an observed market price |
| materials.json: value_in_barley.per_kg.yarn | 4000 | 7000 | Experienced-worker cost sensitivity, not an observed market price |
| materials.json: value_in_barley.per_kg.plank | 120 | 200 | Experienced-worker cost sensitivity, not an observed market price |
| materials.json: value_in_barley.per_piece.axe | 15000 | 21000 | Experienced-worker cost sensitivity, not an observed market price |
| materials.json: value_in_barley.per_piece.billhook | 9000 | 13000 | Experienced-worker cost sensitivity, not an observed market price |
| materials.json: value_in_barley.per_piece.spade | 8000 | 8500 | Experienced-worker cost sensitivity, not an observed market price |
| materials.json: value_in_barley.per_piece.sickle | 4000 | 5000 | Experienced-worker cost sensitivity, not an observed market price |
| materials.json: value_in_barley.per_piece.knife | 2500 | 3300 | Experienced-worker cost sensitivity, not an observed market price |
| materials.json: value_in_barley.per_kg.stone | 5 | 15 | Positive reference-worker margin before capital/transport/spoilage; not a historical quote |
| materials.json: value_in_barley.per_kg.dressed_stone | 30 | 70 | Positive reference-worker margin before capital/transport/spoilage; not a historical quote |
| animals.json: species.sheep.wool_g_per_year | 1200 | 800 | Rounded vicinity of the earlier Peterborough fleece anchor, not an all-England mean |
| currencies.json: currencies.roman_republic.note | A modius of wheat (about 6.7 kg) at about 3 sestertii. | Late-Republican/early-Imperial accounting needs a dated selection. Aureus availability and the 25-denarius convention are not universal Republican circulation. The price level remains authored. | Clarification only; no denomination or numeric price-level change |

All files are separately proposed and inactive. Current precision fields and schema are retained. Old materials candidates must not overwrite newer source. Production/buildings remain reference-only; no unqualified replacement bills/rates are invented. Demographic constants are reviewed separately, not presented as an existing Engine JSON format.

## Process comparison

| Process | Skill | Current margin | Candidate margin |
| --- | ---: | ---: | ---: |
| bake | 0 | 9785.000 | 9785.000 |
| bake | 40 | 14225.000 | 14225.000 |
| bake | 65 | 17000.000 | 17000.000 |
| bake | 100 | 20885.000 | 20885.000 |
| brew | 0 | -2842.000 | 818.000 |
| brew | 40 | -3370.000 | 1730.000 |
| brew | 65 | -3700.000 | 2300.000 |
| brew | 100 | -4162.000 | 3098.000 |
| butcher | 0 | 83.500 | 82.700 |
| butcher | 40 | 707.500 | 706.700 |
| butcher | 65 | 1097.500 | 1096.700 |
| butcher | 100 | 1643.500 | 1642.700 |
| char | 0 | -2440.000 | -315.000 |
| char | 40 | -2800.000 | 165.000 |
| char | 65 | -3025.000 | 465.000 |
| char | 100 | -3340.000 | 885.000 |
| dairy | 0 | 610.600 | 610.600 |
| dairy | 40 | 1441.000 | 1441.000 |
| dairy | 65 | 1960.000 | 1960.000 |
| dairy | 100 | 2686.600 | 2686.600 |
| dress | 0 | -951.000 | -341.000 |
| dress | 40 | -735.000 | 115.000 |
| dress | 65 | -600.000 | 400.000 |
| dress | 100 | -411.000 | 799.000 |
| grind | 0 | 2343.000 | 2343.000 |
| grind | 40 | 3855.000 | 3855.000 |
| grind | 65 | 4800.000 | 4800.000 |
| grind | 100 | 6123.000 | 6123.000 |
| malt | 0 | -36.000 | -36.000 |
| malt | 40 | 540.000 | 540.000 |
| malt | 65 | 900.000 | 900.000 |
| malt | 100 | 1404.000 | 1404.000 |
| quarry | 0 | -1052.500 | -138.125 |
| quarry | 40 | -872.500 | 401.875 |
| quarry | 65 | -760.000 | 739.375 |
| quarry | 100 | -602.500 | 1211.875 |
| saw | 0 | -1098.000 | -376.000 |
| saw | 40 | -930.000 | 80.000 |
| saw | 65 | -825.000 | 365.000 |
| saw | 100 | -678.000 | 764.000 |
| spin | 0 | -1164.500 | -341.000 |
| spin | 40 | -1032.500 | 115.000 |
| spin | 65 | -950.000 | 400.000 |
| spin | 100 | -834.500 | 799.000 |
| tan | 0 | 4109.500 | 4108.700 |
| tan | 40 | 6317.500 | 6316.700 |
| tan | 65 | 7697.500 | 7696.700 |
| tan | 100 | 9629.500 | 9628.700 |
| weave | 0 | 1062.000 | -36.000 |
| weave | 40 | 2070.000 | 540.000 |
| weave | 65 | 2700.000 | 900.000 |
| weave | 100 | 3582.000 | 1404.000 |

Units are grams barley-equivalent per idealized worker-hour after materials, listed tool amortization and the full reference skilled wage. Inputs/outputs scale together. Remaining negative novice cases are exposed; the candidate is not a general-equilibrium or affordable-household result. Forge-item details and assumptions are in data/margin_sensitivity_v2.json. No simulation was run.
