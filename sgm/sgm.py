import numpy as np
import matplotlib.pyplot as plt

def compute_cost_volume(left, right, max_disp):
    """
    Step 1: Compute absolute difference (matching cost) for each disparity.
    """
    h, w = left.shape
    cost_volume = np.zeros((h, w, max_disp), dtype=np.float32)
    for d in range(max_disp):
        shifted = np.roll(right, d, axis=1)
        shifted[:, :d] = 255  # pad invalid area
        cost_volume[:, :, d] = np.abs(left - shifted)
    return cost_volume


def aggregate_costs(cost_volume, P1=10, P2=120):
    """
    Step 2: Cost aggregation in one direction (left→right).
    P1 = small penalty for disparity change of 1
    P2 = large penalty for bigger disparity jumps
    """
    h, w, D = cost_volume.shape
    aggregated = np.zeros_like(cost_volume)
    
    for y in range(h):
        prev = cost_volume[y, 0, :]
        aggregated[y, 0, :] = prev
        for x in range(1, w):
            current = cost_volume[y, x, :]
            L = np.zeros(D)
            for d in range(D):
                # smoothness penalties
                cost_same = prev[d]
                cost_small_change = min(prev[d-1] + P1 if d > 0 else 1e9,
                                        prev[d+1] + P1 if d < D-1 else 1e9)
                cost_big_change = np.min(prev) + P2
                # aggregate
                L[d] = current[d] + min(cost_same, cost_small_change, cost_big_change) - np.min(prev)
            aggregated[y, x, :] = L
            prev = L
    return aggregated


def sgm(left, right, max_disp=16, P1=10, P2=120):
    """
    Step 3: Full SGM pipeline.
    """
    cost_volume = compute_cost_volume(left, right, max_disp)
    aggregated = aggregate_costs(cost_volume, P1, P2)
    disparity = np.argmin(aggregated, axis=2)
    return disparity
