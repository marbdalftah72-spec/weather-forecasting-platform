import math
def mean(xs): return sum(xs)/len(xs) if xs else (_ for _ in ()).throw(ValueError("empty"))
def median(xs):
    s=sorted(xs); n=len(s)
    if not n: raise ValueError("empty")
    return s[n//2] if n%2 else (s[n//2-1]+s[n//2])/2
def variance(xs,population=True):
    m=mean(xs); d=len(xs) if population else len(xs)-1
    if d<=0: raise ValueError("need >1")
    return sum((x-m)**2 for x in xs)/d
def stdev(xs,population=True): return math.sqrt(variance(xs,population))
def percentile(xs,p):
    if not 0<=p<=100: raise ValueError("p")
    s=sorted(xs); k=(len(s)-1)*p/100; f=math.floor(k); c=math.ceil(k)
    return s[int(k)] if f==c else s[f]*(c-k)+s[c]*(k-f)
def summarize(xs):
    return {"count":len(xs),"min":min(xs),"max":max(xs),"mean":mean(xs),"median":median(xs),
            "stdev":stdev(xs) if len(xs)>1 else 0.0,"p10":percentile(xs,10),"p90":percentile(xs,90),"range":max(xs)-min(xs)}
def correlation(xs,ys):
    if len(xs)!=len(ys) or len(xs)<2: raise ValueError("paired")
    mx,my=mean(xs),mean(ys); num=sum((x-mx)*(y-my) for x,y in zip(xs,ys))
    den=math.sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))
    return num/den if den else 0.0
def mae(a,p): return mean([abs(x-y) for x,y in zip(a,p)])
def rmse(a,p): return math.sqrt(mean([(x-y)**2 for x,y in zip(a,p)]))
def bias(a,p): return mean([y-x for x,y in zip(a,p)])
