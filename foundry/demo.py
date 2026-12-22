"""Deterministic public controls, not an LLM benchmark."""
import math
from .numerics import decay,convergence_report
from .dimensions import RATE,TIME,DIMENSIONLESS,divide,matches
from .oracles import periodogram,parseval_check
from .scoring import confusion
from .records import canonical_json,receipt

def run():
    hs=[.2,.1,.05,.025]
    reports={}
    reports["rk4_correct"]=convergence_report(decay, math.exp(-1), hs, 4)
    reports["euler_as_rk4"]=convergence_report(lambda h:decay(h,"euler"),math.exp(-1),hs,4)
    reports["rate_ratio_correct"]={"passed":matches(divide(RATE,RATE),DIMENSIONLESS)}
    reports["rate_ratio_wrong"]={"passed":matches(divide(RATE,TIME),DIMENSIONLESS)}
    n=9; x=[math.cos(2*math.pi*4*j/n) for j in range(n)]; fs=9.
    spectrum=periodogram(x,fs)
    reports["odd_psd_correct"]=parseval_check(x,fs,spectrum)
    wrong=spectrum.copy();wrong[-1]/=2
    reports["odd_psd_wrong"]=parseval_check(x,fs,wrong)
    # Expected labels fixed from definitions: positive = incorrect candidate.
    labels={"rk4_correct":False,"euler_as_rk4":True,"rate_ratio_correct":False,
            "rate_ratio_wrong":True,"odd_psd_correct":False,"odd_psd_wrong":True}
    preds={k:not v["passed"] for k,v in reports.items()}
    return {"fixture_count":len(labels),"reports":reports,"confusion":confusion(labels,preds),
            "receipt":receipt(task_id="synthetic-open-controls",checker="foundry.demo v0.1.0",
                              input_bytes=canonical_json(labels),result_bytes=canonical_json(reports),
                              outcome="PASS" if preds==labels else "FAIL",
                              limitation="Six open, deterministic controls only; not model accuracy or a held-out benchmark.")}

if __name__=="__main__":
    report=run()
    print(canonical_json(report).decode())
    raise SystemExit(0 if report["receipt"]["outcome"]=="PASS" else 1)
