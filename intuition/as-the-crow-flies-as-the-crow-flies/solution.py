import numpy as np
def distance(a, b):
    val=0
    for i in range(len(a)):
        val=val+(int(abs(b[i]-a[i])))**2

    res = np.sqrt(val)
    return res
