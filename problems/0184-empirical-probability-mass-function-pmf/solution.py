def empirical_pmf(samples):
    dic={}
    for i in samples:
        dic[i]=dic.get(i,0)+1
    
    lst=list(set(samples))
    for i in lst:
        dic[i]=dic[i]/len(samples)
    
    res=[]
    for k,v in dic.items():
        tup=(k,v)
        res.append(tup)
    
    return res