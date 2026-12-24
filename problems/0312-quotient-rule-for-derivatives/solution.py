import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    gc= 0
    hc= 0 
    gdc= 0
    hdc= 0
    i=0
    for idx in range(len(g_coeffs)-1,-1,-1):
        gc+=g_coeffs[idx]*pow(x,i)
        i+=1

    i=0
    for idx in range(len(h_coeffs)-1,-1,-1):
        hc+=h_coeffs[idx]*pow(x,i)
        i+=1
    
    i=1
    for idx in range(len(g_coeffs)-2,-1,-1):
        gdc+=g_coeffs[idx]*i*pow(x,i-1)
        i+=1

    i=1
    for idx in range(len(h_coeffs)-2,-1,-1):
        hdc+=h_coeffs[idx]*i*pow(x,i-1)
        i+=1

    if(hc==0):
        raise ValueError

    return (gdc*hc - gc*hdc)/pow(hc,2)