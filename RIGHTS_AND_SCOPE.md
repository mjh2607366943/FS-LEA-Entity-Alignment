# Rights and licence scope

Jiahao Miao confirmed authorship/release authority for the specified original code and authority to publish and license the specified anonymous numerical results. Copyright notice: Copyright (c) 2026 Jiahao Miao. This release uses separate, file-specific software and data licences.

## MIT software

The MIT License in [LICENSE-MIT.txt](LICENSE-MIT.txt) applies to the following six Python paths: the four originally approved files, the explicitly approved new driver, and the historical-function excerpt retaining its MIT source grant:

- method_source/controlled_revision_20261104/scripts/controlled.py
- method_source/controlled_revision_20261104/stage3_20261105/scripts/pipeline.py
- numerical_verification/verify_saved_results.py
- numerical_verification/numerical_results/verify_rank_metrics.py
- offline_retrieval/replay_embeddings.py
- offline_retrieval/historical_rank_function.py

## CC BY 4.0 numerical data

[LICENSE-DATA-CC-BY-4.0.txt](LICENSE-DATA-CC-BY-4.0.txt) applies only to these numerical-result files, to the extent of the licensor's rights:

- numerical_verification/numerical_results/controlled_per_query_ranks_pseudonymized.csv
- numerical_verification/numerical_results/Supplemental_Data_S1.csv
- numerical_verification/numerical_results/Supplemental_Data_S2.csv
- numerical_verification/numerical_results/expected_metrics.json

Attribution: **Jiahao Miao**. Use the repository source URL, identify the version/commit reused, link the CC BY 4.0 licence, and indicate changes as required by that licence. The anonymous labels are saved evaluation derivatives; no reverse identity map is included.

## Exclusions and historical notes

No blanket MIT or CC BY grant is made for the remaining documentation, configurations, checksums or excluded resources. The licences above do not cover upstream LEA code/the external A instruction, standardized raw graphs/profiles, original entity mappings, complete requests/responses, private Base embeddings, Jina/other model code or weights, or other third-party assets. Obtain third-party resources under their own terms; calling a library API does not redistribute its implementation.

Only controlled.py and pipeline.py are supplied as method-core source. The five other identified production modules and the optional historical v22 report are not included. Their omission is unchanged. Exact final v2.3 execution, resources and historical state are not bundled, so source access is not a complete end-to-end reproduction claim.

Previous numerical documentation is preserved outside this release for audit. Current-facing notes now reflect the existing explicit code/data grants. Documentation/checksums have changed, while frozen code, configurations and numerical data remain unchanged. No excluded-resource permission is implied.


## Release adaptation and additional sources

The exact historical rank-function text has its existing MIT origin in controlled.py; copying it into an adapter does not invalidate that grant. Keep the original MIT notice and attribution. This does not assign MIT to other unlisted files. The author explicitly approved MIT for offline_retrieval/replay_embeddings.py in this publication task. Its MIT notice is Copyright (c) 2026 Jiahao Miao. The extracted historical_rank_function.py retains its existing MIT origin. No extra historical executor or data grant is implied. Extra historical executor bodies are not distributed here pending their actual author/contributor release scope. Real embeddings, IDs, raw profiles/prompts/responses remain excluded. New documents do not extend CC BY4.0 to additional data.
