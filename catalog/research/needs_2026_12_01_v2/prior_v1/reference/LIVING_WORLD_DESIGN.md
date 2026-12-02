# Fulcrum living world design

Direction from the user, 1 December 2026:

1. **Real quantities.** Every resource has a real unit and amount. We know how
   many people a unit of grain feeds, and a part of a unit can be eaten.
2. **Recipes.** We know how much timber, stone and other material each structure,
   tool, weapon or piece of equipment needs.
3. **Living characters.** Every character has a routine, a life, a family, friends,
   a job and their own means of getting supplies.
4. **Free text.** Players write what their characters say and do in their own
   words. The game interprets it and writes out the scene. This reverses the
   earlier rule that words never become actions.
5. **Intent is not outcome.** What a player writes is what the character
   *attempts*. The world and other characters can intervene, the attempt can fail,
   and the result is whatever the rules produce. "I punch him in the mouth,
   sending his teeth flying" is an attempt to punch. Whether the punch is thrown,
   whether it lands and what it does are decided by the engine.

Decisions recorded on 1 December 2026:

- The quantities below are adopted as starting values.
- **Play-scale time:** long processes are compressed and yields scaled up so that
  play stays workable (see *Play scale*).
- Clear actions run immediately; unclear ones get one question; risky or
  irreversible ones are confirmed.
- **Death and lasting harm are possible, with warnings first.**
- **Contests use weighted, replayable chance.** Condition, skill, size, reach,
  equipment, position and surprise set the odds. One random draw per contest,
  derived from the world's state and the action's request id, decides it. The
  draw is recorded, and replays and retries give the same result, so nobody can
  reroll.

These rules stay in force: one authoritative Core world, conserved stock, actor-scoped
knowledge, atomic rejection, and replay without repeated effects. The engine decides
every outcome; AI may interpret words and write prose, never decide results.

The numbers below are **authored approximations** for play. They are plausible
pre-industrial figures, not historical calibration, and they are kept in data files
so they can be tuned without code changes.

---

## 1. Material model

### Units

All stock is a whole number in a base unit, so the Core keeps exact conservation:

| Kind | Base unit | Examples |
| --- | --- | --- |
| Mass | gram (g) | grain, flour, timber, clay, stone, iron, thatch |
| Count | piece | tools, weapons, stakes, arrows, animals |
| Volume (liquids) | millilitre (ml) | water, ale, milk |

Displays convert to sensible units (kg, tonnes). A "portion" or "bundle" is a
display convenience defined in grams, never a separate unit.

### Food and eating

| Food | Energy |
| --- | --- |
| Barley grain | 3,500 kcal per kg |
| Wheat grain | 3,300 kcal per kg |
| Oats | 3,800 kcal per kg |
| Dried peas or beans | 3,400 kcal per kg |
| Bread (from 1 kg flour) | about 1.4 kg of bread |

Daily need, by person:

| Person | kcal per day |
| --- | --- |
| Adult, heavy labour | 3,200 |
| Adult, ordinary work | 2,500 |
| Adult, resting or idle | 2,000 |
| Child (5 to 12) | 1,600 |
| Small child (under 5) | 1,100 |
| Elder | 2,000 |

- People eat at mealtimes (two meals a day by default). Each meal takes the grams
  needed for that person's share of the day's energy, so 1 kg of barley feeds one
  adult doing ordinary work for about 1.4 days. A small household doesn't use a
  whole sack at a meal; it uses exactly the grams it eats.
- **Hunger** is the day's energy received compared with need:
  - **Fed:** at least 90% of need.
  - **Hungry:** under 70%; work goes at three quarters of the normal pace.
  - **Weak:** under 50% for 2 days running; no heavy work.
- **Starving** (adopted, with warnings): after 5 days running under 50% of need,
  a person falls ill. They can do no work and need 100% of need for 3 days to
  recover. After 10 more days under 50% while ill, they die. The player is warned
  when someone becomes weak, when they fall ill, and 2 days before death is
  possible. Every step is recorded with its cause.

### Construction recipes

Labour is in person-hours with the right tools. Materials are consumed when the work
completes and reserved while it is in progress.

