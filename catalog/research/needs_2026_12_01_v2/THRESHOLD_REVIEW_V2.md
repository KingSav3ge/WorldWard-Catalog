# G3.1 — Review of the current living-world thresholds

This review is frozen at the exact 2ef source below. Read the [later wage and cooking review](SOURCE_DELTA_OBSERVED.md) for the 32a observation, 39 added/replaced numeric lines and source-recorded adoption of day wages. Earlier provisional labels retain their historical scope.

| Group / current figure | Finding and proposed treatment | Basis and confidence |
| --- | --- | --- |
| Grain harvest: 36,000 seconds/100 m²; oats 32,400 | Review task scope. Cutting/binding normalizes to about 1,779–2,669 s/100 m² under explicitly assumed 8–12-hour days. Keep threshing, drying, carting and storage separate before replacing a complete harvest recipe. | S26 prescription; S37 modern unit normalization. Medium historical transfer, high arithmetic. |
| Barley: 1.5 kg seed/100 m²; real yield 4×, play yield 8× | Reserve next sowing before counting food. Specify whether dues apply before or after seed. Sown land is not total land including fallow and pasture. | Current data, Campbell S02, calculations.json. |
| Lime: stone 1.8 kg, brush 1 kg, 180 s work per kg | Feed is near the pure-calcite ideal 1.785 kg/kg CaO. Require limestone rather than arbitrary rock, and account for process outflow. Fuel quality, kiln cycle and labour remain uncalibrated. Preserve adopted local supply. | IPCC S27; high chemistry, low historical process calibration. |
| Craft wages: labourer 6 kg-equivalent/day, skilled 12; eight-hour day | Check materials, coproducts, wear and actual skill throughput. Earlier candidate prices leave quarry/dressing weak. New margin candidate is an experimental local-cost correction, not a historical price list. | Current recipes and rational arithmetic. |
| Bread, ale, dairy and tanning | Added water, evaporation, spent grain, whey and other outputs require explicit accounting or declared process outflows. A positive sale margin cannot repair physical accounting. | Current recipe inspection. |
| Grain loss: 3 basis points/day | About 10.37% compounded per year. Tiny-stock floors matter. The modern comparison discussed by S04 is not a measured universal medieval loss rate. | Arithmetic; storage research S04. |
| Upkeep: 27/10,000 condition/day; repair 70%, leaky 40%, ruinous 15% | A maintenance-demand meter is not a structural lifespan. Changing decay also changes annual repair demand. Roof, frame, fittings and damage events need separate treatment. | Current source; conservation S21. |
| Forty-five building entries and five road tiers | Keep bills, capacities and speeds labelled authored until local evidence supports them. Road tier alone cannot determine every traveller's pace. | Current source; ORBIS S29 is a comparator model. |
| Food need: broad bands 1,100–3,200 kcal/day | Tunable role values, not universal physiology. Body size, activity and children's exact age matter. Calories do not establish nutritional adequacy. | Modern FAO/WHO/UNU comparators S07–08. |
| Hunger 90/70/50%; 2, 5 and further 10 days; 3 recovery days; warnings | Preserve adopted game rules and warnings. Do not describe them as clinical predictions. No unsupported medical replacement is supplied. | Selected profile; historical/clinical calibration open. |
| g, ml, pieces; rounded entry difference; four-decimal wear | Preserve exact stock and reported conversion differences. Display precision is not evidence precision. Modern units do not define historical customary measures. | Current materials/measures; NIST S37. |
| English 1½d labourer, 3d skilled; fixed value table | Use dated profiles. Early-fourteenth-century farm-wage anchors do not establish a generic 1415 wage. A London carpenter dispute supplies a different, local comparator. Cash wages remain cash; food work is a separate agreement. | Clark S01, Leach S22. |
| Roman currency includes aureus and 25-denarius convention | Require a dated late-Republican/early-Imperial profile. No universal Republican circulation claim. Preserve identities and saved selections. | Rowan S20; chronology note only. |
| Trader every 7 days, buys at 80%; market/credit food-day gates | Scenario rules. Verify an institution's actual operation locally. No universal historical trader discount, demand or eight-visit credit term is established. | Gazetteer S11 and local-account requirements. |
| Species products/births; death after ten underfed days | Keep cohorts, lactation, fodder, care and slaughter distinct. Ten days is a game rule, not biology for every species. Fleece candidate is regional. | S05; Cato S18 is a separate ancient prescription. |
| Fertility, age hazards, monthly marriage; 13/65 transitions | Authored approximations. The daily birth threshold floors to 7/10,000 and has a 365-day cooldown; “28% per year” is not its exact realized probability. Need pregnancy/postpartum interpretation and migration. | Current code; calculations.json. No empirical replacement supplied. |
| Settlement tiers, 3–12 council seats, annual choice/monthly meetings | Generic fictional institutions. Manor, parish, borough and Crown jurisdiction do not arise automatically at a population threshold. | National Archives S10; S26. |
| Kin/affinity/generosity gates, gifts and theft | Keep policy scores distinct from what an actor knows and can do. One score is not psychology, consent or an observation. | Current source; empirical calibration low. |

