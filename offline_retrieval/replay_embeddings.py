# Copyright (c) 2026 Jiahao Miao
# SPDX-License-Identifier: MIT
# See ../LICENSE-MIT.txt; historical function provenance is in SOURCE_NOTICE.txt.
"""Release adaptation, not the historical executor. Uses rights-cleared local embeddings only."""
import sys,json,hashlib,argparse,socket
from pathlib import Path
# Block all socket operations, including DNS/connect, before importing NumPy.
def no_network(event,args):
 if event.startswith('socket.'): raise RuntimeError('OFFLINE_NETWORK_DENIED:'+event)
sys.addaudithook(no_network)
from historical_rank_function import rank_embeddings
import numpy as np
p=argparse.ArgumentParser();p.add_argument('--run-dir',required=True);p.add_argument('--output',required=True);a=p.parse_args()
r=Path(a.run_dir);out=Path(a.output);out.mkdir(parents=True,exist_ok=False)
ids=json.loads((r/'entity_order.json').read_text());source=[x['entity_id'] for x in ids if x['kg']==1];target=[x['entity_id'] for x in ids if x['kg']==2]
assert len(source)==len(target)==167
x=np.load(r/'embedding.npy',allow_pickle=False);rows,metrics=rank_embeddings(x,source,target)
(out/'per_query.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));(out/'metrics.json').write_text(json.dumps(metrics,indent=2))
print(json.dumps({'status':'COMPLETED','queries':len(rows),'numpy':np.__version__,'network':'BLOCKED_BY_AUDIT_HOOK'}))
