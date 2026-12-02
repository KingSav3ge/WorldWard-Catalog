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

### Decimals and precision (C1.1, 1 December 2026)

Built on the engine branch; the finer-precision choice below is open for the user.

- **Declared precision.** Every material in `data/materials.json` declares its
  `precision`, the smallest amount the engine tracks. Stock is still a whole number
  of that amount, so conservation stays exact. Today every material keeps the
  precision it already had: grams for masses, millilitres for liquids, pieces for
  tools, animals and coins. The validator rejects a material without one, or with
  one that doesn't suit its kind.
- **Decimals everywhere.** Amounts are shown as exact decimals of a display unit,
  never rounded: 715 g is "0.715 kg", 500 ml is "0.5 l", 2,500,001 g is
  "2.500001 t". Views (`runtime/goods.py`) give each amount as base units, decimal
  text and unit, so the apps never do their own arithmetic.
- **Wear as fractions.** The wear on the tool in use, already tracked in seconds
  of use, is shown as a fraction of a whole item: two sickles with the one in use
  38% worn show as "1.62 pieces". A tool still breaks only when its working life
  is used up, and then one whole piece leaves stock, exactly as before. Building
  condition is shown the same way (0 to 1). Animals stay whole; they have no
  condition yet.
- **No change to the simulation.** Nothing here alters what people do or how much
  they eat; only how amounts are recorded and shown.

**Numbers set by Claude, for the user to review:** wear and condition shown to four
decimals (0.01%), cut down rather than rounded up.

**Precision underneath (user, 1 December 2026):** measurements are not fixed; they
can be taken from or added to in any quantity. The engine keeps grams, millilitres
and pieces underneath; a typed amount in any unit is turned into the nearest whole
base unit, and the difference is reported. `mg` stays declared but unused.

### Player-local measurement (user, 1 December 2026)

WorldWard shows amounts in each player's own measurement system, and players can
change in their settings which unit is used for what, and what each unit is called,
including mixtures like the Canadian kilometres, feet, inches and pounds.
Built in `runtime/measures.py` with unit definitions and presets in
`data/measures.json`. Display and entry only: stock and outcomes are unchanged.

- **Units:** metric (mg to t, ml and l, mm to km, m², ha, km²), US customary,
  British imperial (stone, imperial pints and gallons, bushels), teaspoons,
  tablespoons and the 250 ml metric cup, dozens, acres and square feet. Every
  conversion uses the exact legal definition (1 lb = 453.59237 g, 1 in = 25.4 mm).
- **Player settings** (every part optional, kept by the app per player):
  - a **preset**: metric (default), Canadian everyday mix, US customary, British imperial;
  - the **units for each kind** of measure (mass, volume, count, length, area),
    several at once ("5 lb 3 oz", "5 ft 10 in"), and **size bands** (feet and inches
    under a kilometre, kilometres above);
  - **names** for any unit ("lbs" for lb, "klick" for km);
  - **custom units** of their own ("sack" = 50 kg);
  - **decimals** shown for conversions that aren't exact (default 2), and symbols
    ("5 lb") or names ("5 pounds").
- **Exactness:** an amount that converts exactly is shown exactly ("0.715 kg");
  one that doesn't (grams into pounds) is rounded for display only.
- **Entry:** players can type amounts in any unit of the right kind, by symbol,
  name, their own name or a custom unit; a bare number is read in their first unit.

**Presets set by Claude, for the user to review:**

| Preset | Weight | Liquids | Length | Area |
| --- | --- | --- | --- | --- |
| Metric (default) | kg, t from 1,000 kg | l | m, km from 1 km | m², ha from 1 ha |
| Canadian mix | lb and oz | ml, l from 1 l | ft and in, km from 1 km | acres |
| US customary | lb and oz, short tons from 2,000 lb | qt and fl oz, gal from 1 gal | ft and in, mi from 1 mi | sq ft, acres from 1 acre |
| British imperial | lb and oz, st and lb from 1 st, long tons | pints, gallons from 1 gal | yd and ft, mi from 1 mi | acres |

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