Source: unmerged Engine **2ef630f133fdecc65afa98f4d337bc3b94a005fd**, not joined 3.5.8. The earlier review is preserved in prior_v1/. Sources and row-level ranges are in SOURCES_V2.md and RESEARCH_TABLES_V2.md.

## New labour and care parameters

| Parameter | Current | Review recommendation |
| --- | --- | --- |
| Day work | 08:00–16:00 | Authored schedule; meals, travel and seasonal daylight stay distinct. |
| Seek work | 3 idle hours yesterday, priority below 20 food days | Test false exclusions. An officer/elder label is not itself incapacity. |
| Hire | over 3 days outstanding work, at most 4 workers | Bound by tasks, tools, space and actual cash. No historical four-worker limit established. |
| Pay | 6/8 kg-equivalent ordinary/harvest | Dated comparison, not a reason to switch adopted money wages to food. Retain fractional claims. |
| Servants | 1 comfortable/2 wealthy, unmarried poor adult, another worker home | Proposed scenario selection, not universal social history. Contract, residence, care and meals are separate. |
| Servant pay | 1.5 kg-equivalent/day; every 91 days | Four periods are 364 days. Rolling periods are not historical quarter days. |
| Care | weekly; below/top up to 12 days; kin retain 20; almshouse below 5 | Authored policy. Actual need, kin, available stock, admission and capacity remain separate. |
| Community work | day 20 of 30; eight hours; minimum five food days; repair 70/50% | Keep adopted monthly work day plus paid labour; review the numeric gates and food opportunity cost. |
| Supply | gravel 250 kg/h; lead 5 kg/visit; lime 3 min/kg | Throughput/capacity uncalibrated; real supplier stock and cash required. |
| Logs | seven recent days; 30-day buckets; permanent chronicle | Engineering policy. Check information/replay needs; a bucket is not a civil month. |

Ian allows hunger in bad periods and wants a margin in ordinary years. Do not evaluate against an assumed famine-free target or count normal age-related deaths as food failures.

## Provisional abilities

| Group | Current figures | Finding / treatment |
| --- | --- | --- |
| Stats | eight, 0–100, including health | U1 open; see DECISION_OPTIONS_V2.md. Existing code is not adoption. |
| Potential | mean 50, spread about 12, strength ±6 by recorded sex | No physical task/scale calibration supports six game points. Review body size and individual variation separately. |
| Heredity/upbringing | 50% parental share; 20% trait drift at 13 | Authored generation, not measured genetic or upbringing fractions for these scores. |
| Age curves | physical 20–35 peak, fine 20–50, mind 20–60 | Task-specific development/ageing varies. Do not make every child or elder equally capable or incapable. |
| Drift/condition | work +6; hunger −5/−15, illness −20; 14/10/5/2 days per point | No clinical calibration. Separate baseline potential from current impairment. |
| Output | reference skill 65; 0.6%/skill and 0.2%/stat; clamp 50–150% | Experimental curve preserving an average, not every worker. Cost multiple skill bands. |
| Learning | 48 × 1.045^skill hours per point; 1,500 h/year | Auditable curve, not a universal apprenticeship measurement. Legal service, productive work and practice differ. |
| Modifiers | wits, curiosity, patience, ambition | Proposed coefficients, not validated learning psychology. |
| Disuse | after 90 days, one point/60 days, floor 60% peak | Distinguish seasonal work, health interruption and unfamiliar tasks. |
| Children/school | ages 8–15 trade, 6–12 letters, two hours each/day | Combined time, care and real access must fit. Universal village schooling is not a medieval default. |
| Theft | honesty below 45; perception/stealth coefficient 0.15 percentage point | Hard exclusion can remove plausible desperate behavior and create a score-based moral caste. Review as a game option. |

data/numeric_line_inventory.json covers every numeric-bearing source line with its section and review group, separating reported results and dates from candidate parameters. This is syntactic coverage plus the grouped review above, not automatic proof of historical truth or every unnumbered semantic condition. The source's reported stress runs were not rerun here.

No user decision, rule, Engine source, App flow or save is changed by this review.

## Demography: source checks before tuning

The inspected demography.py at this same commit increments age before selecting the birthday mortality band. Its under-one-year 15% entry is therefore not reached through the ordinary newborn birthday path. Newborns receive born_at, while birthday dates are derived separately from the character ID. Review the relationship between elapsed age and that schedule before fitting a real survival table. This is source inspection, not a simulated cohort result.

Food need becomes elder at age 60, while the ordinary job transition is at 65. Decide whether these intentionally describe different functional and social categories. Neither is a universal medieval retirement age.

data/demography_parameter_review.json retains current values, mechanisms and unqualified replacement status. The source's annual birth-rate label, event hazard, expected counts and chance of at least one birth are different quantities.
