# Source delta — wages and cooked meals

Observed 1 December 2026 at **Engine 32a20f9d5aafe2d79388df5ffcd04d42a3e0a622** on Claude's working branch. This is a second exact source observation, not a claim that the branch will remain here. The main research and its reproducible calculations retain their original **2ef630f133fdecc65afa98f4d337bc3b94a005fd** reference.

## What changed and which candidate to use

The source records user adoption of day wages worth 6 kg barley, harvest wages worth 8 kg, and servants' meals plus 1.5 kg a day. Those numeric amounts already existed in the earlier labour file; its status changed from proposed to adopted. The design also adds cooked meals. Ten materials and three bakery processes are new. Seven source files we compared, including abilities, animals, currencies, the cast, jobs, buildings and demographic code, have identical Git blob identities. Materials, production, labour, the material validator and the design text changed. The exact twelve-file comparison is in data/source_delta_observed.json.

**Use candidate_observed/ when reviewing changes against this later source.** Its materials file retains all 84 material records, their precision and the new cooking goods. It reapplies only the same eleven unselected price changes and a clearly proposed status. The wool and currency candidates are unchanged proposals because their source files did not change. The older candidate/ is retained solely for reproducing the 2ef comparison. Neither folder belongs in active Engine data without Claude's review.

The original description set covers 74 materials. Ten additional descriptions below bring editorial coverage to the 84 observed IDs. This does not initialize dishes, change recipes or activate a campaign.

## Wage and margin review

The skilled opportunity-cost table in production.json remains 12 kg-equivalent per eight-hour day. A day-hire rate does not replace that table or prove that every craftsperson receives day-labour pay. We therefore keep three distinct sensitivity cases: 1,500 g/hour from the skilled table, 750 from adopted ordinary day hire and 1,000 from harvest hire. Servant cash pay cannot be compared alone: meals, housing, availability and the separate service agreement matter.

data/margins_observed.json provides **384 process cases** (16 processes, two price profiles, four skill bands, three cost scenarios) and **120 forge cases**. These are proportional arithmetic, not wage settlements or a simulated economy. They retain the original exclusions for capital, hauling, spoilage, idle time, density, finite demand and cash. The additional bakery entries expose costs; a positive margin cannot supply missing butter, honey, apples or purchasing money. Claude's reported runs are not rerun or certified here.

## Cooking parameters — G3.1 supplement

| Observed rule / figure | Review and treatment |
| --- | --- |
| Profiles: raw-1 default for unselected worlds; cook-split-1 selected explicitly | Preserve compatibility and explicit selection. Source records the split as adopted. Do not silently turn old worlds into cooking worlds. |
| Basic grain, flour and pulses: 50% uncooked energy; other specified raw staples: 0% | Authored energy-access rule, not a medical or food-safety statement. Keep actual mass, nutritional accounting and the selected energy multiplier distinct. No clinical calibration is supplied. |
| Basic soaked dish: 1.5 litres water/kg | Separate exact water withdrawal from grain stock and usable energy. Hydration does not create grain energy. This quantity is a reviewable recipe assumption. |
| Stew 1, pottage/pease pottage 2, porridge 3, flatbread 0.5 litres water/kg; cooked eggs 0 | Name selection depends on actual ingredients and dish precedence. These ratios need bounded cooking evidence; zero added water need not mean zero water already in an ingredient. No historical replacement is invented. |
| Fuel 1.5 kg brush per household meal; one cook-hour per meal | Fixed household cost changes per-person cost with household size. Test small and large households and shared meals before treating it as calibrated. Three meals imply 4.5 kg brush and three hours per household day, before any other fuel use. |
| Cook age at least 10; oldest available person first; working person can lose an hour | Review care, schooling, disability, other obligations and preferences. Being at home is not evidence of willingness or free time in player-facing fiction. Core owns labor allocation. |
| Gather below four meals; gathering opportunities at hours 8 and 12; 20 kg/hour | Four fuel-meals are 6 kg brush. One 20 kg trip supplies 13⅓ fuel-meals before other uses. Check travel, permission, season, finite woodland and competing work; this is not a universal collection rate. |
| Ten-meal initial woodpile if no fuel | 15 kg brush is authored starting stock. Record its initialization and provenance; do not describe it as gathered or purchased during play. |
| Dishes made and eaten immediately; no leftovers | Bounded runtime policy. Do not infer that all households always finish every pot or that cooked food cannot spoil. Leftover storage is a separate future capability. |
| Three bakery recipes, four pieces per batch; six kg brush per batch | Ingredient mass equals the stated product mass before fuel: meat 10 kg, apple 10.4 kg, honey cake 8 kg per batch. Baking loss, water, oven capacity, firing cycle and coproduct/outflow accounting need separate review. Do not change quantities merely to force a desired margin. |
| Pie energy 3,100 / 2,450 kcal/kg; cake 3,450; keeps 4 / 4 / 10 days; daily spoilage 2,500 / 2,500 / 800 basis points | All are authored recipe/storage values. Shelf-life labels and daily-loss rules need one explicit interpretation; they are not interchangeable measures. No safety guarantee or historically measured recipe is claimed. |
| Pie values 3,600 / 2,300; cake 4,200 g barley-equivalent/kg; process targets 10 / 10 / 8 kg | Prices and target stock are distinct from demand and available cash. Preserve separation between market values, recipe costs and completed transfers. |
| Treat: 250 g/person every seven days, comfortable/wealthy; later feast-day provision for others | Authored consumption preference. Household money, stock and participation still constrain it. Calendar support is explicitly pending in the source. |
| Reported village/town/famine deaths, quantities and 15% slowdown | Source-reported test observations only. They are neither new parameters nor checks run by this packet. Maintain the source's stated profile, population, harvest and trader conditions. |

All **39 added or replaced numeric-bearing design lines** are retained with exact observed line numbers in data/numeric_line_delta_observed.json. Numeric values in all four later JSON references have individual source links and transcription confidence in data/numeric_provenance_observed.json. These inventories establish coverage and provenance; they do not establish historical validity.

## Ten optional material descriptions — G2.4 supplement

| Material ID | Player-facing description |
| --- | --- |
| stew | Pieces of meat or fish share a pot with the other ingredients used for this meal. |
| pottage | Grain or pulses and vegetables have been cooked together into one dish. |
| pease_pottage | Peas or beans form the substance of this cooked dish. |
| porridge | Grain has been cooked with water into a spoonable meal. |
| flatbread | Flour has been made into oatcakes or flatbread for this meal. |
| cooked_eggs | Eggs prepared as part of a cooked meal. |
| soaked_grain | A basic dish made by soaking grain, flour or pulses in water. |
| meat_pie | A baked pie made with flour, butter, meat and onions. |
| apple_pie | A baked pie made with flour, butter, apples and honey. |
| honey_cake | A cake made with flour, butter, eggs and honey. |

These entries identify the observed recipe category. They make no promise about temperature, ownership, portion, freshness, taste, health or what the player has eaten. Select an entry only when that material is available to the player's view. Core results establish consumption and consequences.

## Still open

The source adoption labels above do not adopt this packet's price, wool, stat or balance proposals. U1/U3/U4 remain with Ian. Detailed French quantitative evidence, local craft/building bills, age-specific demographic evidence and clinical recovery remain open. The demographic findings and provisional stat-list comparison are unchanged at the later observed blobs. Claude and Emergent retain all implementation work assigned to them.
