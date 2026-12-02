# R1 research handoff — an empty region before settlements

| Question | Evidence and distinction | Remaining input / owner |
| --- | --- | --- |
| What covers the land? | LCM describes current cover; ALC describes limitations arising from climate, terrain and soil. These are different attributes. | Claude defines the region representation; dated locality evidence selects proportions. |
| What could be cultivated? | Potential arable ground is not already a sown field. An empty region need not have crops, buildings or grants. | Local soil, slope, wetness and climate evidence; R3 chooses and develops a site. |
| What grows? | FR/FRY distinguish standing volume, age, management and increment. Modern prescribed stands cannot supply one universal natural growth rate. | Species/site/age curves, regeneration, mortality, decomposition and biomass allocation remain uncalibrated. |
| What does rain supply? | MO supplies monthly normal reference values; OWDA supplies reconstructed summer moisture indices. Neither is a local daily generator. | Claude models weather, catchments, runoff, storage, evaporation and events; historical local calibration remains open. |
| What supports animals? | ROE and FISH supply bounded modern lifecycle/habitat examples. Fecundity does not supply net recruitment. | Local presence, age/sex structure, survival, food competition, movement and carrying capacity. |
| Where are minerals? | BGS distinguishes geological raw materials and processed products. Occurrence does not establish an accessible reserve. | Geological site selection, grade, depth, exposure and recoverability. No random occurrence probability is invented. |
| What can people gather later? | HAZEL is a first-event phenology window. Wildlife consumption and regeneration also use fruit/seed. | Species quantities, access, labor, processing and rights at R3. No human harvest exists in R1. |

This is research support, not an adopted Engine schema. The data sidecars deliberately have no runtime loader, profile selection or world mutation. Claude owns representations, dynamics, seeded generation, replay and test execution.

## Land accounting for review

Use one ground-area partition when reporting totals. If a place is both wooded and grazed, a label such as wood pasture must not make its hectares count twice. Canopy, ground vegetation, geology, soil, drainage and potential cultivation can be separate attributes of the same ground. Water width/area and any subterranean deposit need their own documented geometry.

Modern LCM classes are a vocabulary comparator, not an allocation recipe. Do not carry modern improved grassland, cultivated acreage, planted conifers or urban proportions into an empty medieval region. Woodland cover alone cannot identify timber quality or establish how much mature stem wood exists. No percentage mix is selected here. [LCM](https://nora.nerc.ac.uk/id/eprint/535542/1/N535542JA.pdf), [ALC](https://www.gov.uk/government/publications/agricultural-land-soils-and-development-advice-for-developers-and-local-planning-authorities-lpas/guide-to-assessing-development-proposals-on-agricultural-land).

## Resource accounting questions

The eleven entries in data/resource_constraints.json separate standing timber, loose/brush wood, building stone, calcareous stone, clay, iron ore, peat, salt source, freshwater fish, game and wild fruit/seed. They carry source references and unresolved stock/rate fields. They are not eleven independent free supplies.

A tree cannot supply its whole mass as both timber and brush. Limestone is a selected kind of stone, not every rock. Ore is not worked iron. Brine or seawater is not ready salt. A catchment is not a container holding all rainfall forever. A wild animal killed later cannot remain in the breeding population. Seed eaten by animals cannot also enter a human food store or become a new tree without an accounted allocation. These are review questions for the single Core, not a second ledger implemented by Catalog.

No modern mineral output, forestry rotation or commercial stocking density is adopted. Peat's slow depth accumulation cannot be treated as annual replacement of cut fuel. The ordinary productivity of an undisturbed region may fluctuate with age structure, succession and weather; “stable” need not mean that every stock is exactly constant.

## Seasons and historical scope

MO is a modern national aggregate; it establishes an example of a seasonal curve, not daily variance, local extremes or historical conditions. Mean daily maximum/minimum temperatures are means of different quantities. They are not low/high confidence bounds and are not interchangeable with the daily mean.

OWDA reconstructs summer scPDSI at half-degree spacing. Its medieval wetness evidence helps test plausibility of correlated years, but an index cannot be converted directly into millimetres of rain, a winter temperature, harvest percentage or famine chance. A site/time extraction and its uncertainty must precede any local profile. Modern national observations and medieval proxy values are not combined into a fabricated historical series.

Roe and trout windows are modern guidance. Contemporary distribution, reintroductions, stocking, management and climate limit historical transfer. Animals breed within conditions; births, juvenile survival and movement remain separate. A lack of settlements at R1 does not by itself imply that every historical region contains every species.

## Evidence Claude's R1 runs should expose

These are proposed reporting questions, not executed acceptance tests or selected thresholds:

- Seed, region identity, initial state and exact model/data commit.
- Ground area by exclusive cover; overlapping attributes reported separately.
- Initial, minimum, maximum and final stocks; growth, mortality, transfers and losses identified by process.
- Weather sequence and seasonal ranges; explicit wet/dry extremes and persistent sequences.
- Wildlife by species and age/sex class, births and deaths; food/water constraints and migrations.
- State replay/continuation results and whether aggregation changes outcomes.
- Cases with zero starting stock or unsuitable habitat, so absent resources do not appear merely because the year advanced.

Claude chooses the actual run durations and tolerance proposals and reports results across seeds. Catalog has not run a region, demonstrated stability, established a human carrying capacity or selected U7.

## Handoff through R2–R5

R2 needs human food, seed reserve, fallow, pasture, woodland and fuel demands, water, labor and external dependencies against accessible seasonal resources. A total region area divided by one grain ration is insufficient. Any capacity table must state what diets, technology, trade, rights and bad years it assumes. Settlement caps and size levels remain U7, prepared from Claude's results.

At R3, a home plot remains empty until its structures, plants or animals are actually supplied. A home's upper allowance is not an endowment. Affluence, household work/care, settlement density, site resources, permission, construction, fodder and maintenance constrain it. This delivery selects no plot dimensions or animal allowances.

The earlier Greywater cast is retained as a reference for later G2.2 integration, not placed into the empty region. Regional neighbors and market episodes remain later-stage writing. No new lore or household stock is silently established by this research.
