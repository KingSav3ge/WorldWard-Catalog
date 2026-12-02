# WorldWard NPC line banks and culture notes

G2.3 contains 32 original lines in data/npc_line_bank.json. The Engine chooses whether an NPC speaks and what proposition is communicated, from that person's actual knowledge and selected rules. A presentation tag does not choose an action or change affection, consent, debt, stock or authority. Lines with placeholders require actual received values. Missing values make that line unavailable.

| Situation | Example |
| --- | --- |
| greeting | You are welcome to speak. Tell me what you need. |
| offer_received | Let us be clear about what is offered and what is owed. |
| help_request_received | I would help if I can spare it. I must reckon my own household first. |
| engine_decided_refusal | I cannot spare that today. |
| engine_decided_acceptance | Those are the terms I am willing to accept. |
| work_decision_recorded | I have work to finish before I can take on more. |
| work_discussion_received | A little care now may save the same job twice. |
| work_discussion_received | Judge the work when you have seen it. |
| received_price_available | The price is {price}. That is what I am asking. |
| received_barter_terms_available | These are the goods in the exchange: {terms}. |
| own_open_obligation | We still have the work we agreed on to settle. |
| own_obligation_settled | The work is done. I have recorded it as settled. |
| own_obligation_lapsed | I will not pretend the missed day did not matter. |
| own_repair_need_known | I need someone to look at the work before naming a price. |
| asked_about_unreceived_event | I was not there. I cannot tell you what happened. |
| received_testimony_only | That is what I was told; I did not see it myself. |

The five existing traits can inform presentation only where Claude's rules already select it. Courage, honesty, temper, ambition, piety, loyalty, curiosity and patience are described as future authoring dimensions; they are not injected into the current cast schema.

## Culture and faith content for G2.5

The following are proposed scene materials, not compulsory beliefs or new simulation effects. A historical campaign must select the relevant locality, date, faith practice and legitimate sources. Greywater is fictional; Christian observance is not silently imposed on it.

| Occasion | Authored scene material | Source boundary |
| --- | --- | --- |
| Shared harvest work | Neighbours compare the work still needed, meals promised and the share due to the recipient of a recorded obligation. | Work and dues require actual local rules; no universal feast or tax is inferred. |
| Market day | People combine buying, news and errands; the speaker distinguishes seeing an event from hearing a report. | A dated market must be selected first (S11). |
| Baptism or naming | A family may ask who will attend or stand with the child; attendance and promises remain voluntary. | Historical ceremony and kin obligations need local research. |
| Marriage | Families discuss housing, work, gifts and consent without a guaranteed match. | No universal dowry, age or automatic transfer is authored. |
| Funeral | Neighbours can offer time, food or practical help, with real sources for any transfer. | Death and inheritance must already be committed; no invented supernatural outcome. |
| Lent and Easter in a selected Latin-Christian setting | Food restrictions, preparation, services and the sequence of Holy Week can shape time and conversation. | S16 discusses monastic practice; rural household duties and exemptions require separate qualification. |
| Michaelmas accounting in an English source context | A reckoning of grain, seed, rent and work due can focus a scene. | S02 documents Michaelmas-to-Michaelmas accounts; no universal local celebration is implied. |
| A newcomer of another custom | Ask how the newcomer wishes to participate and what others actually expect. | Culture is not a fixed disposition penalty or proof of disloyalty. |

No holy-day work ban, status privilege or piety effect is enabled by these notes. They prepare source-bound content while leaving C2.12 and C4 rules to Claude and character-setting choices to Ian.
