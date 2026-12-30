import numpy as np
def dice_statistics(n: int) -> tuple[float, float]:
    arr=np.arange(1,n+1)
    expected= np.mean(arr)
    var=0
    for i in arr:
        var=var+pow(i-expected,2)
    var=var/n
    return (expected,var)