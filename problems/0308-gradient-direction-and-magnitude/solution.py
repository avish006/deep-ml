import numpy as np
import math
def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    mag=0
    for i in gradient:
        mag+=i*i
    mag = math.sqrt(mag)
    dirr=[0.0, 0.0]
    desc_dirr=[0.0, 0.0]
    if mag==0:
        return {'magnitude': mag, 'direction':dirr, 'descent_direction':desc_dirr}
    
    dirr=[]
    desc_dirr=[]
    for i in gradient:
        val = i/mag
        dirr.append(val)
    
    
    for i in dirr:
        desc_dirr.append(-i)

    return {'magnitude': mag, 'direction': dirr, 'descent_direction':desc_dirr}

