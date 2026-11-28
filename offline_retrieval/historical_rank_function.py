# Copyright (c) 2026 Jiahao Miao
# SPDX-License-Identifier: MIT
# See ../LICENSE-MIT.txt; historical function provenance is in SOURCE_NOTICE.txt.
"""Release adapter: exact rank_embeddings function extracted from archived controlled.py. No API entry."""
def rank_embeddings(x,source_ids,target_ids):
    import numpy as np
    assert x.shape[0]==334 and len(source_ids)==len(target_ids)==167
    if x.ndim!=2 or x.shape[1]<256 or not np.isfinite(x).all():raise ValueError('Bad embedding')
    u,s,_=np.linalg.svd(x,full_matrices=False);z=u[:,:256]*s[:256];norm=np.linalg.norm(z,axis=1,keepdims=True)
    if (norm==0).any():raise ValueError('Zero norm')
    z=z/norm;sim=z[:167]@z[167:].T;rows=[];target=np.array(target_ids)
    for i,row in enumerate(sim):
        order=np.lexsort((target,-row));rank=int(np.where(order==i)[0][0])+1
        rows.append({'source_entity_id':source_ids[i],'gold_target_id':target_ids[i],'gold_rank':rank,'top1_target_id':target_ids[int(order[0])],'gold_score':float(row[i])})
    r=np.array([t['gold_rank'] for t in rows]);metrics={**{f'Hit@{k}':float((r<=k).mean()*100) for k in [1,5,10]},'MRR':float((1/r).mean()*100)}
    return rows,metrics
