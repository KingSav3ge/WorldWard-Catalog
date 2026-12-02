# Cloud continuation of WorldWard Arise

This continues the regions-first research draft at Catalog commit
`5dbff5502b9844170bf8e7e1835590d5dbf9a22f`, on a branch based on current
Catalog main `aa0f1a4345cf5cfe2c3581402f2c078f2b8f763f`. The original
[Windows validation](VALIDATION.md) remains its dated execution record.
Fresh Cloud results belong to the exact tested commit and external run report.

## Fixture reconciliation

The first Linux discovery removed all nine Windows symlink errors. With the
required historical Engine/App sources supplied, it ran 289 tests with one
setup error and 120 skips: the sustained-ordinary fixture README did not match
its manifest. No journey ran from that rejected source set.

The directory rename in `75a6c540cae702417f78536016ab087a014353b2` changed only
the verifier command in that README from `IRGS_Catalog/verify_catalog.py` to
`catalog/verify_catalog.py`. Its authored hash remained
`c5a39d68e41fb58481b4c9f84a1c8e89d031ed308ce932c7dd77448baab1cc9f`.
Restore the original README bytes, rather than replacing its historical
binding. Actor inputs, evaluator expectations, source admission, test assertions
and Engine/App pins remain unchanged. The original command in that historical
README is retained as provenance; use the current commands below.

After that repair, the direct sustained command exposed a second rename
regression: `component_dir` was imported only inside the child-host script,
leaving the parent evaluator without it. That child also started from the
selected App directory without a path to the Catalog layout helper. Import
the helper in the parent and add the verified Catalog's `tools/tests` directory
to the child's search path before its helper import. Engine/App module roots
are still checked against the admitted sources. No environment override or
test assertion is removed.

At the intermediate Cloud commit `222deb741785ad5c1a9f41467fa57c9da15b2b23`,
all 24 other historical source selections passed in fresh interpreters:
146 tests, zero skips. Their external report records full Engine/App commits,
commands, test counts and log hashes. Obtain each tested Catalog SHA from
`git rev-parse HEAD`.

## Observed Cloud results

At `4b3b057c933de7cab2c716eeeb430d42d8124e27`, after both repairs:

- Full Catalog discovery: **291 tests run; 171 passed, 120 optional skips;
  zero failures and errors**.
- Packet check: passed all 66 research records and the original scope guards.
- Catalog verifier: verified all **305 source files**.
- Direct sustained consumer: **two passed, no skips**. With `--require-g10`,
  exit **2** and `gate_status: held` correctly preserve the open G10 criteria.
- The two fake-transport grounding consumers also passed. Together with the
  24 selections above, historical runs total **148 passing test invocations
  across 25 source selections, zero skips**. The duplicate supported App and
  Engine roles are intentional; this is not 148 distinct test methods.

The separately run consumers cover all 120 test identities skipped in default
discovery. They run against their own authored historical snapshots, not the
current Engine/App release. Some are diagnostics of old limitations. These
results do not establish compatibility with the current joined product.

The final branch report must identify any later documentation-only commit
and its fresh manifest/packet/discovery results separately.

## Reproduction

Use Python 3.12+ without `-O`, with `-B`. Keep the tested Catalog checkout
clean and record its full SHA. For the historical sustained consumer, use
Engine `ecca8094a2d2cdb8a11e018a085487288b26e88d` and App
`c04ba5524ae95316c7e826fc63085a4916d7dd67`, each in its own clean checkout.
App's committed Engine pin is that Engine; its Catalog pin is
`a18cb48928da25d40d057a182c69f71ef149ce80`. This consumer explicitly overrides
that Catalog pin with the tested research branch. It is historical regression
evidence, not a compatible component set for release.

From the Catalog root:

```sh
python3 -B catalog/research/regions_first_v1/check_packet.py
python3 -B catalog/verify_catalog.py

IRGS_SUSTAINED_ENGINE_SOURCE="$engine_checkout" \
IRGS_SUSTAINED_APP_SOURCE="$app_checkout" \
IRGS_SUSTAINED_CATALOG_SOURCE="$PWD" \
IRGS_SUSTAINED_CATALOG_COMMIT="$catalog_review_sha" \
IRGS_SUSTAINED_SELECTION_MODE=historical-baseline-override \
python3 -B -m unittest discover -s tools/tests -v

python3 -B tools/tests/test_sustained_ordinary_consumers.py \
  --engine-source "$engine_checkout" --app-source "$app_checkout" \
  --catalog-commit "$catalog_review_sha" --output "$report_outside_checkout" \
  --require-g10
```

Other historical consumer groups require their own exact fixture-selected
Engine/App commits. Run each in a fresh interpreter to avoid importing modules
from another snapshot. Report skips separately. A successful historical
diagnostic may assert an old App limitation; it does not qualify that feature.
The strict sustained command returns 2 when its bounded journeys pass while
G10 remains held; an execution failure returns 1.

## Scope

This work verifies Catalog research and existing synthetic regressions. It
does not implement or run an empty region, demonstrate ten-year stability,
close the eight research gaps, choose U7, or qualify Alpha. Claude retains
R1 dynamics and region runs; the Conductor retains joins and releases.
