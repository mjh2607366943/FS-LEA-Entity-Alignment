# FS-LEA numerical verification

The four specified original Python files are MIT-licensed and four specified anonymous numerical-result files are CC BY4.0 under the existing Jiahao Miao grant; exact paths are in ../RIGHTS_AND_SCOPE.md. The numerical baseline was already publicly released at commit b6ccb9cedf4f0d0ecdef442ef632e647c1a40ba0. The current documentation differs from that baseline; see the root manifest.

Python3.10+ standard library suffices. From this directory run:

    python3 -I -B verify_saved_results.py --output /PATH/TO/NEW/metrics.json
    python3 -I -B numerical_results/verify_rank_metrics.py

Both entry points previously passed; documentation/checksum changes are checked again during release closeout. Use new output paths. The programs check4008 saved ranks across24 runs, per-run Hits@1/5/10 andMRR, and group summaries. They do not generate descriptions, load encoders, rank fresh entities or rerun significance tests.

L1 passes with included anonymous ranks. L2 has24-run internal embedding replay evidence but real embeddings/order inputs are not provided. L3/L4 are unavailable from this release. The maximum7.152557373046875e-7 reported for L2 is a correct-target-score error only. See the top-level README for exact command status, input/output and limits. Anonymous ranks are evaluation derivatives; no reverse ID map is included.
