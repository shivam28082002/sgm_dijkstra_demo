import numpy as np
from sgm import sgm

left = np.array([
    [50, 60, 70, 80, 90],
    [50, 60, 70, 80, 90],
    [50, 60, 70, 80, 90]
], dtype=np.uint8)

right = np.array([
    [255, 50, 60, 70, 80],
    [255, 50, 60, 70, 80],
    [255, 50, 60, 70, 80]
], dtype=np.uint8)


disparity = sgm(left, right, max_disp=5)

print("Disparity Map:")
print(disparity)