| Structure | Materials | Labour | Tools |
| --- | --- | --- | --- |
| Lean-to shelter (2 people, temporary) | timber 80 kg, brush or thatch 60 kg | 8 h | axe |
| Wattle-and-daub hut (4 x 5 m, household of 2 to 5) | timber 450 kg, wattle rods 250 kg, daub earth 2,500 kg, thatch 700 kg | 160 h | axe, billhook, spade |
| Stone footing for the hut | fieldstone 2,000 kg | 30 h | spade |
| Wattle fence (per 10 m) | stakes 25 kg timber, wattle rods 60 kg | 6 h | billhook |
| Raised granary (2 x 2 m) | timber 200 kg, thatch 150 kg | 40 h | axe |
| Garden plot (100 m², dug) | none | 12 h | spade |
| Hearth (stone) | fieldstone 300 kg, clay 100 kg | 6 h | none |

### Gathering and processing (one adult with the right tool)

| Work | Rate per hour | Tool |
| --- | --- | --- |
| Fell and dress timber | 25 kg | axe |
| Cut wattle rods | 15 kg | billhook |
| Cut thatch or reed | 20 kg | sickle |
| Dig earth or clay | 400 kg | spade |
| Gather fieldstone (short carry) | 150 kg | none |
| Forage (season-dependent, finite per area) | 0.3 kg of food | none |
| Grind grain to flour (hand quern) | 1.5 kg | quern |
| Carry on foot (load limit) | 25 kg per person per trip | none |

### Tools, weapons and equipment

| Item | Materials | Made by | Wear |
| --- | --- | --- | --- |
| Axe | iron 1.3 kg, ash haft 0.9 kg | smith | regrind after 600 h of use |
| Billhook | iron 0.8 kg, wood 0.3 kg | smith | 600 h |
| Spade (iron-shod) | iron 0.5 kg, wood 1.5 kg | smith and carpenter | 800 h |
| Sickle | iron 0.3 kg, wood 0.1 kg | smith | 400 h |
| Knife | iron 0.2 kg, wood or horn 0.05 kg | smith | 1,000 h |
| Hand quern | stone 25 kg | mason | lasts years |
| Spear | iron 0.4 kg, ash shaft 1.6 kg | smith and carpenter | n/a |
| Bow | yew stave 0.8 kg, linen string | bowyer | n/a |
| Arrows (12) | wood 0.4 kg, iron 0.1 kg, feathers | fletcher and smith | lost or broken in use |

Iron items need a smith, a forge and iron. In the Rise start nobody has those,
so they come by trade or in starting supplies.

### Farming

| Crop | Seed rate | Yield | Growing time | Labour per 100 m² |
| --- | --- | --- | --- | --- |
| Barley | 1.5 kg per 100 m² | 4x seed (6 kg) | about 100 days | dig 12 h, sow 1 h, tend 6 h, harvest and thresh 10 h |
| Peas or beans | 2 kg per 100 m² | 3x seed | about 80 days | similar |

Feeding one adult for a year takes about 260 kg of grain, roughly 4,500 m² of
barley. That's why Rise households need several fields, foraging, trade or help:
the arithmetic itself creates the pressure, and nothing has to be invented.

### Play scale

Real growing seasons and field sizes would make play slow. Following the user's
direction to find a middle ground, the data has one published play-scale table:

| Quantity | Real figure | Play scale |
| --- | --- | --- |
| Barley growing time | about 100 days | **30 days** |
| Peas or beans growing time | about 80 days | **24 days** |
| Barley yield | 4x seed | **8x seed** (12 kg per 100 m²) |
| Foraging | 0.3 kg food per hour | **0.6 kg per hour**, finite per area, renewing each season |
| Fell and dress timber | 25 kg per hour | **40 kg per hour** |
| A year of grain for one adult | about 4,500 m² of barley | about **2,200 m²**, harvested about 4 times a year in play |

Masses, energy, recipes and daily needs stay at their real values. Only time
and yield are scaled, so the arithmetic stays honest and the scale is visible to
players. Players also get "wait a day" and "wait until something happens".

---

## 2. People model

Every character is a full record in the Core:

