# Current method source status

L1: two saved-rank metric checkers passed. L2: all24 original embedding sets replayed internally;4008 correct-target ranks and Top1 matched, and per-run metric differences were zero. The maximum absolute difference7.152557373046875e-7 is ONLY for correct-target scores, not every similarity entry. Real embeddings/order inputs are unshared; external L2 remains PARTIAL and L3/L4 UNAVAILABLE. Previous validation records are retained; this closeout did not rerun retrieval. This source tree differs from baseline commit b6ccb9cedf4f0d0ecdef442ef632e647c1a40ba0; see the current file manifest.

controlled.py and pipeline.py are actual, previously approved historical sources. historical_rank_function.py is the exact extracted historical function; replay_embeddings.py is an independent release adapter. Complete final v2.3 execution/recovery and its original state are not supplied. No freeze protection has been removed to present historical execution as portable.

The new offline driver is explicitly licensed MIT by Jiahao Miao for this release; the extracted historical function retains its MIT source grant. The other six historical executor/dependency files are not included.
