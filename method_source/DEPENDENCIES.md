# Dependencies and resource preparation

L1 needs Python3.10+ standard library. The prior L2 replay used installed NumPy1.26.4 with one BLAS thread; historical NumPy was2.2.5. No installation or new model execution occurred during closeout.

The historical encoder records Python3.10.20, NumPy2.2.5, torch2.7.1+cu118, transformers4.41.2, sentence-transformers5.4.1 and tokenizers0.19.1, CPU float32/four threads. Those records alone do not recover local encoder patches or an immutable upstream model version.

Actual v2.3 direct/recovery closure includes controlled, pipeline, execute_stage3_v23, execute_stage3_v22, network_v23 and report_stage3_v23. report_stage3_v22 serves full legacy v22.run; execute_stage3 is additionally referenced by earlier freeze manifests. Freeze-file closure is larger than import closure and includes original state/tests/protocols; do not delete these checks. Upstream A template and private resources are not bundled.

L1: two saved-rank metric checkers passed. L2: all24 original embedding sets replayed internally;4008 correct-target ranks and Top1 matched, and per-run metric differences were zero. The maximum absolute difference7.152557373046875e-7 is ONLY for correct-target scores, not every similarity entry. Real embeddings/order inputs are unshared; external L2 remains PARTIAL and L3/L4 UNAVAILABLE. Previous validation records are retained; this closeout did not rerun retrieval. This source tree differs from baseline commit b6ccb9cedf4f0d0ecdef442ef632e647c1a40ba0; see the current file manifest.

Sources/restrictions: see ../docs/THIRD_PARTY_RESOURCES.md. Official model/data URLs are acquisition starting points, not verified exact reconstruction instructions for missing historical bindings.
