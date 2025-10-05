# sgm_dijkstra_demo
“Python implementations of Semi-Global Matching (SGM) for stereo depth estimation and Dijkstra’s Algorithm for shortest path computation, including test cases and visualization examples for demos and learning purposes



---

## 🧠 1. Semi-Global Matching (SGM)

**Description:**  
SGM is a **computer vision algorithm** used to compute **disparity maps** from stereo images. It balances **local matching accuracy** with **global smoothness constraints** to produce robust depth maps.

**How it Works:**
1. Compute a matching cost for each pixel across left and right images.  
2. Aggregate costs along multiple directions (semi-global cost aggregation).  
3. Apply smoothness penalties (`P1` for small disparity changes, `P2` for larger changes).  
4. Select the disparity with the minimum aggregated cost for each pixel.

**Applications:**
- Autonomous driving (Tesla, Mobileye, NVIDIA DriveWorks)  
- 3D reconstruction  
- Robotics and computer vision research  

**Example Usage:**

```python
from sgm.sgm import sgm
import numpy as np

# Small test images
left = np.array([[50, 60, 70, 80, 90]], dtype=np.uint8)
right = np.array([[255, 50, 60, 70, 80]], dtype=np.uint8)

disparity = sgm(left, right, max_disp=5)
print(disparity)



---

## 🧭 About Dijkstra’s Algorithm

**Description:**  
Dijkstra’s algorithm finds the **shortest path** from a source node to all other nodes in a **weighted graph** with non-negative edge weights.

**How it Works:**
1. Initialize distances: 0 for the source node, ∞ (infinity) for others.  
2. Repeatedly select the unvisited node with the smallest tentative distance.  
3. Relax edges: update neighbor distances if a shorter path is found.  
4. Repeat until all nodes are visited.

**Applications:**
- GPS and navigation routing (Google Maps, Uber)  
- Network routing protocols (OSPF, IS-IS)  
- Logistics and warehouse optimization  
- Game pathfinding (NPCs, AI)

---

## ⚡ Features

- Simple, clean Python implementation
- Uses priority queue (min-heap) for efficiency
- Includes test script for demonstration
- Suitable for learning, demos, and small projects

---


