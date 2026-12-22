"""Metrics for predefined binary controls. Missing and abstained are separate."""
def confusion(labels,predictions):
    if set(predictions)-set(labels):
        raise ValueError("unknown case IDs require separate adjudication")
    out=dict(TP=0,FP=0,TN=0,FN=0,abstain_positive=0,abstain_negative=0,
             missing_positive=0,missing_negative=0)
    if not labels:
        raise ValueError("empty reference set")
    for k,actual in labels.items():
        if type(actual) is not bool:
            raise ValueError("boolean reference labels required")
        suffix="positive" if actual else "negative"
        if k not in predictions:
            out["missing_"+suffix]+=1
        elif predictions[k] is None:
            out["abstain_"+suffix]+=1
        elif type(predictions[k]) is not bool:
            raise ValueError("prediction must be boolean or null")
        elif actual:
            out["TP" if predictions[k] else "FN"]+=1
        else:
            out["FP" if predictions[k] else "TN"]+=1
    return out
