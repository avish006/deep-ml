import math

def shadow(arrow, direction):
    dot = arrow[0] * direction[0] + arrow[1] * direction[1]
    length = math.hypot(direction[0], direction[1])
    return dot / length if length != 0 else 0.0
