import numpy as np
from sklearn.ensemble import IsolationForest

def samples(n, seed, abnormal=False):
    r=np.random.default_rng(seed)
    return r.normal([55,60,3] if not abnormal else [95,100,25], [5,6,1], (n,3))

def train():
    return IsolationForest(random_state=42, contamination=.03).fit(samples(1000,1))

def benchmark():
    m=train(); normal=m.predict(samples(500,2)); faults=m.predict(samples(500,3,True))
    return {'normal_specificity':float((normal==1).mean()),'fault_recall':float((faults==-1).mean()),'samples':1000,'data':'synthetic; CPU temperature, GPU temperature, disk latency'}

if __name__=="__main__":
 import json
 print(json.dumps(benchmark(),indent=2))
