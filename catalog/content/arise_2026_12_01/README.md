# WorldWard Arise — Catalog writing delivery

1 December 2026 · Editorial review requested.

WorldWard is developed by T!DEMARCH Studios and powered by Fulcrum Engine. This Catalog-only branch starts from main **4dc972459cbbe4a0ff3ac0ff8f83e271c7065fe9**, **3.5.8 Pre-Alpha**, refetched before editing. It does not select a joined release.

## What is written

| Assignment | Delivery | Status |
| --- | --- | --- |
| SS-06 The Initiation | [26 player passages, complete invitation routes and separate author notes](../short_stories/SS-06-the-initiation-v1/README.md) | Launch-target editorial first draft. Fictional Rookhaven and cast. Joining, refusal, departure, withdrawal and deferral all have follow-through. |
| CC-06 Midnight in Meridian | [Bellwether Steps: 20 scenes, six recurring adults and five everyday places](../curated/CC-06-bellwether-steps-v1/README.md) | Launch-target neighborhood draft. Connected paid work, shared space, family and friendship stories. |
| SS-17 Pressure Falling | [17 continuation passages: investigation, consequences and endings](../short_stories/SS-17-pressure-falling-v2/README.md) | Future title. The existing three-perspective opening is preserved unchanged. |
| SCP Foundation collection | [31 continuation passages for all eighteen role starts](../../design/campaign_drafts/scp_foundation_v1/CONTINUATION_V2.md) | Three separate drafts. Existing openings, menus, roster, source guide and license preserved. |
| Reusable responses | [Optional depot v2: 104 additional variants](../../responses/depot_v2/README.md) | Preserved from PR #3, explicitly loadable for review; depot v1 remains default. |

Ian's 1 December handoff gives 23 launch targets, 20 future titles and 3 separate SCP drafts. The Hunted, Pressure Falling and The Greywater Chronicles remain future titles for this work. This index uses those assignment priorities; it does not reproduce the recruitment document.

## Source reconciliation

Pressure Falling v1 and the optional depot v2 data/README were copied byte for byte from [draft PR #3](https://github.com/KingSav3ge/WorldWard-Catalog/pull/3), exact head **772bf8d0fe4cf5766b1d6361fea54f79f3061f26**. The ten original SCP draft files were copied byte for byte from [draft PR #4](https://github.com/KingSav3ge/WorldWard-Catalog/pull/4), exact head **5a426e4f01761319a537abea8d76fde2c9e2470b**.

Only the directory prefix changes from IRGS_Catalog/ to catalog/. The old branches retain their original files. Their stale release manifests, portfolio copies and development prose were not overlaid onto current main. The response validator's small optional-library identity addition and verifier check were carried forward; the existing synthetic test was adapted to the catalog/ path. Its malformed negative fixture was corrected to retain the required receipt slot, so it reaches the exact-result anchor guard it is intended to test. No original depot text, exact-result anchor, compatibility fixture, imported record, archive or canon was rewritten.

SCP attribution and CC BY-SA 3.0 remain attached to the derivative campaign files. Unrelated original stories have no new SCP license notice applied.

## How to review

Read each scenes file as selectable passages, with its author file separately. Only a passage whose observations, speech, NPC decisions and Core outcomes actually occurred can appear to the player. The prose supplies no effects. Players choose their own intentions. NPC testimony is not omniscient narration. Exact Core results remain unchanged.

Each author file lists missing Engine/App support beside the affected passage. These scenes do not add a start profile, branch selector, physical model, paid entitlement or runtime release approval. No live AI-assisted play session, joined App integration or native campaign playtest is claimed.

## What remains

Editorial revision of these drafts; active preview reconciliation with Ian's current slate; selected starts and scoped passage selection; committed NPC decisions, agreements, resources, movement and consequences; App review, visible attribution, creation and restoration checks. The archive's SS-06 historical-setting metadata also predates this explicitly fictional draft and needs a versioned active-preview revision before adoption.

The next new writing candidates are Winter at Blackwater's first household winter and The Jovian Corridor's one-station/route slice. Historical specialist review, Blackout Shift's local/clinical review and Kira canon review remain with their appropriate editors. Recruitment terms are unchanged.

## Verification record

See [CHECKS.md](CHECKS.md) for checks actually run against this delivery. Passing integrity/schema checks does not certify story quality, runtime truth or a playable campaign. The exact published Catalog commit is reported with the draft PR, without creating a self-referential commit field in this file.