- **Identity:** name, age, sex, household, home.
- **Family:** spouse, parents, children and siblings, as two-way links.
- **Friends and standing:** a per-pair affinity from -100 to 100, changed only by
  recorded events (help given, debts kept or broken, refusals, gifts).
- **Personality:** a few traits from 0 to 100, such as generosity, caution,
  diligence, sociability and pride. They are fixed at setup and shape decisions
  through published rules.
- **Job:** an occupation with a workplace, working hours, inputs, outputs and tools
  (for example woodcutter: timber; farmer: grain; steward: records and relief).
  This is how each household gets its own supplies.
- **Needs:** energy (food), rest, and later warmth and company.
- **Routine:** a daily schedule of sleep, meals, work, errands and social time,
  which needs and events can override (a hungry person looks for food first).
- **Possessions:** household stock, tools and personal items, all conserved.
- **Knowledge:** only what they have seen, been told or done (existing
  actor-scoped records).

### How characters decide

- Every hour, each non-player character follows their routine.
- At decision points (a need unmet, a request received, an offer, a debt due),
  a published rule chooses from their options, using their needs, traits, family
  and affinities, obligations and what they know.
- Each decision is recorded with its reason, so it can be explained and replayed.
- The engine decides. AI never chooses what a character does.

### Exchange

- Households trade by barter against a value table (for example 1 kg barley is
  worth 2 kg timber), help family and friends first, lend with obligations, and
  remember broken promises (the Oren rule, generalised).

---

## 3. Free text: write it, the game plays it

The player writes speech and actions in their own words. The pipeline:

1. **Interpret.** The text becomes structured intents:
   - **Speech:** the words, addressee and tone. The player's words are quoted as
     written.
   - **Actions:** a verb, targets, manner and order, each with a confidence.
   - The interpreter is an AI model constrained to the engine's action grammar, with
     a rule-based parser as fallback. It only proposes.
2. **Ask only when needed.** If the meaning is unclear, the game asks one short
   question. A clear action runs directly. A risky or irreversible one (giving away
   most of your food, striking someone) is confirmed first.