### The labour market and a living margin (needs C3.2 and C3.13, 1 December 2026)

**Fix: herders now eat.** Herders work 06:00 to 18:00 and were missing both
mealtimes, which caused every hungry day in the stress runs (about 4,200
person-days a year in a 120-household town). Everyone in the settlement now comes
home to eat. In famine runs the first deaths moved from day 199 to day 220.

**Decisions (user, 1 December 2026):**

- **Hiring: day labour plus servants** (option B of three).
- **Wages are paid in the setting's money, never food,** unless the agreement for
  a day's task was itself for food or other goods (the existing work-for-food rule,
  `desperate-1`). **Servants are fed by their masters.**
- **Wages: 6 kg of barley's worth a day, 8 kg at harvest,** and servants get their
  meals plus 1.5 kg a day (option B of three).
- **Those who cannot work** are provided for by kin, with a supplement from the
  steward's stores. If that is not enough, they may go to an almshouse, if one has
  room.

**Profile `labour-1`** (opt-in: `rules.labour = "labour-1"`; without it nothing
changes). Code in `runtime/labour.py`, numbers in `data/labour.json`.

- **The hiring call**, each morning at 06:00. Adults whose own work stood idle for
  3 or more hours the day before offer a day's work, those from households with
  under 20 days of food first. Households already foraging because they are short
  keep foraging for themselves. Officers, children and elders never seek work.
- **Who hires:** a household whose outstanding work (ripe crops to bring in,
  tending due so far, sowing with seed in hand, and its own building projects)
  would take its own farmers more than 3 days. It takes up to 4 labourers a day,
  only while it holds the cash to pay them. Labourers work 08:00 to 16:00 in the
  employer's fields and projects with the employer's tools, and go home when the
  work runs out.
- **Wages:** 6 kg of barley's worth a day, 8 kg at harvest, paid at day's end in
  money, pro rata for the hours worked. Fractions of a coin carry over to the next
  payment. Wages not covered stay owed.
- **Servants:** each comfortable household keeps 1 and each wealthy household 2,
  taken monthly from unmarried adults of poor households that keep at least one
  other able adult at home. A servant eats at the master's table and works the
  master's fields and projects, or gathers for the household. Wages are 1.5 kg of
  barley's worth a day, paid in money every 91 days. A servant who cannot be paid
  is let go.
- **Care,** weekly, for households with no adult able to work and under 12 days
  of food. Kin give what they can while keeping 20 days of their own. The steward's
  commons store tops up the rest to 12 days, giving food that keeps. If they still
  hold under 5 days and an almshouse has room (12 places), they move in, and the
  treasury buys their food at published prices from households with over 40 days.

**Numbers Claude set, for review:** 3 idle hours, 20 days, 3 days of outstanding work, 4 labourers, the
servant quota, wage and quarter day, unmarried servants from households that keep
another worker, 12 days of care, 5 days for the almshouse, and the treasury
paying for the almshouse.

**Results** (one year, ordinary harvest, compared with the same settlement without
the profile; all runs conserve every stock):

| Settlement | Poor households: days under 5 days of food | Households over 10% of days short | Bad debts | Poor households' money at year end (median) |
| --- | --- | --- | --- | --- |
| Hamlet, 20 households | 26.6% → 13.0% | 7 → 3 of 20 | 4 → 2 | 0 → 8 farthings |
| Village, 64 households | 21.2% → 6.5% | 10 → 5 of 64 | 9 → 3 | 0 → 13 farthings |
| Town, 124 households | 17.5% → 2.7% | 24 → 7 of 124 | 23 → 4 | 0 → 320 farthings |
| Town, 266 households | 9.6% → 2.2% | 29 → 9 of 266 | 23 → 5 | 0 → 233 farthings |
| Town, 313 households | 10.1% → 1.8% | 35 → 11 of 313 | 31 → 10 | 0 → 343 farthings |

