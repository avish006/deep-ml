import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    lst = sorted(data)
    dic={}
    med= float((lst[int(len(lst)/2)-1]+lst[int(int(len(lst)/2))])/2) if len(lst)%2==0 else lst[int(len(lst)/2)]
    for i in data:
        dic[i]=dic.get(i,0)+1
    
    mode= max(dic,key=dic.get)
    mean = np.mean(data)
    std = np.std(data)
    variance = np.var(data)
    pos25 = np.percentile(data,25)
    pos50 = np.percentile(data,50)
    pos75 = np.percentile(data,75)
    iqr = pos75-pos25
    return {'mean':mean,'median':med,'mode':mode,'variance':variance,'standard_deviation':std,'25th_percentile':pos25,'50th_percentile':pos50,'75th_percentile':pos75,'interquartile_range':iqr}