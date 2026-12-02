# WorldWard proposed data changes

G3.2 review candidate against Engine commit 4fc0101a105c950d891a5e7b4e0b742cb9e90c88. The candidate files retain their existing schemas and technical IDs. Claude owns checking and integrating them. No runtime, save, package, release pin or approved rule is changed.

| File and field | Current | Proposed | Basis |
| --- | --- | --- | --- |
| materials.json: value_in_barley.per_kg.charcoal | 150 | 500 | derived recipe costs plus current authored skilled wage; model sensitivity, not historical market quote (ENGINE) |
| materials.json: value_in_barley.per_kg.ale | 300 | 450 | derived recipe costs plus current authored skilled wage; model sensitivity, not historical market quote (ENGINE) |
| materials.json: value_in_barley.per_kg.yarn | 4000 | 7000 | derived recipe costs plus current authored skilled wage; model sensitivity, not historical market quote (ENGINE) |
| materials.json: value_in_barley.per_kg.plank | 120 | 200 | derived recipe costs plus current authored skilled wage; model sensitivity, not historical market quote (ENGINE) |
| materials.json: value_in_barley.per_piece.axe | 15000 | 21000 | derived recipe costs plus current authored skilled wage; model sensitivity, not historical market quote (ENGINE) |
| materials.json: value_in_barley.per_piece.billhook | 9000 | 13000 | derived recipe costs plus current authored skilled wage; model sensitivity, not historical market quote (ENGINE) |
| materials.json: value_in_barley.per_piece.spade | 8000 | 8500 | derived recipe costs plus current authored skilled wage; model sensitivity, not historical market quote (ENGINE) |
| materials.json: value_in_barley.per_piece.sickle | 4000 | 5000 | derived recipe costs plus current authored skilled wage; model sensitivity, not historical market quote (ENGINE) |
| materials.json: value_in_barley.per_piece.knife | 2500 | 3300 | derived recipe costs plus current authored skilled wage; model sensitivity, not historical market quote (ENGINE) |
| animals.json: species.sheep.wool_g_per_year | 1200 | 800 | rounded vicinity of Peterborough estate fleece anchor; regional variation retained in research range (S05) |
| currencies.json: currencies.roman_republic.note | See reference | Chronology note only | chronological scope correction; no coin values or profile IDs renamed (S20) |

## Recipe margins

All figures below are **kg of barley-equivalent per existing one-worker-hour process**. The skilled wage is 1.5 kg/hour under the branch's eight-hour day. Raw material, fuel and named byproducts are included. Tool wear, buildings, transport, spoilage, unsold output and capital costs are excluded. Grind uses barley. These are model arithmetic, not historical profit observations.

| Process | Existing gross margin | Candidate gross margin | Candidate after skilled wage |
| --- | --- | --- | --- |
| grind | 6.300 | 6.300 | 4.800 |
| bake | 18.500 | 18.500 | 17.000 |
| malt | 2.400 | 2.400 | 0.900 |
| brew | -2.200 | 3.800 | 2.300 |
| char | -1.500 | 2.000 | 0.500 |
| saw | 0.700 | 1.900 | 0.400 |
| quarry | 0.750 | 0.750 | -0.750 |
| dress | 0.900 | 0.900 | -0.600 |
| dairy | 3.460 | 3.460 | 1.960 |
| butcher | 2.600 | 2.600 | 1.100 |
| tan | 9.200 | 9.200 | 7.700 |
| spin | 0.550 | 1.900 | 0.400 |
| weave | 4.200 | 2.400 | 0.900 |

Forging is priced over the recipe's actual iron-linked labour, rather than one hour:

| Item | Labour hours | Existing after-wage margin, kg barley | Candidate after-wage margin |
| --- | --- | --- | --- |
| axe | 3.90 | -2.102 | 2.078 |
| billhook | 2.40 | -1.504 | 1.376 |
| spade | 1.50 | 1.330 | 1.130 |
| sickle | 0.90 | 0.062 | 0.642 |
| knife | 0.60 | -0.124 | 0.396 |

The unchanged miller and baker recipes retain much larger margins than several crafts. This candidate repairs obvious negative local incentives; it does not equalise income or establish a steady state. Test the combined candidate against scarcity, tool replacement, household food access and finite trader demand before choosing prices.

## Integration questions for Claude

1. production.wage floors settlement into whole coins. At one base coin/kg barley, a labourer paid for one hour can receive zero despite a positive model wage. Fractional wage entitlement needs a conserved accounting treatment; changing coin labels alone will not solve it.
2. Bread and ale outputs need explicit water/process accounting; the dairy path needs a consistent whey/cream/butter allocation. These are research findings, not implementation changes in this packet.
3. Charcoal burning, malting, brewing and tanning need a distinction between active work and elapsed batch time. Current hourly throughput has not been historically qualified.
4. Wool's proposed 800 g/year is a local historical anchor, not a universal breed value. Milk and slaughter weights are retained because a better qualified replacement was not established.
5. production.json, buildings.json and demography rates remain reference-only. Their unsupported quantities are itemised in the threshold review rather than replaced with false precision.

## Acceptance for an eventual merge

Load the candidate with the actual data validators; preserve all technical IDs and old-save model selections. Check integer stock/seed accounting and price conversions. Run ordinary, harvest-failure, trader-absent, tool-shortage and community-repair scenarios with recorded seeds and comparable reports. Obtain explicit adoption of changed defaults. Refresh only the appropriate integrity pins after integration, under the existing release process.

## Remaining local margin gaps

Quarrying and stone dressing remain below the 1.5 kg/hour skilled wage in this candidate (by 0.750 kg and 0.600 kg respectively). The candidate does not claim to repair every trade. A further decision about task throughput, price or wage classification needs Claude's scenario review.