- In a year at 70% harvest (124 households), poor households' short days fall from
  34.9% to 13.4% and bad debts from 63 to 29, but 15 people become weak from hunger
  (none without the profile).
- In a 40% famine the results are mixed across four seeds: two are better, two
  worse. On seed 7 there are 18 deaths instead of 13, and 150 people become weak
  instead of 13. The extra hunger falls mostly on modest households whose adults
  have already gone weak. This is open for investigation.
- Not yet met: the provisional target of no household short on more than 10% of
  days. 7 of 124 households still are, mostly elders and large poor families.
  Elders' homes that fall into disrepair spoil food twice as fast, and nobody
  repairs them yet.
- Day labour moves about 39,000 kg of barley's worth in wages a year in the
  124-household town. The wealthy still keep most of their cash.
- A year takes about 15% longer to simulate with the profile.

**Direction (user, 1 December 2026):** settlements have good and bad periods, and
going hungry from time to time was not uncommon. Hunger in bad years is acceptable.
Relationships should shape who gets through: people who like their neighbours give
to them. The target for C3.13 is therefore a margin in ordinary years, not the
absence of hunger in bad ones.

### Stats, skills and traits (`abilities-1`, built 1 December 2026, PROVISIONAL)

Needs C2.1 to C2.3. Built in `runtime/abilities.py` with every number in
`data/abilities.json`. **Nothing here is adopted yet.** The stat list is user
decision U1: on 1 December 2026 the user chose to wait for ChatGPT's stat options
(G3.3), so the eight stats below are placeholders. Every other figure was set by
Claude to make the system work and is for the user to review; training figures
should later come from ChatGPT's research (G1.19).

