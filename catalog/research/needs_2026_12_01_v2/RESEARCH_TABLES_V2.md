# G1 — Research tables v2

## G1.1 — Diet

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Adult energy planning envelope / kcal/person/day | 2000 | 2500 | 3200 | Modern physiological comparator; FAO/WHO/UNU 2004 | modern physiological analogue; low | [S07](https://www.fao.org/4/Y5686e/y5686e07.htm): Retains current adult design values as a sensitivity envelope, not a population measurement. |
| Young child reference examples / kcal/person/day | 950 | 1150 | 1350 | Modern physiological comparator; FAO/WHO/UNU 2004 | modern age-specific examples; low | [S08](https://www.fao.org/4/Y5686e/y5686e06.htm): Examples span ages one to five and differing reference bodies, not statistical quantiles. Infants need a separate feeding model. |
| Field-hand wheat allowance / modii/person/month | 4 | Not established | 4.5 | Roman Italy; c.160 BCE | prescription; medium | [S18](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Cato/De_Agricultura/B%2A.html): Winter/summer; enslaved estate labour. |
| Overseer/housekeeper/shepherd allowance / modii/person/month | 3 | 3 | 3 | Roman Italy; c.160 BCE | prescription; medium | [S18](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Cato/De_Agricultura/B%2A.html): Specific roles, not a free-household mean. |
| Chain-gang bread allowance / Roman librae/person/day | 4 | Not established | 5 | Roman Italy; c.160 BCE | prescription; medium | [S18](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Cato/De_Agricultura/B%2A.html): Seasonal; libra is not modern lb. |

Grain meals, pottage, pulses and available animal foods differed by season, means and work. Harvest allowances (S03) describe a selected workforce, not every household. Cato S18 is a separate prescriptive estate context. Calories alone do not establish nutritional adequacy.

## G1.2 — Food storage and spoilage

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Annual dry-grain loss sensitivity / percent/year | 5 | 10 | 20 | England / source-specific comparator; Source-specific; not automatically northern France | authored sensitivity informed by storage research; low | [S04](https://static1.squarespace.com/static/5a4d52ff7131a5845cdd5162/t/651d71c3c8cd503e759dc06f/1696428484454/The%2BEconomic%2BHistory%2BReview%2B-%2B2011%2B-%2BCLARIDGE%2B-%2BStorage%2Bin%2Bmedieval%2BEngland%2B%2Bthe%2Bevidence%2Bfrom%2Bpurveyance%2Baccounts%2B%2B1295.pdf): Only the middle value resembles a modern comparison discussed by the source. This is not a measured medieval low/mean/high. |
| Current 3 bp daily compounded loss / percent/year | Not established | 10.37 | Not established | Authored Greywater/game baseline; Versioned model, not historical measurement | calculation from source data; high | [ENGINE_V1](https://github.com/KingSav3ge/Fulcrum-Engine/tree/4fc0101a105c950d891a5e7b4e0b742cb9e90c88): 1-(1-0.0003)^365. The daily floor for tiny stocks and handling losses need separate review. |

Grain could be kept in different barns and granaries with distinct moisture, pests and handling (S04). Drying, salting and other preservation were different processes. Exact medieval shelf-life distributions for each food/store remain unqualified.

## G1.3 — Crops and farming

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Barley harvest-to-seed ratio / ratio | 2 | 3.75 | 6 | England / source-specific comparator; Source-specific; not automatically northern France | historical anchor plus authored sensitivity bounds; medium | [S02](https://www.bahs.org.uk/crop-yields-database/the-data/): 3.75 is Campbell's Alciston 1378 worked example. 2 and 6 are proposed scenario bounds, not database percentiles. Establish whether an account yield is already net of tithe before applying dues. |
| Current barley seed application / kg/100 m2 | Not established | 1.5 | Not established | Authored Greywater/game baseline; Versioned model, not historical measurement | authored branch baseline; low | [ENGINE_V1](https://github.com/KingSav3ge/Fulcrum-Engine/tree/4fc0101a105c950d891a5e7b4e0b742cb9e90c88): Keep pending local-account extraction and historical measure conversion. Gross harvest must reserve the next sowing. |
| Wheat seed / modii/iugerum | 4 | Not established | 5 | Roman Italy; c.60 CE | prescription; medium | [S19](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Columella/de_Re_Rustica/2%2A.html): Soil-dependent; retain volume unit. |
| Barley seed / modii/iugerum | 5 | 5 | 5 | Roman Italy; c.60 CE | prescription; medium | [S19](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Columella/de_Re_Rustica/2%2A.html): No automatic mass conversion. |
| Cropped rotation share / fraction arable | 0.5 | Not established | 0.666666667 | England; c.1275 comparator | prescription; medium | [S26](https://sourcebooks.web.fordham.edu/source/1275manors1.asp): Two systems, not average holdings. |

Accounts distinguish sowing, seed and harvest; fallow and rotation affect land use (S02). Retain local measures and gross/net conventions. Roman prescriptions S19 belong to a different setting; French local series remain to be extracted.

## G1.4 — Labour and working time

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Medieval task rates for felling, digging, reaping and building / person-hours/task | Not established | Not established | Not established | England / source-specific comparator; Source-specific; not automatically northern France | research gap; low | [S24](https://orca.cardiff.ac.uk/78217/1/Jervis%20et%20al%20-%20Final%20Text.pdf): The branch's task rates remain game estimates; no newly verified universal replacement is supplied. |
| Wheat cultivation through reaping / labour-days/iugerum | 10.5 | 10.5 | 10.5 | Roman Italy; c.60 CE | prescription; medium | [S19](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Columella/de_Re_Rustica/2%2A.html): Draught and hand tasks remain distinct. |
| Barley cultivation through reaping / labour-days/iugerum | 6.5 | 6.5 | 6.5 | Roman Italy; c.60 CE | prescription; medium | [S19](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Columella/de_Re_Rustica/2%2A.html): Not measured English productivity. |
| Bean cultivation / labour-days/iugerum | 7 | Not established | 8 | Roman Italy; c.60 CE | prescription; medium | [S19](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Columella/de_Re_Rustica/2%2A.html): Different ground histories; no mean. |
| Reaping and binding / worker-days/acre | 2.5 | 2.5 | 2.5 | England; c.1275 comparator | prescription-derived; medium | [S26](https://sourcebooks.web.fordham.edu/source/1275manors1.asp): 25 workers / 10 acres; later handling excluded. |
| Reaping/binding normalization / person-hours/international-acre | 20 | 25 | 30 | Modern normalization; assumed 8/10/12-hour days | calculated sensitivity; high | [S26](https://sourcebooks.web.fordham.edu/source/1275manors1.asp), [S37](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8): Day-length scenarios, not historical percentiles. |
| Reaping/binding normalization / seconds/100 m2 | 1779.15875 | 2223.94843 | 2668.73812 | Modern normalization; assumed 8/10/12-hour days | calculated sensitivity; high | [S26](https://sourcebooks.web.fordham.edu/source/1275manors1.asp), [S37](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8): Comparison stage, not whole grain-to-store harvest. |

Roman prescriptions separate draught ploughing, harrowing, hoeing, weeding and reaping (S19). Distinguish worker, team, crew and elapsed processing. The English cutting/binding comparison does not include every grain-to-store task.

## G1.5 — Livestock

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Peterborough cow milk equivalent / historical gallons/lactation | 100 | 115 | 130 | Peterborough estate, England; Medieval accounts; exact series needs source-specific dating | estate study; midpoint calculated; medium | [S05](https://publishing.cdlib.org/ucpressebooks/public/book/the-other-economy-pastoral-husbandry-on-a-medieval-estate.html): Do not silently convert medieval gallons to modern imperial gallons; milk for calves is not saleable surplus. |
| Sheep fleece proposal / g/head/year | 500 | 800 | 1200 | Peterborough estate, England; Medieval accounts; exact series needs source-specific dating | historical anchor plus proposed envelope; low | [S05](https://publishing.cdlib.org/ucpressebooks/public/book/the-other-economy-pastoral-husbandry-on-a-medieval-estate.html): The estate discussion gives about 0.79 kg; 800 g is the proposed rounded baseline, not an all-England mean. |
| Ox hay supplement / Roman librae/head/day | 15 | Not established | 25 | Roman Italy; c.160 BCE | prescription; medium | [S18](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Cato/De_Agricultura/B%2A.html): Other feed also supplied; not total intake. |

Estate dairying and wool work produced different seasonal outputs (S05). Calf feed, milk retained and products sold are separate. Cato's ox ration is a distinct ancient prescription, not total intake for every animal.

## G1.6 — Buildings

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Historical bill of materials and labour distribution / kg and person-hours/building | Not established | Not established | Not established | England / source-specific comparator; Source-specific; not automatically northern France | research gap; low | [S21](https://historicengland.org.uk/advice/technical-advice/buildings/thatching-advice/): Do not relabel the existing 45 building recipes as measured reconstructions. |
| Universal one-year total decay / years to zero condition | Not established | 1 | Not established | Authored Greywater/game baseline; Versioned model, not historical measurement | current authored baseline; historical claim rejected; low | [ENGINE_V1](https://github.com/KingSav3ge/Fulcrum-Engine/tree/4fc0101a105c950d891a5e7b4e0b742cb9e90c88): Review as an abstract repair-demand meter. Structural life, roof wear and damage events should be separate. |
| Pure-calcite feed ideal / kg CaCO3/kg CaO | 1.785 | 1.785 | 1.785 | Chemical comparator; modern reference | chemical calculation; high | [S27](https://www.ipcc-nggip.iges.or.jp/EFDB/find_ef.php?ipcc_code=2.A.2&ipcc_level=2): Pure limestone; generic fieldstone insufficient. |
| Process CO2 ideal / kg CO2/kg CaO | 0.785 | 0.785 | 0.785 | Chemical comparator; modern reference | stoichiometric reference; high | [S27](https://www.ipcc-nggip.iges.or.jp/EFDB/find_ef.php?ipcc_code=2.A.2&ipcc_level=2): Fuel combustion is additional. |

Frames, infill, roof, foundations and fittings need different work and repair schedules. The lime chemistry constrains feed/output; it does not measure a medieval firing cycle. Local building bills remain open.

## G1.7 — Tools and clothing

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Universal axe expiry / working hours | 300 | 600 | 1200 | Authored Greywater/game baseline; Versioned model, not historical measurement | authored test envelope; low | [ENGINE_V1](https://github.com/KingSav3ge/Fulcrum-Engine/tree/4fc0101a105c950d891a5e7b4e0b742cb9e90c88): 600 is the existing value; bounds are scenario tests, not observed historical tool lives. |
| Clothing replacement and iron per tool / years/item and kg/item | Not established | Not established | Not established | England / source-specific comparator; Source-specific; not automatically northern France | research gap; low | [S23](https://historicclothing.wordpress.com/medieval-clothing/), [S24](https://orca.cardiff.ac.uk/78217/1/Jervis%20et%20al%20-%20Final%20Text.pdf): Retain repair, rehafting, sharpening, patching and reuse as distinct activities. |

Inventories and finds show assemblages of tools and repairable goods (S24); clothing reconstructions use layered, patched garments (S23). Rehafting, sharpening, patching and reuse do not equal destroying an entire item. Exact replacement intervals remain open.

## G1.8 — Prices and wages

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| English farm day wage, 1300s–1340s estimates / d/day | 1.32 | 1.46 | 1.51 | England / source-specific comparator; Source-specific; not automatically northern France | historical estimated decade series; medium | [S01](https://faculty.econ.ucdavis.edu/faculty/gclark/papers/echr2006.pdf): Range and representative decade values from Table 1, not individual-worker percentiles. |
| English farm day wage, 1370s–1440s estimates / d/day | 2.97 | 3.46 | 3.65 | England / source-specific comparator; Source-specific; not automatically northern France | historical estimated decade series; medium | [S01](https://faculty.econ.ucdavis.edu/faculty/gclark/papers/echr2006.pdf): Use a dated profile. Meals, season, place and occupation prevent a universal rate. |
| Disputed carpenter wage floor / d/day plus drink | 6 | Not established | Not established | London, England; 1339 dispute | particular dispute; medium | [S22](https://pure.royalholloway.ac.uk/ws/files/27817538/2017leachdsphd.pdf): Not a general wage average; no asserted completed assault. |

Accounts record money alongside food or other allowances, and task pay alongside day pay. Clark S01 and Leach S22 represent different workers and dates. Keep those contexts instead of making one national wage.

## G1.9 — Money, cash, credit and barter

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| English accounting equivalence / pence/pound | 240 | 240 | 240 | Authored Greywater/game baseline; Versioned model, not historical measurement | accounting identity; low | [ENGINE_V1](https://github.com/KingSav3ge/Fulcrum-Engine/tree/4fc0101a105c950d891a5e7b4e0b742cb9e90c88): Twelve pence/shilling and twenty shillings/pound; denominations are not proof every household holds cash. |
| Household cash stocks or general credit rate / coins/household or percent/year | Not established | Not established | Not established | Cambrai, northern France; 1298–1360 source scope | research gap; low | [S10](https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/manors/), [S14](https://www.persee.fr/doc/rural_0014-2182_1972_num_48_1_1815): Northern French account systems and local debts must be researched separately. |

Accounting value, actual coin, a tally or delayed debt were distinct. A price unit need not mean a coin changed hands. French account systems and Roman chronology require their own profiles; household cash distributions remain open.

## G1.10 — Population

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Fertility stress-test envelope / births/eligible woman/year | 0.2 | 0.28 | 0.35 | Authored Greywater/game baseline; Versioned model, not historical measurement | authored sensitivity; low | [ENGINE_V1](https://github.com/KingSav3ge/Fulcrum-Engine/tree/4fc0101a105c950d891a5e7b4e0b742cb9e90c88): These are model targets, not demographic estimates extracted from the cited mortality research. |
| Infant mortality, marriage ages and life expectancy / probability and years | Not established | Not established | Not established | England / source-specific comparator; Source-specific; not automatically northern France | research gap; low | [S25](https://pubmed.ncbi.nlm.nih.gov/28006969/): Do not infer a general survival table from one cemetery or conflate life expectancy at birth with remaining adult life. |

Households changed through births, deaths, marriage and migration. The records here do not supply a complete age-specific population schedule. Model rates remain authored; source/code timing must be reconciled before fitting historical hazards.

## G1.11 — Health and care

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Universal starvation death or recovery timer / days | Not established | Not established | Not established | England / source-specific comparator; Source-specific; not automatically northern France | historical/medical calibration gap; low | [S25](https://pubmed.ncbi.nlm.nih.gov/28006969/): Keep adopted warning rules labelled game rules. No researched replacement death timer is proposed. |
| Injury healing or childbirth risk / days or probability | Not established | Not established | Not established | England / source-specific comparator; Source-specific; not automatically northern France | research gap; low | [S25](https://pubmed.ncbi.nlm.nih.gov/28006969/): No universal rate is supported by the opened material. |

The opened mortality evidence concerns outcomes, not a treatment manual or universal healer effectiveness. Select a dated care tradition and appropriate clinical/historical review before assigning treatment effects or healing times. No clinical replacement timer is supplied.

## G1.12 — Village government

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Universal village council size or election interval / seats or days | Not established | Not established | Not established | England / source-specific comparator; Source-specific; not automatically northern France | no universal historical value; high | [S10](https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/manors/): The game's three seats, annual election and population bands remain authored. |
| Steward's inspection rounds / visits/manor/year | 2 | Not established | 3 | England; c.1275 comparator | prescription; medium | [S26](https://sourcebooks.web.fordham.edu/source/1275manors1.asp): Estate office, not council elections. |

Manorial records distinguish officers, courts, obligations and local custom (S10). Estates, parishes, boroughs and Crown offices overlap rather than forming one population ladder. A fictional council must be labelled as such.

## G1.13 — Law and crime

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| London/York homicide estimate / deaths/100000 person-years | 20 | 25 | 30 | Named English cities; Medieval coroners: source-specific series | historical reconstruction; midpoint derived; medium | [S06](https://link.springer.com/article/10.1007/s10609-025-09512-7): Population denominators and missing records limit precision. |
| Oxford homicide estimate / deaths/100000 person-years | 90 | 100 | 110 | Named English cities; Medieval coroners: source-specific series | historical reconstruction; midpoint derived; medium | [S06](https://link.springer.com/article/10.1007/s10609-025-09512-7): Exceptional urban case; not a village setting or per-contest lethality estimate. |

Coroners record fatal cases rather than all quarrels (S06); courts also preserve accusations, testimony and decisions. Do not turn an urban person-year rate into a probability that one village fight kills.

## G1.14 — Taxes and dues

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Carlisle 1377 poll-tax levy / d/liable person | 4 | 4 | 4 | Carlisle, England; 1377 levy | edited historical account; high | [S13](https://archaeologydataservice.ac.uk/archiveDS/archiveDownload?t=arch-2055-1%2Fdissemination%2Fpdf%2FArticle_Level_Pdf%2Ftcwaas%2F002%2F1958%2Fvol58%2Ftcwaas_002_1958_vol58_0013.pdf): One event, age and exemptions matter; do not repeat annually. |
| Total burden of rent, tithe, labour and tolls / share of output | Not established | Not established | Not established | England / source-specific comparator; Source-specific; not automatically northern France | local-custom research gap; low | [S10](https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/manors/), [S12](https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/medieval-customs-accounts/): The game's communal harvest tenth is not automatically a parish tithe or a national tax. |

Liability depended on recipient, tenure, assessment and occasion (S10, S12, S13). A one-off levy, a rent, tithe and market toll are different obligations. Record actual collection separately from what was owed.

## G1.15 — Markets and trade

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Selected weekly market interval / days | 7 | 7 | 7 | England / source-specific comparator; Source-specific; not automatically northern France | conditional institution design; high | [S11](https://archives.history.ac.uk/gazetteer/gazweb1.html): Not every settlement has a market, and a grant is not proof of operation. |
| Market distance, fair duration and merchant demand / km, days and quantity | Not established | Not established | Not established | England / source-specific comparator; Source-specific; not automatically northern France | place-specific research gap; low | [S11](https://archives.history.ac.uk/gazetteer/gazweb1.html): Attach researched place/date evidence before assigning routes or finite demand. |

Markets and fairs had particular grants, locations and operating histories (S11). A charter is not proof a market functioned at the chosen date. Goods, money, unsold stock and return travel remain finite.

## G1.16 — Transport

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Walking speed and carried load calibration / km/h and kg/person | Not established | Not established | Not established | Authored Greywater/game baseline; Versioned model, not historical measurement | research gap; low | [ENGINE_V1](https://github.com/KingSav3ge/Fulcrum-Engine/tree/4fc0101a105c950d891a5e7b4e0b742cb9e90c88): The current 25 kg carrying cap is a game assumption; no source-backed universal road speed is supplied. |
| Ox cart / km/travel-day | 12 | 12 | 12 | Roman imperial network; research model published 2012 | research model parameter; medium | [S29](https://www.ancientportsantiques.com/wp-content/uploads/Documents/ETUDESarchivees/MedNavigationRoutes/ORBIS-Scheidel2012.pdf): Sustained daytime travel. |
| Porter/heavily loaded mule / km/travel-day | 20 | 20 | 20 | Roman imperial network; research model published 2012 | research model parameter; medium | [S29](https://www.ancientportsantiques.com/wp-content/uploads/Documents/ETUDESarchivees/MedNavigationRoutes/ORBIS-Scheidel2012.pdf): Load mass unspecified. |
| Foot/moderate pack / km/travel-day | 30 | 30 | 30 | Roman imperial network; research model published 2012 | research model parameter; medium | [S29](https://www.ancientportsantiques.com/wp-content/uploads/Documents/ETUDESarchivees/MedNavigationRoutes/ORBIS-Scheidel2012.pdf): No medieval road-tier coefficient established. |

Account for distance, route, load, terrain, weather and rests. ORBIS uses sustained travel-day model rates, not hourly medieval road speeds.

## G1.17 — Seasons, weather and disasters

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Great Famine core episode / calendar years | Not established | Not established | Not established | Northwestern Europe, spatially varying; 1315–1317 episode | historical climate study; high | [S09](https://www.nature.com/articles/s43247-020-00016-3): Year numbers identify the episode; they are not low/typical/high annual probabilities. Dated episode 1315–1317, not low/typical/high probabilities. |
| Bad-year recurrence and local weather distribution / probability/year | Not established | Not established | Not established | Northwestern Europe, spatially varying; 1315–1317 episode | regional research gap; low | [S09](https://www.nature.com/articles/s43247-020-00016-3): Do not turn one correlated multiyear crisis into an independent yearly die roll. |

Sowing and harvest met seasonal constraints; the reconstructed 1315–1317 crisis was correlated across years and places (S09). It supplies no independent annual famine probability or daily weather distribution.

## G1.18 — Fuel

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Charcoal conversion sensitivity / percent wood mass retained | 10 | 20 | 25 | Modern traditional-kiln comparator, Asia; 1953 study | modern traditional-kiln analogue; low | [S17](https://www.fao.org/4/x5366e/x5366e05.htm): Specify dry/green basis. The existing five-to-one conversion is the 20% scenario, not proof of hourly throughput. |
| Domestic annual fuel demand / kg/household/year | Not established | Not established | Not established | England / source-specific comparator; Source-specific; not automatically northern France | research gap; low | [S21](https://historicengland.org.uk/advice/technical-advice/buildings/thatching-advice/): Industry, baking and brewing must be separate from heating and cooking demand. |
| London aggregate fuel reconstruction / paper tons dry-wood-equivalent/person/year | Not established | 1.76 | Not established | London/hinterland; c.1300/1400 reconstruction | historical model; low | [S28](https://www.academia.edu/166759078/Fuelling_the_City_Production_and_Distribution_of_Firewood_and_Fuel_in_Londons_Region_1290_1400): Industry included; later comparator; no kg candidate. |

Separate household heat/cooking from fuel already charged to workshops. The London aggregate reconstruction includes industry and must not be multiplied by household size as a domestic ration.

## G1.19 — Skills, training and literacy

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Formal London apprenticeship planning range / years | 7 | 8 | 10 | England / source-specific comparator; Source-specific; not automatically northern France | historical training context; representative midpoint; medium | [S22](https://pure.royalholloway.ac.uk/ws/files/27817538/2017leachdsphd.pdf): Contract terms are not a universal skill curve; rural and other-regional learning differs. |
| Skill gain, decay and literacy prevalence / points/hour and percent | Not established | Not established | Not established | England / source-specific comparator; Source-specific; not automatically northern France | research gap; low | [S22](https://pure.royalholloway.ac.uk/ws/files/27817538/2017leachdsphd.pdf): No historical evidence supports a universal points-per-hour equation. |
| London customary apprenticeship minimum / contract years | 7 | Not established | Not established | London, England; late thirteenth century onward | legal/customary minimum; medium | [S22](https://pure.royalholloway.ac.uk/ws/files/27817538/2017leachdsphd.pdf): Not an empirical skill-gain curve. |

Apprenticeship joined household service and productive work with training and institutional access (S22). Contract years are not effective practice hours. Informal rural learning differed; no universal exponential gain curve is measured here.

## G1.20 — Fights and contests

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Fatality conditional on a brawl or blow / probability/contest | Not established | Not established | Not established | Named English cities; Medieval coroners: source-specific series | not inferable from homicide counts; low | [S06](https://link.springer.com/article/10.1007/s10609-025-09512-7): Do not convert annual deaths into a combat probability. U2 remains for the user's decision with Claude's options. |

Fatality records preserve selected incidents, not every blow or near miss. Actual contests depend on participants, circumstances and intervention. Keep historical evidence separate from Ian's lethality choice and Claude's resolver.

## G1.21 — Social life, culture and faith

| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Universal days forbidden to work / days/year | Not established | Not established | Not established | Unqualified local profile; No qualified historical period | local-practice research gap; low | [S16](https://production.english-heritage.org.uk/easter/how-did-medieval-monks-and-nuns-celebrate-easter/): Feasts, fasts, occupations, household observance and exemptions vary. |
| Working weeks in ploughing argument / weeks/year | 44 | 44 | 44 | England; c.1275 comparator | prescription; medium | [S26](https://sourcebooks.web.fordham.edu/source/1275manors1.asp): Eight weeks include holy days and other impediments. |

Religious calendars could date agreements and organize gatherings (S42). Estate rations and monastic accounts describe particular practices, not every lay household. Local observance, belief, capacity and participation need separate records.

Sources/locators: SOURCES_V2.md. See RESEARCH_METHOD_AND_ERRATA.md for transfer limits. Null is an evidence gap, not zero.