3. **Attempt, not outcome.** The interpreter separates what the character tries
   ("punch him in the mouth") from what the player hopes follows ("teeth flying
   across the room"). Only the attempt goes to the engine. The hoped-for outcome
   is kept as the character's intention, which narration may voice, but it is
   never recorded as fact.
4. **Others can intervene.** Before the attempt resolves, everyone present who
   notices it gets a reaction chance, decided by their own rules: step back, block,
   strike first, shout, grab an arm, run. Their reactions can stop, change or
   pre-empt the attempt. Movement, distance and readiness matter (someone across
   the room can't stop a punch in time).
5. **Resolve.** Each intent that survives is checked against the world (who and
   what is present, tools, stock, time, rights, condition) and resolved by verb
   resolvers: move, look, take, give, trade, eat, make, gather, build, work, rest,
   speak, ask, promise, threaten, push, strike, grapple, flee. A contested action
   compares the people involved: condition (fed, rested, injured), relevant skill
   or experience, size and reach, equipment, position and surprise. The result
   is whatever the rules produce: a miss, a glancing blow, a split lip, a broken
   tooth, a fall. Effects are recorded as injuries with real consequences (pain,
   reduced work, healing time). An action the engine can't simulate yet is
   recorded as attempted, with no invented effect.
6. **Write the scene.** Narration combines the player's own words with what
   actually happened, including interruptions, failures and other characters'
   responses. If the punch is caught, the scene says so. The player's quoted speech
   is kept as written, because saying something always happens, even if nobody
   listens.
7. **Consequences persist.** Witnesses remember. Affinities change. The person
   struck may fight back, flee, call for the steward or bear a grudge, according
   to their traits and relationships.

Split of work:

- **Engine (Fulcrum):** the action grammar, verb resolvers, NPC responses and the
  rule-based parser.
- **Web app (Emergent):** the AI interpreter call, the clarifying-question interface
  and scene narration, all against the engine's interpretation API.

---

## Build order

| Phase | What | Who |
| --- | --- | --- |
| 1 | Material model: units, food energy, recipes, tools, gathering and farming data with validation | Engine |
| 2 | People model: families, affinities, traits, jobs, routines, hourly NPC decisions | Engine |
| 3 | Rise rebuilt on both: Greywater Reach as a hamlet of about 15 people in 4 households; sowing and harvest; herders on the path; Mira, Elin and Rowan living their own days | Engine |
| 4 | Free text: action grammar, attempt and intention split, reactions and interruption, contested resolution, injuries, rule-based parser, interpretation API | Engine |
| 5 | AI interpreter, clarifying questions and scene narration | Emergent |

Existing games keep their current rules. The new model arrives as a new Rise
model version, so old saves never change meaning.

---

## Built so far (1 December 2026)

### Phase 1: material model

- `data/materials.json` holds every quantity above. `runtime/materials.py`
  validates it and does the arithmetic: meals planned in exact grams by need,
  hunger status, recipes with exactly what's missing, gathering and crops at play
  scale, and readable amounts.
- `runtime/chance.py`: the replayable weighted draw for contests (not used yet).
- Barter values (`value_in_barley`) and the travelling trader are also in the data.

### Phase 2: people model

`runtime/people.py`, with the cast in `data/greywater_cast.json` and occupations
and routine in `data/jobs.json`.

**The cast.** Greywater Reach has 11 people in 4 households, each with an age,
need, job, five traits, two-way family links and affinities:
- Elin (steward), her son Tam (woodcutter) and her mother Ada.
- Oren (woodcutter), his wife Sela (farmer) and their children Nell (9) and Pip (4).
- Mira (forager) and her brother Jory (hurdle-maker).
- Bram (thatcher) and his wife Wenna (farmer).

**Every hour, each character:**
- sleeps 22:00 to 06:00;
- eats at 07:00 and 18:00 from the household stock, the exact grams their share of
  the day's need takes;
- works their job hours for real output, which needs the right tools (a woodcutter
  without an axe produces nothing). Hunger slows work to 75%; weakness or illness
  stops it.

**Rules (each decision is recorded with its reason):**
- **Foraging (`help-seeking-1`):** a household with under 5 days of food forages
  instead of its usual work. Wild food in each area is finite and regrows daily
  toward a cap.
- **Asking for help (`help-seeking-1`):** a household with under a day of food
  asks others, kin first, then friends (affinity 20 or more). The asker is its most
  sociable adult. The giver is the other household's most generous adult, who gives
  a day of food when they hold over 5 days and their generosity plus half the
  affinity (plus 30 for kin) reaches 60. A gift raises affinity by 10; a refusal
  lowers it by 3.
- **Fields:** each farming household works its fields in this order: harvest ripe
  crops, tend growing ones, sow empty ones. A field is sown only when seed is spare
  beyond 3 days of food. Yield follows the play scale and drops with poor tending,
  to no less than 25%. A household with no farmer turns its adults to the harvest
  when a crop is ripe.
- **The trader:** visits every 7 days. They buy timber, wattle and thatch above
  what each household keeps, at 80% of the published value, up to a finite weekly
  demand, and pay in barley. The hungriest household trades first.
- **Health:** follows the adopted starvation steps, with warnings: weak after 2
  starving days, ill after 5, a warning 2 days before death, death after 10 starving
  days while ill.

**Results:** with fields and the trader, Greywater Reach sustains itself for half
a year with food rising and falling around harvests. With neither, it starves in
about 55 days.

**Next: Phase 3.** Embed the people model in the Core as the Rise world, with the
founder household as player characters. Add the herders and Elin's daily walk;
give Rowan his own day (Mira, Oren and the others already have theirs). Turn on
the player's sowing, building with recipes, trading and help-asking.

### Generated settlements and stress testing (1 December 2026)

- `runtime/settlement_gen.py` builds seeded settlements of any size:
  - households of realistic shapes, kin across households and friendships;
  - wealth classes: poor 40%, modest 40%, comfortable 15%, wealthy 5%;
  - a job mix with its tools, stores and fields sized to need.
- `tools/stress_people.py` runs one under scenario conditions (harvest percent,
  no trader, thin stores).
- **Results:** 1,100 people live a year in about 23 s with no deaths in an
  ordinary year. Famine scenarios kill, always with warnings first.

### More decisions about people (user, 1 December 2026)

- **Who eats first (`meal-share-1`):** set by the household's adults' traits:
  children first, workers first, or equal by need.
- **Relief (`relief-1`):** a tenth of every harvest goes to a commons store, and the
  steward's relief comes from it.
- **When nobody helps (`desperate-1`):**
  - work a day for a richer household, for food;
  - leave for the market town for 14 days and return with food;
  - steal at night, caught or not by a replayable weighted draw, leaving a grudge
    and a record.
- **Credit (`credit-1`):** the trader sells grain on credit. It is repaid from
  sales or in grain; unpaid after 8 visits it goes bad and the steward is told.

### Buildings and roads (user direction, 1 December 2026)

`data/buildings.json` and `runtime/buildings.py` hold 33 buildings. Each has a real
recipe (materials, fittings such as anvils, millstones and bells, labour, tools),
a footprint, a capacity, what it provides and yearly upkeep:

| Kind | Buildings |
| --- | --- |
| Homes, by wealth | poor: hovel; modest: cottage; comfortable: longhouse with byre; wealthy: timber-framed house, stone hall |
| Workplaces | smithy, carpenter's workshop, pottery and kiln, bakehouse, brewhouse, watermill, windmill, tannery, weaving shed, barn, granary, byre, sheepfold, quarry, charcoal clamp |
| Shops | market stall, market place, chandler's shop, butcher's shop, alehouse, inn |
| Community | well, chapel, parish church (with bell), steward's house with tithe store, pound, timber footbridge, stone bridge |

There are five road tiers, each with a cost and upkeep per 100 m and a travel
speed: footpath, cart track, metalled road, paved street and causeway.

**Settlement tiers** set what each place has:

| Tier | Size | Has |
| --- | --- | --- |
| Hamlet | up to 80 people | a well and farm buildings |
| Village | up to 400 people | adds a chapel, steward's house, pound, alehouse, smithy, bakehouse, mill and others |
| Town | larger | adds a parish church, market place, inn, shops, crafts, and metalled and paved roads |

The generator lays out each settlement: a home for every household chosen by its
wealth and size, the required community buildings, and workplaces for the jobs
present.

### Next

1. **Production chains for the shop and workshop trades.** Smith, carpenter,
   miller, baker, brewer, potter, weaver, tanner, butcher, innkeeper, priest and
   chandler, each turning real inputs into real goods in their building, plus money
   or barter at shops and the market.
2. **Construction and upkeep as work.** Buildings decay without upkeep, people
   repair and build them from real materials, and roads affect travel.
3. **Phase 3:** Rise on all of this, with larger starting casts.

### Money, foods, markets and barter (user direction, 1 December 2026)

**Money in line with the setting.** `data/currencies.json` and `runtime/money.py`.
Money is a whole number of the setting's smallest coin (material `money`), so
it's conserved like any stock. Each currency has a price level (coins per 1 kg of
barley's worth), and every price follows the value table.

| Currency | Coins | Example prices |
| --- | --- | --- |
| Medieval English | £1 = 20s = 240d = 960 farthings | a quarter of barley (about 200 kg) costs 4s 2d; 1 kg of cheese 1½d; an axe about 4d |
| Roman Republic | aureus, denarius, sestertius, as, quadrans | a modius of wheat costs about 2 sestertii 1 as |
| Fantasy crowns | gold crown, silver mark, copper bit | |

Generated households start with coins by wealth class.

**Many foods.**
- Foods: wheat, rye, oats, barley, pulses, flour and bread; cabbage, onions and
  turnips; apples; cheese, butter, eggs and milk; salt pork and fresh meat; dried
  fish; honey; foraged food.
- Each has its energy, a food group and a daily spoilage rate: stored grain loses
  about 10% a year, greens 5% a day.
- Feeding is measured in energy across everything a household holds; barley is
  only the yardstick for value.
- Meals mix an equal share from each food group present, freshest first within a
  group. A day eating from only one group is recorded as monotonous, with no
  health effect yet.
- Farmers grow different crops (wheat, rye, barley, oats, pulses), and most
  households keep a vegetable garden (cabbage, onions or turnips).

**Trade.**
- **The trader:** brings grain, salt pork, dried fish and cheese to sell for money,
  and a purse to buy surplus timber, wattle and thatch at 80% of value.
  Households under 20 days of food buy from them. Credit is now in money.
- **Weekly market (villages and towns):**
  - households over 40 days of food bring their surplus;
  - the shortest of food buy first, preferring food groups they lack;
  - each seller is paid for what was taken;
  - unsold food goes home.
- **Barter (user rule):** goods and food are exchanged for an **equal value** of
  another good at the published values, never an equal quantity. 1 kg of cheese
  is worth 6 kg of barley, and 100 kg of timber is worth 6 kg of barley.
  Households short of money barter surplus timber, wattle, thatch, planks, iron,
  wood or stone, or food of a group they hold plenty of. Each swap is rounded so
  the seller is never short.

**Results:**
- A generated village of 312 people lives a year with no deaths: 524 sales, 493
  purchases, 96 barters.
- In a quarter-harvest year with no outside trader, 211 of 312 die: the village
  depends on outside supply in a bad year.

### Seeds, production, tools and upkeep (1 December 2026)

`runtime/production.py` and `data/production.json`.

- **Seeds (`seed-1`).**
  - Each household has a seed store that meals never touch.
  - At harvest, grain and pulse farmers keep back next season's seed.
  - Vegetable gardens left partly to seed give real seed: cabbage seed, onion
    sets, turnip seed.
  - Sowing takes seed from the store, then from spare crop, then buys it, from
    neighbours or the trader.
  - A starving household with no help eats its seed corn as a last resort. It is
    recorded, and the next sowing is lost.
- **Production chains (`craft-1`).** Each trade works in its building, while it has
  inputs and its stock is below target:

  | Trade | Turns | Into |
  | --- | --- | --- |
  | Miller (watermill) | 60 kg of grain an hour | 51 kg of flour |
  | Baker (bakehouse) | flour and brushwood | bread, about 1.4 kg per kg of flour |
  | Brewer (brewhouse) | barley | malt, then ale at about 4 l per kg of malt |
  | Collier (charcoal clamp) | wood | charcoal, about 5:1 |
  | Carpenter (carpentry) | timber | planks and offcut wood |
  | Quarryman and mason (quarry) | the quarry | stone, then dressed stone |
  | Smith (smithy) | iron, wood and charcoal (4 kg per kg of iron), 3 hours per kg of iron | the tools that are wanted |

  Tradespeople fetch fuel themselves when short. The generator staffs each
  workshop in a settlement's layout and gives it starting inputs.
- **Supply (`supply-1`).**
  - Producers and households buy what they lack from whoever has it spare, for
    money at published prices. A household keeps 30 days of food, and a producer
    keeps working stock, before anything counts as spare.
  - The trader also brings iron, tools and seed.
- **Tools (`tools-1`).**
  - Tools wear out after their working hours: an axe after 600 hours, a sickle
    after 400.
  - The household then buys a replacement from the smith, a neighbour or the
    trader. Worn-out tools raise demand at the smithy.
- **Upkeep (`upkeep-1`).**
  - Homes lose about all their condition in a year without upkeep.
  - Below 70%, the household repairs with its yearly upkeep materials and labour,
    in proportion to the condition restored. It buys materials it lacks, or digs,
    cuts and fells them itself, paying in labour time.
  - Below 40%, food spoils twice as fast. Below 15%, the home is ruinous.

**Results:**
- A 312-person village has a year of no deaths: 1.1 t of flour, 670 kg of bread,
  30 tools made, 114 worn out and 183 repairs. Homes average about 70% condition.
- In a famine year with no outside trade, 14 households eat their seed corn.
- The 1,210-person town runs a year in about 41 s.

**Known gaps:**
- No livestock yet, so no wool, hides, meat, milk, cheese or eggs are produced,
  and weavers, tanners and butchers have no inputs.
- Community buildings decay but nobody maintains them; that should be the
  steward's job, paid from the commons store.
- Kin and neighbours don't yet help households with no able adult repair their
  homes.
- Prices are fixed and don't move with scarcity.
- Each workshop has one tradesperson.

### Livestock, roles, growth and community institutions (1 December 2026)

**Livestock (`livestock-1`)** in `runtime/animals.py` and `data/animals.json`.
- Seven kinds: cattle, oxen, sheep, goats, pigs, hens and horses.
- Animals are counted stock, with a birth time for each so ages are known.
- **Feeding:** grazing on the common pasture in season (m² per head) or hay in
  winter. Pigs eat woodland forage, then household scraps, roots or grain. Hens
  and horses also eat grain.
- **Products, while fed and cared for:** milk after births, eggs, and wool on
  shearing day.
- **Breeding, ageing and death:** animals breed at species rates and die of old
  age, or after 10 underfed days.
- **Herders** tend the herds and make hay. Any household with grazing animals makes
  hay in summer when its field work is done.
- **Slaughter:** in autumn, households cull above their herd target, and small
  stock monthly. Slaughter gives meat, hides and tallow. A hungry household may
  kill an animal to eat.
- **New trades for the products:** dairy (milk and salt into cheese and butter),
  butcher (salting meat), tanner (hides and bark into leather), and spinner and
  weaver (wool into yarn, then cloth).

**More buildings and roles.**
- Twelve new buildings: handyman's yard, dairy, henhouse, pigsty, stable,
  shepherd's hut, healer's cottage, moot hall, schoolroom, almshouse, watch house
  and warehouse.
- New jobs, including the handyman, healer, schoolteacher and constable.
- **The handyman (`handyman-1`):**
  - repairs other households' homes at twice a household's pace, paid a skilled
    day wage plus materials (wages: labourer 6 kg and skilled 12 kg of barley's
    worth a day, about 1½d and 3d);
  - is hired by households with no able adult, or comfortably-off households with
    money, and by the council for community buildings;
  - works on community building projects when there are no repairs, paid from the
    treasury.

**Growth (`life-1`)** in `runtime/demography.py`. Uncertain events use the
replayable chance draw.
- **Births:** about 28% a year for a married woman aged 18 to 42.
- **Deaths by age:** about a quarter of children die before 5; adults about 1% a
  year, rising steeply in old age.
- **Coming of age:** at 13, children take up a parent's trade or farming; at 65,
  people become elders.
- **Marriage:** monthly, fondness raises the odds. A couple forms a new household
  with wedding portions of food, money and tools. They clear a field beside the
  family's, with seed from the family's store, and move into a vacant home or lodge
  with family while they build one.
- **When nobody is left:** a household's goods and animals pass to kin, and its home
  falls vacant.
- **Result:** a village of 312 is 317 three years later (about 0.5% a year).

**Construction (`build-1`)** in `runtime/construction.py`.
- Projects for new homes and community buildings use the catalogue's recipes.
- Materials come into a project account from the owner's stores, by purchase, or
  by gathering. Tools can be borrowed from kin.
- Labour accumulates from the owners, from neighbours the council asks to help (a
  day a week), and from paid handymen on community work.
- A finished building joins the layout.

**Institutions (`council-1`)** in `runtime/governance.py`.
- **Offices by size:**

  | Settlement | Leader | Council |
  | --- | --- | --- |
  | Hamlet | headman | none |
  | Village | village chief | 3 |
  | Town | mayor | 5, plus one seat per 500 people above 400, at most 12 |

- **Choosing:** heads of households choose by standing (others' fondness, age,
  pride, caution, wealth). They choose yearly, when the settlement changes tier,
  and when a seat falls empty. A newly founded office is announced.
- **Monthly meetings:** each councillor proposes from what they see and their
  character:
  - repair the worst community building;
  - build what the settlement's tier lacks (a moot hall if pride runs high);
  - help families build homes;
  - raise or lower the tithe.

  The leader approves up to two, ranked by support and their own traits, as far
  as the treasury can pay. Every meeting is minuted: proposals, who supported
  them, and the decision.
- **The treasury:** takes a twentieth of market sales and fines from caught
  thieves, and sells the commons store's surplus over 60 days at market.