- **Stats (placeholder list, 0 to 100):** strength, endurance, agility,
  dexterity, health, wits, perception and presence.
  - Each person has an adult *potential*: a mean of 50 with a spread of about 12,
    a strength offset of +6 for men and -6 for women (Claude's figure), and half
    of it inherited from the parents.
  - Current stats follow an age curve: about 35% of potential at 5, 70% at 13,
    full from 20, then slow decline (physical stats from 35, fine handwork from
    50, the mind from 60).
  - Heavy work raises strength and endurance by 6. Crafts raise dexterity by 6.
    Hunger (3 or more hungry days in a week) lowers strength, endurance and health
    by 5, starvation by 15, and illness lowers health by 20.
  - Stats move one point at a time toward that target, checked weekly: gaining
    a point takes 14 days, losing one takes 10 days (5 when hungry, 2 when
    starving).
- **Skills (22, 0 to 100):** farming, herding, foraging, woodcraft, thatching,
  milling, baking, brewing, carpentry, smithing, masonry, dairying, butchery,
  tanning, weaving, building, healing, letters, trading, persuasion, brawling
  and stealth. Each names its governing stats and the work it is used for.
  - **Output:** work gives `100% + 0.6% per skill point above 65 + 0.2% per
    point of governing stats above 50`, kept between 50% and 150%. A beginner
    with average stats works at about 61%, a master at about 121%. The reference
    of 65 is set so that the average generated worker in their own trade works at
    100%, as before (measured: 101% on two 120-household villages). Gathering
    output, farm labour, hay, herding care, building labour, repairs, crafts
    (with inputs used in proportion) and smithing time all follow it.
  - **Learning:** the next point costs `48 hours x 1.045^skill` of practice. At
    about 1,500 working hours a year, that is about 20 after a year, 35 after
    three, 50 after about six and the high 70s after twenty or more.
    Practice counts at 70% plus 0.6% per point of wits, adjusted by curiosity,
    patience and ambition.
  - **Disuse:** after 90 days unused, a skill loses a point every 60 days, down
    to 60% of its best.
  - **Children:** from 8 to 15, children practise 2 hours a day at the trade of
    the household's most skilled working adult; a better teacher teaches faster.
    From 6 to 12, where a teacher lives and is well, they also learn letters for
    2 hours a day. This gives the teacher a real effect (part of C2.13).
  - **Starting casts:** everyone from 8 has some farming and foraging, and each
    adult has their trade's skill from years of work since 14.
  - **Authored values:** stats, skills or traits written in a cast are kept, and
    only missing ones are filled in.
- **Traits (13, 0 to 100):** generosity, diligence, caution, sociability and
  pride, plus courage, honesty, temper, ambition, piety, loyalty, curiosity and
  patience.
  - Children take half from the average of their parents (with noise) and half
    from chance.
  - At 13, each trait moves 20% of the way toward the household's grown-ups
    (upbringing).
  - **Used now:**
    - Only people with honesty under 45 steal.
    - Loyalty adds or removes up to 10 points of willingness to help kin and
      friends.
    - Curiosity, patience and ambition speed learning.
    - Stealth lowers the odds of a thief being caught, and the sharpest watcher's
      perception raises them (15 hundredths of a percent per point).
  - **Waiting for later work:** courage and temper wait for contests (C5.1),
    piety for faith (C2.12), and ambition's goals for C2.10.
- **Starting values** use replayable draws keyed to the cast, so the same cast
  always gives the same people.
- **For the app:** `abilities.describe(world, person)` gives labelled stats,
  skills with bands (novice to master) and traits for the household and people
  views (E1.1, E1.2). `abilities.carry_limit_g(person)` scales the carry limit
  by strength and endurance, ready for transport (C3.6).

**What the simulation shows (stress runs, 120 households, one year, seed 7 and
seed 5).** These were compared with the same runs before abilities-1:

- Deaths, final health and population were unchanged.
- The number of households under 5 days of food at year end rose from 21 to 22
  (seed 7) and from 12 to 15 (seed 5).
- Food given between households rose by about 10%.
- In a half-harvest year (seed 7) the households under 5 days fell from 103
  to 93.
- Run time rose by about 10 to 30% (15.5 to 20.1 s for seed 7). The new rules
  take about a fifth of the hourly loop.
- Thefts drop. In a 30-household famine with half stores there were 7 thefts
  before abilities-1 and none after, because of the honesty limit. Theft still
  happens in the 40-household famine test.
- Non-farming households harvest more slowly (about 85% of a farmer's pace), so
  two Greywater test timings moved from 12 to 14 days.
- The 30-household famine test was on a knife-edge: it had 2 deaths before
  abilities-1 and none after. It now uses half stores, where the rules give 26
  deaths before abilities-1 and 28 after.

### Small saves and community work (1 December 2026)

**Bounded logs (`logs-1`)** in `runtime/logs.py` and `data/logs.json`. An
engineering setting, not a game rule; the numbers are Claude's, for the user to
review.
- Transfers, decisions, notices and crimes are kept in full for the last **7 days**.
- Older entries fold into **monthly summaries** (30-day months): transfers by reason
  and material (total quantity and count), decisions and other notices by kind,
  crimes by kind and whether the thief was caught.
- Births, deaths, marriages, new offices, defaults and crimes are kept in full for
  good in a **chronicle**.
- The stock ledger, lifetime decision counts and every person's state are
  unchanged. Totals for any reason over the whole run stay available.
- **Result:** a year of a 120-household village saves at about **1 MB instead of
  15.6 MB**; three years about 1.5 MB; a year of a 1,258-person town about 2.4 MB.

**Community work: a monthly work day and paid labourers (`workday-1`,
`labour-hire-1`)** in `runtime/community.py` and `data/production.json`
(`community_work`). **Adopted by the user, 1 December 2026** (monthly work day plus
paid labourers). The day of the month, the hours, the food threshold, the hiring
limit and the 50% line below are Claude's numbers, for the user to review.
- **The work day:** on day 20 of each 30 (five days after the council meets) the
  leader calls a work day if a community building is below 70% or a community
  project is open. Each household holding at least 5 days of food sends its most
  diligent able adult, unpaid, from 8 to 16. People building their own home are
  excused.
- **Paid labourers:** on other days, while a community project is open or a
  community building has fallen below 50%, and the treasury can pay, the leader
  hires up to 4 able adults from households with under 20 days of food (or poor
  households). The treasury pays each in money, never food (user rule, 1 December
  2026: wages are in the currency unless a task was agreed for goods): a
  labourer's day wage, the published value of 6 kg of barley (1½d in the medieval
  English setting), for the hours worked, at the end of the working day. The
  monthly work day is unpaid. If the work is done,
  they go back to their own work and are paid only for the hours worked.
- **The work:** the repair already under way, then the worst community building
  below 70%, then open community projects. A repair spends the building's yearly
  upkeep materials and labour in proportion to the condition restored, like a home
  repair: the treasury buys what it lacks, and the worker gathers what can be
  gathered (paid in labour time). A building the handyman was queued for but hasn't
  begun can be taken over.
- If no one can supply a material, the building can't be repaired; the leader
  records why and tries again a month later.

**Lime, gravel and lead (`local-supply-1`). User decision, 1 December 2026:**
local work for lime and gravel, the trader for lead. The figures are Claude's, for
the user and research (G1.4, G1.6) to review.
- **Gravel** is dug like stone or earth, with a spade: about 250 kg an hour.
- **Lime** is burned in a kiln from gathered stone and brushwood: about 1.8 kg of
  stone and 1 kg of brushwood per kg of lime, plus 3 minutes of kiln work per kg.
  Whoever needs lime gathers the inputs and burns it, paying in labour time.
- **Lead** comes only from outside: the trader brings 5 kg a visit (more for larger
  places), and while the trader is there the treasury buys what community repairs
  need, as far as it can pay.

**Results (stress runs, seed 7, with all of the above):**
- 120 households, 1 year: all 33 community buildings kept up, averaging 71% at the
  end of the year (before: 31 of 33 fell to 1%).
- 120 households, 3 years: average 72%, none below 50%. Before this change the
  3-year run crashed (see Fixed).
- 1,258-person town, 1 year: 52 community buildings averaging 71%, none below 50%;
  its council's dairy and pigsty were built.
- 15-household hamlet, 2 years: 7 community buildings averaging 76%.
- Projects: before, four council projects stalled all year. Now approved projects
  finish, but in the 120-household village the council started none this year:
  it deferred them because the treasury couldn't pay.
- Food: an ordinary year has 13 deaths before and after. A famine year (half
  harvest, no trader) has 309 deaths against 299 before, about 3% more; the work
  day and lime burning take some labour from food. In a harder famine (no
  harvest, 30 households) the first deaths now come between day 240 and 280
  rather than before day 200.
- A 1,258-person town runs a year in about 60 to 67 s.

**Fixed:** at the weekly market, a purchase too small to count as food (a gram of
milk) wasn't credited to its seller, so the stall's books drifted by a gram and a
later market crashed. This crashed every three-year run of the 120-household
village.

**Known gaps:**
- The treasury is small: market tolls and fines only. Council building projects
  are often deferred for want of money.
- Community buildings still have no effect when run down.
- The work day doesn't yet weigh food against upkeep in a famine beyond the 5-day
  rule.
### Cooked meals (`cook-split-1`, user, 1 December 2026)

`runtime/cooking.py` and `data/cooking.json`. Asked for by the user: food parts were
tracked, but not meals put together.

**Adopted rule (user, 1 December 2026):** staples must be cooked, with a split.
- Grain, flour, and peas and beans can be soaked in water with no fuel as a basic
  dish ("soaked grain, cold porridge"). Eaten that way they give **half** their
  energy.
- Raw meat, salt pork, dried fish and eggs give **nothing** uncooked.
- Bread, cheese, butter, apples, honey, milk, ale, vegetables and foraged food
  are eaten as they are.

The user first chose "staples must be cooked" (kept as profile `cook-required-1`),
then asked for the split above (`cook-split-1`). The other profiles,
`cook-half-1` (every staple at half value raw) and `cook-variety-1` (energy
unchanged), are kept for comparison. Worlds and saves built without a profile keep
**`raw-1`**, the old rule, and behave exactly as before.
A world opts in through its cast's rules (`"rules": {"cooking": "cook-split-1"}`),
or `tools/stress_people.py --cooking cook-split-1`.

**Hearth meals.** At each mealtime, if the household has fuel and someone able to
cook is at home, the staples the meal uses, and any vegetables, go into one pot.
The dish is named by what is in it:

| Dish | When the pot holds | Water per kg of staples |
| --- | --- | --- |
| Stew | meat, salt pork or fish | 1 l |
| Pottage | grain or pulses with vegetables | 2 l |
| Pease pottage | peas or beans | 2 l |
| Porridge | oats, barley, wheat or rye | 3 l |
| Oatcakes and flatbread | flour | 0.5 l |
| Cooked eggs | eggs | none |

- The ingredients are used in exact grams. Water is drawn from the well. The dish
  is made and eaten at once, so nothing is left over to spoil.
- Each cooked meal takes **1.5 kg of brushwood** and **one person's hour**:
  - someone at home who isn't at work that hour cooks if there is one, oldest
    first, aged 10 or over;
  - otherwise a worker loses that working hour.
- A household with fuel for fewer than **4 meals** sends someone to gather
  brushwood for an hour (20 kg) that morning.
- Under a cooking profile, a household that starts with no fuel gets a woodpile
  worth **10 meals**.

**Baked goods.** The baker bakes them in the bakehouse in batches of four, after
the bread is at its target, and sells them:

| Good | Per piece | Makes | Keeps |
| --- | --- | --- | --- |
| Meat pie | 1 kg flour, 300 g butter, 1 kg meat, 200 g onions | 2.5 kg | 4 days |
| Apple pie | 1 kg flour, 300 g butter, 1.2 kg apples, 100 g honey | 2.6 kg | 4 days |
| Honey cake | 1 kg flour, 300 g butter, 400 g eggs, 300 g honey | 2 kg | 10 days |

Comfortable and wealthy households buy 250 g of pie or cake per person each week.
Everyone else will on feast days once the calendar (C1.7) exists.

**Numbers set by Claude, for the user to review:** all the recipes, waters, fuel
per meal, the cook's hour, the minimum age of 10, the 4-meal fuel threshold, the
10-meal starting woodpile, the pies' and cakes' energy, keeping time and value,
and the weekly treat.

**Results (one year each):**
- Village of 124 households (502 people), ordinary year: the same 13 deaths as
  without cooking. About 300 t of cooked food: mostly pottage (133 t) and porridge
  (105 t), then pease pottage (31 t), stew (21 t) and flatbread (7 t). Only 11 of
  about 90,000 household meals were soaked grain, eaten with no fuel or no cook.
- Town of 318 households (1,258 people): the same 32 deaths as without cooking,
  and 353 soaked-grain meals.
- `raw-1` gives exactly the same results as before this change.
- Famine (half harvest, no trader, 502 people): 299 deaths without cooking, 300
  with staples-must-be-cooked and 303 with the split. Soaked grain takes twice the
  grain for the same food, so a starving household that can't cook burns through
  its store faster.
- **No pies or cakes are made.** The generated settlements produce no butter,
  honey or apples, and the village baker has no money to buy ingredients. Pies and
  cakes need orchards, beekeeping or dairying, or the trader to bring them, and a
  baker who can afford ingredients (the labour market, C3.2).
- Cooking slows a year's run by about 15%.
