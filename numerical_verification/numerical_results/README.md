# Controlled numerical results

All24 controlled runs and4008 per-query gold ranks are retained unchanged. Q/T labels are anonymous evaluation identifiers, not training inputs or an independently cleared real-ID map. The four numerical files licensed underCC BY4.0 are explicitly listed in ../../RIGHTS_AND_SCOPE.md; the verification Python program is within the four-file MIT scope. Other files receive no blanket licence extension.

With Python3.10+ standard library, from this directory run:

    python3 -I -B verify_rank_metrics.py

The retained checker validates file digests, shared identities, saved ranks,24 runs and their metrics; it does not reconstruct LLM generation, encoding or entity retrieval. Current public baseline is commit b6ccb9cedf4f0d0ecdef442ef632e647c1a40ba0; current documentation/checksums differ from that baseline. Refer to ../../README.md for internal24-run embedding replay and remaining external-input limitations.
