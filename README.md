# FS-LEA code and controlled-result reproduction

## Description and directory

FS-LEA studies training-derived entity context within the LEA description-based entity retrieval framework. `method_source/` contains the two actual historical core modules controlled.py and pipeline.py. `config/` and `numerical_verification/config/` record the experiment. `numerical_verification/` contains 24 completed runs, 4,008 pseudonymized ranks and two independent arithmetic checkers. `offline_retrieval/` adds a clearly labelled release adaptation for replaying saved embeddings using the exact historical rank_embeddings function; it is not the original final v2.3 executor.

The public baseline is https://github.com/mjh2607366943/FS-LEA-Entity-Alignment at commit b6ccb9cedf4f0d0ecdef442ef632e647c1a40ba0. This source tree extends that baseline with documentation and an offline release adapter; the file manifest defines its current contents.

## Data and reproduction levels

24 controlled DOREMUS runs evaluate the same 167 source queries against 167 fixed target candidates. A/B have three repeats each; C/D each have three support sets and three generations per set. The 4,008 observations are repeated query outcomes, not independent entities. No raw profiles, complete prompts/responses, private entity map, embeddings or model weights are distributed here.

L1 saved ranks to metrics: PASS, runnable from included data. L2 saved embeddings to SVD/retrieval: PASS INTERNALLY THIS ROUND for all 24 runs, but PUBLIC DELIVERY PARTIAL because the real embeddings and identity mappings are not distributed. L3 descriptions to embeddings and L4 generation-to-retrieval: UNAVAILABLE from this package and not executed this round. No new LLM/API calls, model loading, training or description generation occurred.

## Requirements

L1: Python3.10+ and standard library only. L2: Python plus NumPy. This round used existing NumPy1.26.4, single BLAS thread; the historical run recorded NumPy2.2.5. No dependency installation is required or authorized. Scores are not claimed bitwise identical. The measured maximum absolute error 7.152557373046875e-7 refers ONLY to correct-target scores; no error bound for all similarity-matrix entries was established. L2 acceptance was fixed before execution: ranks/Top1 exact; metric absolute error <=1e-10; gold-score error <=1e-5, following the existing prior local replay tolerance. No tolerance was changed after results.

## Usage and implementation steps

Extract to an unused folder. Run these from its root:

```bash
python3 -I -B numerical_verification/verify_saved_results.py --output /tmp/fslea-verified-metrics.json
python3 -I -B numerical_verification/numerical_results/verify_rank_metrics.py
```

Both commands PASSED THIS ROUND on all24 runs and4008 ranks. Use an unused output path. No network or models are needed. Results are recomputed Hits@1/5/10, MRR and saved group summaries; no significance tests are rerun.

For permission-cleared original run inputs ONLY, a release adapter is provided:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B offline_retrieval/replay_embeddings.py --run-dir /PATH/TO/ORIGINAL/A_r1 --output /PATH/TO/NEW/A_r1
```

The command pattern PASSED THIS ROUND using the original local run directories, first A_r1, then all24 in frozen manifest order. The example placeholder paths themselves have not been executed. Input requires `embedding.npy` (334x1024 float32) and `entity_order.json` (source167 then target167, entries kg/entity_id/test_index). Existing output directories are rejected. Outputs: per_query.json and metrics.json. The driver blocks socket operations before importing NumPy. It imports no generation or encoder implementation. Original Unicode target IDs are retained internally so exact tie ordering is preserved. No anonymously remapped embedding package is claimed or supplied.

`historical_rank_function.py` extracts the actual historical function unchanged. It uses joint SVD with256 retained dimensions, L2 normalization, inner products and NumPy lexsort by descending score then target ID. Correct-target position follows the original paired side order, so original IDs/order must be rights-cleared and unchanged. A pre-existing saved-rank file is not a substitute for input identity binding. See VERIFIED_REPLAY_SUMMARY.csv for differences. This is re-performing retrieval from old embeddings, not end-to-end regeneration.

## Methodology

Historical code loads entity profiles, selects three pairs from the training split, constructs paired profile banks and optional explicit mappings, generates/caches descriptions, encodes text, fits per-run joint SVD and ranks a fixed pool. The released source still contains historical API functions; do not run them for offline verification. Missing final executor and original resource layout mean the archived core modules are not a portable full-system CLI. No freeze check was removed to imply otherwise.

## Resource preparation and sources

DOREMUS: https://github.com/DOREMUS-ANR/knowledge-base . ZH-VI: https://doi.org/10.1007/s11704-023-2542-x . LEA/ZH-EN source: https://github.com/Longmeix/LEA . Jina: https://huggingface.co/jinaai/jina-embeddings-v3 . DeepSeek documentation: https://api-docs.deepseek.com/ . Obtain third-party resources under their actual terms. These URLs do not reconstruct the exact historical standardization, patched model or immutable remote backend. No model downloads or API execution are part of the validated commands. See docs/THIRD_PARTY_RESOURCES.md.

## Licences and contributions

MIT covers the six exact Python paths listed in RIGHTS_AND_SCOPE.md: the original four, the newly approved driver, and the historical MIT function excerpt; CC BY4.0 covers ONLY its four anonymous numerical files. Jiahao Miao2026 is the recorded holder/attribution. The extracted historical rank function reuses existing MIT-licensed code and retains its source attribution. The new driver is original release-adaptation work; the author explicitly approved its MIT licence for this release. The historical function excerpt retains its existing MIT grant. No other file licence is expanded. Six historical execution/report dependencies remain outside this release directory: their named-author/contributor release scope is item-specific, rather than blocked simply because the files are newly assembled. Upstream unlicensed A instructions, graphs, weights, prompts and private embeddings receive no implied licence. Report issues via the repository and do not attach restricted data or credentials.

## Citation

Cite the accompanying FS-LEA manuscript using its actual publication details when available. LEA: Long et al.,2026, https://doi.org/10.1016/j.neunet.2025.108139 . DOREMUS: Lisena et al.,2018, https://doi.org/10.1515/bfp-2018-0023 . Jina-v3: Sturua et al.,2024, https://doi.org/10.48550/arXiv.2409.10173 . No archive DOI or GitHub Release is asserted.
