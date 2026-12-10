import math

def calculate_trig(angle_deg):
    angle_rad = math.radians(angle_deg)
    sin_val = math.sin(angle_rad)
    cos_val = math.cos(angle_rad)
    
    # Используем функцию pow()
    sin_sq = math.pow(sin_val, 2)
    cos_sq = math.pow(cos_val, 2)
    
    return sin_val, cos_val, sin_sq + cos_sq