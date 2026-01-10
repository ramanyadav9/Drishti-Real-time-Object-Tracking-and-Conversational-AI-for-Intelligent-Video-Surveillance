# Algorithms, Formulas & Correlation Methods
## Netra.AI (नेत्र.AI) - Technical Documentation

---

**Project:** Netra.AI - Intelligent Surveillance with Conversational AI
**Document Type:** Technical Algorithm Specification
**Version:** 1.0
**Date:** January 2026
**Department:** Computer Science & Engineering

---

## Table of Contents

1. [Machine Learning Algorithms](#1-machine-learning-algorithms)
   - [YOLOv10 - Object Detection](#a-yolov10-object-detection)
   - [DeepSORT - Object Tracking](#b-deepsort-object-tracking)
   - [CNN - Appearance Features](#c-cnn-for-appearance-features)
2. [Correlation Algorithms](#2-correlation-algorithms)
   - [Temporal Correlation](#a-temporal-correlation)
   - [Spatial Correlation](#b-spatial-correlation)
   - [Object Co-occurrence](#c-object-co-occurrence-analysis)
   - [Behavioral Analysis](#d-behavioral-analysis)
3. [Data Processing Algorithms](#3-data-processing-algorithms)
4. [Mathematical Formulas Reference](#4-mathematical-formulas-reference)
5. [Implementation Architecture](#5-implementation-architecture)
6. [Algorithm Selection Justification](#6-algorithm-selection-justification)

---

## 1. Machine Learning Algorithms

### A. YOLOv10 (Object Detection)

#### **Algorithm Type:** Convolutional Neural Network (CNN)

#### **Purpose:**
Real-time object detection from video frames to identify persons, vehicles, and other objects.

#### **Architecture:**

```
Input Layer (640×640×3 RGB Image)
    ↓
┌─────────────────────────────────────┐
│ CSPDarknet Backbone                 │
│ - Feature extraction                │
│ - Multiple convolutional layers     │
│ - Residual connections              │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│ PAN-FPN Neck                        │
│ - Path Aggregation Network          │
│ - Feature Pyramid Network           │
│ - Multi-scale feature fusion        │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│ Detection Head                      │
│ - Bounding box regression           │
│ - Class probability prediction      │
│ - No NMS (YOLOv10 innovation)       │
└─────────────────────────────────────┘
    ↓
Output: [x, y, w, h, confidence, class_probabilities]
```

#### **Key Mathematical Formulas:**

**1. Convolution Operation:**
```
Output[i,j] = Σ Σ Input[i+m, j+n] × Kernel[m,n] + bias
              m n

Where:
- (i,j) = output position
- (m,n) = kernel position
- Kernel = learned filter weights
```

**2. Bounding Box Prediction:**
```
bx = σ(tx) + cx
by = σ(ty) + cy
bw = pw × e^(tw)
bh = ph × e^(th)

Where:
- σ(x) = sigmoid function = 1/(1 + e^(-x))
- (cx, cy) = grid cell coordinates
- (pw, ph) = anchor box dimensions
- (tx, ty, tw, th) = network predictions
```

**3. Intersection over Union (IoU):**
```
IoU(BoxA, BoxB) = Area(BoxA ∩ BoxB) / Area(BoxA ∪ BoxB)

Calculation:
- Intersection = max(0, min(x1A, x1B) - max(x0A, x0B)) ×
                 max(0, min(y1A, y1B) - max(y0A, y0B))
- Union = Area(BoxA) + Area(BoxB) - Intersection

IoU Thresholds:
- IoU > 0.5 = acceptable detection
- IoU > 0.7 = good detection
- IoU > 0.9 = excellent detection
```

**4. Confidence Score:**
```
Confidence = P(object) × IoU(truth, pred)

Where:
- P(object) = objectness score from network
- IoU(truth, pred) = overlap with ground truth

Final Detection Score = P(class_i | object) × P(object) × IoU
```

**5. Sigmoid Activation (for objectness):**
```
σ(x) = 1 / (1 + e^(-x))

Properties:
- Output range: (0, 1)
- Used for binary classification
- Gradient: σ'(x) = σ(x) × (1 - σ(x))
```

**6. Softmax Activation (for class probabilities):**
```
P(class_i) = e^(zi) / Σ e^(zj)
                    j=1 to C

Where:
- zi = logit for class i
- C = total number of classes
- Σ P(class_i) = 1 (probabilities sum to 1)
```

**7. Loss Function (YOLOv10):**
```
Total_Loss = λ_coord × Box_Loss + λ_obj × Objectness_Loss + λ_cls × Class_Loss

Box_Loss = Σ 1^obj_ij × [(xi - x̂i)² + (yi - ŷi)² + (√wi - √ŵi)² + (√hi - √ĥi)²]

Objectness_Loss = Σ 1^obj_ij × CE(Ci, Ĉi) + λ_noobj × Σ 1^noobj_ij × CE(Ci, Ĉi)

Class_Loss = Σ 1^obj_i × Σ CE(pi(c), p̂i(c))

Where:
- λ_coord, λ_obj, λ_cls, λ_noobj = weighting coefficients
- 1^obj_ij = indicator if object appears in cell i at anchor j
- CE = Cross Entropy loss
```

#### **Performance Metrics:**

```
Precision = TP / (TP + FP)
Recall = TP / (TP + FN)
F1-Score = 2 × (Precision × Recall) / (Precision + Recall)

mAP (mean Average Precision) = (1/C) × Σ AP(class_i)

Where:
- TP = True Positives (correct detections)
- FP = False Positives (incorrect detections)
- FN = False Negatives (missed objects)
- C = number of classes
```

#### **Implementation in Netra.AI:**

```python
from ultralytics import YOLO

# Load YOLOv10 model
model = YOLO('yolov10n.pt')  # nano version for speed

# Run detection
results = model(frame, conf=0.5, iou=0.45)

# Extract detections
for r in results:
    boxes = r.boxes
    for box in boxes:
        # Bounding box coordinates
        x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()

        # Confidence score
        conf = box.conf[0].cpu().numpy()

        # Class ID and name
        cls_id = int(box.cls[0].cpu().numpy())
        cls_name = model.names[cls_id]

        detection = {
            'bbox': [x1, y1, x2, y2],
            'confidence': float(conf),
            'class': cls_name,
            'class_id': cls_id
        }
```

---

### B. DeepSORT (Object Tracking)

#### **Algorithm Type:** Kalman Filter + CNN (Hybrid Approach)

#### **Purpose:**
Track detected objects across frames, assign unique IDs, and enable re-identification.

#### **Architecture:**

```
┌─────────────────────────────────────────────────────────┐
│ Component 1: MOTION MODEL (Kalman Filter)               │
│ - Predicts future position based on velocity            │
│ - Handles occlusion and missing detections              │
└─────────────────────────────────────────────────────────┘
    ↓
┌─────────────────────────────────────────────────────────┐
│ Component 2: APPEARANCE MODEL (CNN)                     │
│ - Extracts 128-dim feature vector from person crop     │
│ - Enables re-identification                             │
└─────────────────────────────────────────────────────────┘
    ↓
┌─────────────────────────────────────────────────────────┐
│ Component 3: MATCHING (Hungarian Algorithm)             │
│ - Combines motion + appearance                          │
│ - Assigns detections to tracks                          │
└─────────────────────────────────────────────────────────┘
```

#### **1. Kalman Filter (Motion Model)**

**State Vector (8-dimensional):**
```
x = [u, v, γ, h, u̇, v̇, γ̇, ḣ]ᵀ

Where:
- u, v = bounding box center position (x, y)
- γ = aspect ratio (width/height)
- h = height of bounding box
- u̇, v̇, γ̇, ḣ = respective velocities
```

**Prediction Step:**
```
x̂_k = F × x_k-1 + B × u_k
P̂_k = F × P_k-1 × Fᵀ + Q

Where:
- x̂_k = predicted state at time k
- F = state transition matrix (8×8)
- B = control input matrix
- u_k = control vector (typically 0 for constant velocity)
- P̂_k = predicted error covariance
- Q = process noise covariance matrix

State Transition Matrix F:
┌─────────────────────┐
│ 1  0  0  0  Δt 0  0  0 │
│ 0  1  0  0  0  Δt 0  0 │
│ 0  0  1  0  0  0  Δt 0 │
│ 0  0  0  1  0  0  0  Δt│
│ 0  0  0  0  1  0  0  0 │
│ 0  0  0  0  0  1  0  0 │
│ 0  0  0  0  0  0  1  0 │
│ 0  0  0  0  0  0  0  1 │
└─────────────────────┘

Where Δt = time step (typically 1/FPS)
```

**Update Step (Correction):**
```
K_k = P̂_k × Hᵀ × (H × P̂_k × Hᵀ + R)⁻¹
x_k = x̂_k + K_k × (z_k - H × x̂_k)
P_k = (I - K_k × H) × P̂_k

Where:
- z_k = measurement (new detection) = [u, v, γ, h]ᵀ
- H = measurement matrix (4×8) - projects state to measurement space
- R = measurement noise covariance matrix
- K_k = Kalman gain
- I = identity matrix

Measurement Matrix H:
┌─────────────────────┐
│ 1  0  0  0  0  0  0  0 │
│ 0  1  0  0  0  0  0  0 │
│ 0  0  1  0  0  0  0  0 │
│ 0  0  0  1  0  0  0  0 │
└─────────────────────┘
```

**Mahalanobis Distance (for matching):**
```
d_M(x, y) = √[(x - y)ᵀ × S⁻¹ × (x - y)]

Where:
- x = detection position
- y = predicted track position
- S = covariance matrix from Kalman filter

Used for motion-based matching:
If d_M < threshold → candidate match
```

#### **2. Appearance Model (CNN Features)**

**Feature Extraction:**
```
CNN: Person_Crop(128×64×3) → Feature_Vector(128)

Input: RGB image of detected person
Output: 128-dimensional embedding vector

Architecture (Simplified):
Input (128×64×3)
    ↓
Conv2D(32, 3×3) + ReLU
    ↓
MaxPool(2×2)
    ↓
Conv2D(64, 3×3) + ReLU
    ↓
MaxPool(2×2)
    ↓
Conv2D(128, 3×3) + ReLU
    ↓
Global Average Pool
    ↓
Dense(128) + L2 Normalization
    ↓
Output: [f1, f2, ..., f128] where ||f|| = 1
```

**Cosine Similarity (for re-identification):**
```
similarity(A, B) = (A · B) / (||A|| × ||B||)

Since features are L2-normalized (||A|| = ||B|| = 1):
similarity(A, B) = A · B = Σ (Ai × Bi)
                           i=1 to 128

Range: [-1, 1]
- similarity = 1 → identical features
- similarity = 0 → orthogonal (completely different)
- similarity = -1 → opposite (rare in practice)

Threshold for matching:
- similarity > 0.7 → same person (high confidence)
- similarity > 0.5 → possible match
- similarity < 0.5 → different person
```

**Cosine Distance (alternative metric):**
```
d_cosine(A, B) = 1 - cosine_similarity(A, B)

Range: [0, 2]
- d = 0 → identical
- d = 1 → orthogonal
- d = 2 → opposite
```

#### **3. Matching Algorithm (Hungarian Algorithm)**

**Purpose:** Find optimal assignment of detections to tracks

**Cost Matrix:**
```
C[i,j] = α × d_motion(detection_i, track_j) + β × d_appearance(detection_i, track_j)

Where:
- α, β = weighting coefficients (typically α=0.3, β=0.7)
- d_motion = Mahalanobis distance (from Kalman filter)
- d_appearance = Cosine distance (from CNN features)
```

**Hungarian Algorithm:**
```
Input: Cost matrix C (m×n) where m=detections, n=tracks
Output: Assignment π that minimizes total cost

Objective:
min Σ C[i, π(i)]
    i

Steps:
1. Row reduction: Subtract minimum of each row
2. Column reduction: Subtract minimum of each column
3. Cover zeros with minimum lines
4. Adjust matrix and repeat until optimal assignment found

Complexity: O(n³)
```

**Matching Decision:**
```
For assignment (detection_i → track_j):

If C[i,j] < cost_threshold:
    UPDATE track_j with detection_i
Else:
    CREATE new track from detection_i

If track has no assignment:
    If track.age < max_age:
        KEEP track (temporary occlusion)
    Else:
        DELETE track (object left scene)
```

#### **Track Management:**

**Track State:**
```
Track = {
    track_id: unique identifier
    state: [u, v, γ, h, u̇, v̇, γ̇, ḣ]  // Kalman state
    features: [f1, f2, ..., f128]  // Appearance features
    age: frames since creation
    time_since_update: frames since last match
    hits: total number of matches
    hit_streak: consecutive matches
}
```

**Track Lifecycle:**
```
State Transitions:

TENTATIVE → CONFIRMED:
    if track.hits ≥ n_init (typically 3)
    Reason: Reduce false positives

CONFIRMED → DELETED:
    if track.time_since_update > max_age (typically 30 frames)
    Reason: Object left scene

Feature Update (exponential moving average):
    track.features = λ × track.features + (1-λ) × new_features
    Where λ = 0.9 (smoothing factor)
```

#### **Implementation in Netra.AI:**

```python
from deep_sort_realtime.deepsort_tracker import DeepSort

# Initialize tracker
tracker = DeepSort(
    max_age=30,           # Max frames to keep track without detection
    n_init=3,             # Min detections to confirm track
    max_iou_distance=0.7, # IoU threshold for matching
    max_cosine_distance=0.3,  # Cosine distance threshold
    nn_budget=100         # Max appearance features to store per track
)

# Update tracker with detections
tracks = tracker.update_tracks(
    raw_detections=detections,  # From YOLO
    frame=frame                 # For appearance feature extraction
)

# Process tracks
for track in tracks:
    if not track.is_confirmed():
        continue

    track_id = track.track_id
    ltrb = track.to_ltrb()  # [left, top, right, bottom]

    track_data = {
        'track_id': track_id,
        'bbox': ltrb,
        'time_since_update': track.time_since_update,
        'state': track.state  # Kalman state
    }
```

---

### C. CNN for Appearance Features

#### **Algorithm Type:** Convolutional Neural Network (ResNet variant)

#### **Purpose:**
Extract discriminative appearance features for person re-identification in DeepSORT.

#### **Architecture (ResNet-50 based):**

```
Input: Person crop (128×64×3 RGB)
    ↓
┌────────────────────────────┐
│ Conv1: 7×7, stride=2       │
│ Output: 64×64×64           │
└────────────────────────────┘
    ↓
┌────────────────────────────┐
│ MaxPool: 3×3, stride=2     │
│ Output: 64×32×32           │
└────────────────────────────┘
    ↓
┌────────────────────────────┐
│ ResBlock 1 (×3 layers)     │
│ Channels: 64 → 64          │
└────────────────────────────┘
    ↓
┌────────────────────────────┐
│ ResBlock 2 (×4 layers)     │
│ Channels: 64 → 128         │
└────────────────────────────┘
    ↓
┌────────────────────────────┐
│ ResBlock 3 (×6 layers)     │
│ Channels: 128 → 256        │
└────────────────────────────┘
    ↓
┌────────────────────────────┐
│ ResBlock 4 (×3 layers)     │
│ Channels: 256 → 512        │
└────────────────────────────┘
    ↓
┌────────────────────────────┐
│ Global Average Pool        │
│ Output: 512-dim vector     │
└────────────────────────────┘
    ↓
┌────────────────────────────┐
│ Fully Connected            │
│ 512 → 128                  │
└────────────────────────────┘
    ↓
┌────────────────────────────┐
│ L2 Normalization           │
│ ||features|| = 1           │
└────────────────────────────┘
    ↓
Output: 128-dimensional feature vector
```

#### **Residual Block Formula:**

```
y = F(x, {Wi}) + x

Where:
- x = input
- F(x, {Wi}) = residual function (learned mapping)
- y = output

Standard ResBlock:
x → Conv(3×3) → BatchNorm → ReLU → Conv(3×3) → BatchNorm → (+) → ReLU
└────────────────────────────────────────────────────────────┘

Skip connection allows gradient flow and prevents vanishing gradients.
```

#### **L2 Normalization:**

```
normalized_vector = v / ||v||₂

Where:
||v||₂ = √(Σ vi²)
         i=1 to 128

Result: Unit vector with length 1
```

**Why L2 normalization?**
- Makes cosine similarity equivalent to dot product
- Focuses on direction rather than magnitude
- Improves matching robustness

---

## 2. Correlation Algorithms

### A. Temporal Correlation

#### **Purpose:**
Link detections and tracks across time to understand object movement and behavior patterns.

---

#### **Algorithm 1: Track Linking Across Cameras**

**Purpose:** Identify when the same person moves from one camera to another.

**Algorithm:**
```
Input: track1 from camera_A, track2 from camera_B
Output: confidence score that they are the same person

Steps:
1. Check temporal feasibility
2. Check spatial feasibility
3. Check appearance similarity
4. Compute combined score
```

**Temporal Feasibility:**
```
Δt = track2.first_seen - track1.last_seen

max_transition_time = distance(camera_A, camera_B) / min_walking_speed

If Δt > max_transition_time:
    return 0  // Impossible to travel that fast

temporal_score = exp(-λ × Δt²)

Where:
- λ = decay parameter (e.g., 0.001)
- Exponential decay penalizes large time gaps
```

**Spatial Feasibility:**
```
Define camera adjacency graph:
G = (V, E) where V = cameras, E = connections

path_exists = BFS(camera_A, camera_B) in graph G

If not path_exists:
    return 0  // Cameras not connected

spatial_distance = shortest_path_length(camera_A, camera_B)

spatial_score = 1 / (1 + spatial_distance)
```

**Appearance Similarity:**
```
features1 = track1.get_average_features()  // Average over all frames
features2 = track2.get_average_features()

appearance_score = cosine_similarity(features1, features2)
```

**Combined Matching Score:**
```
final_score = α × temporal_score +
              β × spatial_score +
              γ × appearance_score

Where α + β + γ = 1 (typically α=0.2, β=0.2, γ=0.6)

If final_score > threshold (e.g., 0.65):
    → Same person across cameras
```

---

#### **Algorithm 2: Temporal Pattern Analysis**

**Purpose:** Detect patterns in object appearances over time.

**Time Series Representation:**
```
Let T(t) = count of objects at time t

Discretize time into bins (e.g., 1-minute intervals)
T = [T₁, T₂, T₃, ..., Tₙ]
```

**Moving Average (Smooth trend):**
```
MA(t) = (1/k) × Σ T(t-i)
               i=0 to k-1

Where k = window size (e.g., 5 minutes)
```

**Anomaly Detection (Time Series):**
```
Upper Bound = MA(t) + α × σ(t)
Lower Bound = MA(t) - α × σ(t)

Where:
- MA(t) = moving average
- σ(t) = moving standard deviation
- α = sensitivity (typically 2 or 3 for 95% or 99.7% confidence)

If T(t) > Upper_Bound or T(t) < Lower_Bound:
    → Temporal anomaly detected
```

**Autocorrelation (Find periodicity):**
```
R(k) = Σ (T(t) - T̄) × (T(t+k) - T̄) / σ²
       t=1 to n-k

Where:
- k = lag (time shift)
- T̄ = mean of time series
- σ² = variance

If R(k) is high at k=24 hours:
    → Daily periodicity detected
```

---

### B. Spatial Correlation

#### **Purpose:**
Understand spatial relationships between objects, cameras, and zones.

---

#### **Algorithm 3: K-Nearest Neighbors (Spatial Proximity)**

**Purpose:** Find objects near each other in physical space.

**Distance Metric (Euclidean):**
```
d(p₁, p₂) = √[(x₂ - x₁)² + (y₂ - y₁)²]

For 3D (if available):
d(p₁, p₂) = √[(x₂ - x₁)² + (y₂ - y₁)² + (z₂ - z₁)²]
```

**KNN Algorithm:**
```
Input: Query point q, dataset D, k neighbors, radius r
Output: K nearest neighbors within radius r

1. Calculate distances:
   distances = [d(q, p) for p in D]

2. Sort by distance:
   sorted_indices = argsort(distances)

3. Filter by radius:
   neighbors = [p for p in D if d(q, p) ≤ r][:k]

Return: neighbors
```

**KD-Tree Optimization:**
```
Build KD-Tree for fast spatial search:

Complexity:
- Build: O(n log n)
- Query: O(log n) average, O(n) worst case
- Space: O(n)

Better than brute force O(n) for each query
```

**Implementation:**
```python
from sklearn.neighbors import KDTree

# Build spatial index (2D coordinates)
positions = np.array([[obj.x, obj.y] for obj in detections])
tree = KDTree(positions)

# Query: Find objects within 3 meters of person
person_pos = np.array([[person.x, person.y]])
indices = tree.query_radius(person_pos, r=3.0)

nearby_objects = [detections[i] for i in indices[0]]
```

---

#### **Algorithm 4: DBSCAN (Density-Based Clustering)**

**Purpose:** Find clusters of objects (e.g., crowds, parked vehicles).

**Algorithm:**
```
Input: Dataset D, epsilon ε (radius), minPts (minimum points)
Output: Clusters C₁, C₂, ..., Cₖ and noise points

For each point p in D:
    Nε(p) = {q ∈ D | d(p,q) ≤ ε}  // ε-neighborhood

    If |Nε(p)| ≥ minPts:
        p is CORE point
        Create new cluster from Nε(p)
        Expand cluster by adding neighbors' neighbors

    Else if p is in neighborhood of core point:
        p is BORDER point (assign to cluster)

    Else:
        p is NOISE point (outlier)
```

**Distance Threshold Selection:**
```
ε = spatial resolution (e.g., 2 meters for people clustering)
minPts = 3 for 2D data, 4 for 3D data (typical)

For Netra.AI (people clustering):
- ε = 2.0 meters (comfortable interpersonal distance)
- minPts = 3 (at least 3 people to form a crowd)
```

**Silhouette Score (Cluster quality):**
```
For point i in cluster Cᵢ:

a(i) = average distance to other points in Cᵢ
b(i) = min average distance to points in other clusters

s(i) = (b(i) - a(i)) / max(a(i), b(i))

Range: [-1, 1]
- s(i) ≈ 1 → well clustered
- s(i) ≈ 0 → on cluster boundary
- s(i) ≈ -1 → wrongly clustered
```

---

#### **Algorithm 5: Voronoi Diagram (Zone Assignment)**

**Purpose:** Partition space into zones based on camera locations.

**Voronoi Cell Definition:**
```
For camera Cᵢ, its Voronoi cell Vᵢ is:

Vᵢ = {p ∈ R² | d(p, Cᵢ) ≤ d(p, Cⱼ) for all j ≠ i}

In other words: All points closer to Cᵢ than any other camera
```

**Zone Assignment:**
```
For detection at position p = (x, y):

assigned_camera = argmin d(p, Cᵢ)
                  i

Where d(p, Cᵢ) = Euclidean distance
```

**Delaunay Triangulation (dual of Voronoi):**
```
Used to efficiently compute camera adjacency:

Cameras Cᵢ and Cⱼ are adjacent if their Voronoi cells share an edge

This defines the camera graph for track linking
```

---

### C. Object Co-occurrence Analysis

#### **Purpose:**
Discover patterns in which objects appear together.

---

#### **Algorithm 6: Pointwise Mutual Information (PMI)**

**Purpose:** Measure statistical dependence between two object types.

**Probability Definitions:**
```
P(A) = count(frames with object A) / total_frames
P(B) = count(frames with object B) / total_frames
P(A,B) = count(frames with both A and B) / total_frames
```

**PMI Formula:**
```
PMI(A, B) = log₂[P(A,B) / (P(A) × P(B))]

Interpretation:
- PMI > 0 → Objects appear together MORE than if independent
- PMI = 0 → Objects are independent
- PMI < 0 → Objects appear together LESS than expected

PMI in bits:
- PMI = 1 → Objects appear together 2× more than random
- PMI = 2 → 4× more than random
- PMI = 3 → 8× more than random
```

**Normalized PMI (NPMI):**
```
NPMI(A, B) = PMI(A, B) / -log₂(P(A,B))

Range: [-1, 1]
- NPMI = 1 → Perfect positive correlation
- NPMI = 0 → Independent
- NPMI = -1 → Perfect negative correlation (never co-occur)
```

**Implementation:**
```python
def calculate_pmi(object_a, object_b, time_window="1hour"):
    # Count occurrences
    total_frames = get_frame_count(time_window)
    frames_with_a = count_frames_with(object_a, time_window)
    frames_with_b = count_frames_with(object_b, time_window)
    frames_with_both = count_frames_with_both(object_a, object_b, time_window)

    # Probabilities
    p_a = frames_with_a / total_frames
    p_b = frames_with_b / total_frames
    p_ab = frames_with_both / total_frames

    # Avoid log(0)
    if p_a * p_b == 0 or p_ab == 0:
        return 0

    # PMI
    pmi = np.log2(p_ab / (p_a * p_b))

    # NPMI (normalized)
    npmi = pmi / (-np.log2(p_ab))

    return {
        'pmi': pmi,
        'npmi': npmi,
        'p_a': p_a,
        'p_b': p_b,
        'p_ab': p_ab
    }

# Example usage
result = calculate_pmi("person", "car")
# Output: {'pmi': 2.3, 'npmi': 0.65, ...}
# Interpretation: People and cars appear together 2^2.3 = 4.9× more than random
```

---

#### **Algorithm 7: Apriori Algorithm (Frequent Pattern Mining)**

**Purpose:** Find frequent itemsets (object combinations that appear often).

**Support Metric:**
```
support(itemset) = count(transactions containing itemset) / total_transactions

Where transaction = one frame's detections
```

**Apriori Algorithm:**
```
Input: Transactions T, minimum support min_sup
Output: Frequent itemsets L

Step 1: Find frequent 1-itemsets
L₁ = {items i | support({i}) ≥ min_sup}

Step 2: Generate candidate k-itemsets
For k = 2 to max_size:
    Cₖ = generate_candidates(Lₖ₋₁)  // Join step
    Cₖ = prune(Cₖ, Lₖ₋₁)              // Prune step

    For each transaction t in T:
        For each candidate c in Cₖ:
            If c ⊆ t:
                count[c] += 1

    Lₖ = {c ∈ Cₖ | support(c) ≥ min_sup}

Return: L = L₁ ∪ L₂ ∪ ... ∪ Lₖ
```

**Join Step (Generate Candidates):**
```
Join Lₖ₋₁ with itself:

For itemsets I₁, I₂ in Lₖ₋₁:
    If I₁[1:k-2] == I₂[1:k-2]:  // First k-2 items match
        candidate = I₁ ∪ {I₂[k-1]}
        Cₖ.add(candidate)
```

**Prune Step:**
```
For each candidate c in Cₖ:
    For each (k-1)-subset s of c:
        If s ∉ Lₖ₋₁:
            remove c from Cₖ  // Apriori property: all subsets must be frequent
```

**Example:**
```
Transactions (frames):
Frame 1: {person, car, backpack}
Frame 2: {person, bicycle}
Frame 3: {person, car}
Frame 4: {person, car, backpack}
Frame 5: {car}

With min_sup = 0.4 (40%):

L₁ = {person: 0.8, car: 0.8, backpack: 0.4, bicycle: 0.2} → bicycle removed
L₂ = {(person,car): 0.6, (person,backpack): 0.4, (car,backpack): 0.4}
L₃ = {(person,car,backpack): 0.4}

Result: People often appear with cars (60%), sometimes with backpacks (40%)
```

---

#### **Algorithm 8: Association Rules**

**Purpose:** Find if-then relationships (e.g., "if person, then 70% chance of car").

**Confidence Metric:**
```
confidence(A → B) = support(A ∪ B) / support(A)

Example:
confidence(person → car) = support({person, car}) / support({person})
                         = 0.6 / 0.8 = 0.75

Interpretation: 75% of frames with person also have car
```

**Lift Metric:**
```
lift(A → B) = confidence(A → B) / support(B)
            = support(A ∪ B) / (support(A) × support(B))

Interpretation:
- lift = 1 → A and B are independent
- lift > 1 → A and B appear together more than random (positive correlation)
- lift < 1 → A and B appear together less than random (negative correlation)
```

**Conviction Metric:**
```
conviction(A → B) = (1 - support(B)) / (1 - confidence(A → B))

Interpretation:
- conviction = 1 → independent
- conviction > 1 → strong rule
- conviction → ∞ → B always appears when A appears
```

**Rule Generation:**
```
Input: Frequent itemsets L, minimum confidence min_conf
Output: Association rules R

For each frequent itemset l in L where |l| ≥ 2:
    For each non-empty subset s of l:
        rule = s → (l - s)
        conf = support(l) / support(s)

        If conf ≥ min_conf:
            lift = conf / support(l - s)

            R.add({
                'rule': rule,
                'confidence': conf,
                'lift': lift,
                'support': support(l)
            })

Return: R sorted by lift (descending)
```

**Implementation:**
```python
from mlxtend.frequent_patterns import apriori, association_rules
import pandas as pd

# Prepare one-hot encoded data
# Each row = one frame, columns = object types
data = pd.DataFrame({
    'person': [1, 1, 1, 1, 0],
    'car': [1, 0, 1, 1, 1],
    'backpack': [1, 0, 0, 1, 0],
    'bicycle': [0, 1, 0, 0, 0]
})

# Find frequent itemsets
frequent_itemsets = apriori(data, min_support=0.4, use_colnames=True)

# Generate association rules
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.7)

# Output:
#   antecedents  consequents  support  confidence  lift
# 0    (person)        (car)     0.6        0.75   1.25
# 1 (car, person)  (backpack)     0.4        0.67   1.67
```

---

### D. Behavioral Analysis

#### **Purpose:**
Detect abnormal or suspicious behavior patterns.

---

#### **Algorithm 9: Z-Score (Statistical Anomaly Detection)**

**Purpose:** Detect values that deviate significantly from normal distribution.

**Z-Score Formula:**
```
z = (x - μ) / σ

Where:
- x = observed value
- μ = population mean
- σ = population standard deviation

Interpretation (assuming normal distribution):
- |z| < 1 → within 1 std dev (68% of data) → normal
- |z| < 2 → within 2 std dev (95% of data) → acceptable
- |z| < 3 → within 3 std dev (99.7% of data) → unusual
- |z| ≥ 3 → beyond 3 std dev (0.3% of data) → anomaly
```

**Modified Z-Score (Robust to Outliers):**
```
Modified z-score = 0.6745 × (x - x̃) / MAD

Where:
- x̃ = median (more robust than mean)
- MAD = Median Absolute Deviation = median(|xi - x̃|)
- 0.6745 = constant for normal distribution

Threshold: |modified z-score| > 3.5 → anomaly
```

**Implementation for Speed Anomaly:**
```python
def detect_speed_anomaly(current_speed, camera_id, hour_of_day):
    # Get historical speeds for same camera and time of day
    historical_speeds = db.query(
        camera=camera_id,
        hour=hour_of_day,
        last_30_days=True
    )

    # Calculate statistics
    mean_speed = np.mean(historical_speeds)
    std_speed = np.std(historical_speeds)
    median_speed = np.median(historical_speeds)
    mad = np.median(np.abs(historical_speeds - median_speed))

    # Z-score
    z_score = (current_speed - mean_speed) / std_speed

    # Modified Z-score (more robust)
    modified_z = 0.6745 * (current_speed - median_speed) / mad

    # Classify
    if abs(modified_z) > 3.5:
        severity = "high" if abs(modified_z) > 5 else "medium"
        return {
            'anomaly': True,
            'severity': severity,
            'z_score': z_score,
            'modified_z_score': modified_z,
            'expected_range': [median_speed - 3*mad, median_speed + 3*mad]
        }

    return {'anomaly': False}
```

---

#### **Algorithm 10: Exponentially Weighted Moving Average (EWMA)**

**Purpose:** Smooth time series and detect anomalies with trend awareness.

**EWMA Formula:**
```
EWMA_t = α × x_t + (1 - α) × EWMA_{t-1}

Where:
- x_t = current observation
- α = smoothing factor (0 < α < 1)
- α = 0.2 → more smoothing (slow to react)
- α = 0.8 → less smoothing (fast to react)
```

**Variance Estimation:**
```
Var_t = α × (x_t - EWMA_t)² + (1 - α) × Var_{t-1}

StdDev_t = √Var_t
```

**Control Limits (Anomaly Detection):**
```
Upper Control Limit = EWMA_t + L × StdDev_t
Lower Control Limit = EWMA_t - L × StdDev_t

Where L = 3 (for 99.7% confidence)

If x_t > UCL or x_t < LCL:
    → Anomaly detected
```

**Implementation:**
```python
class EWMADetector:
    def __init__(self, alpha=0.2, L=3):
        self.alpha = alpha
        self.L = L
        self.ewma = None
        self.var = None

    def update(self, x):
        if self.ewma is None:
            # Initialize
            self.ewma = x
            self.var = 0
            return {'anomaly': False}

        # Update EWMA
        self.ewma = self.alpha * x + (1 - self.alpha) * self.ewma

        # Update variance
        self.var = self.alpha * (x - self.ewma)**2 + (1 - self.alpha) * self.var

        # Standard deviation
        std = np.sqrt(self.var)

        # Control limits
        ucl = self.ewma + self.L * std
        lcl = self.ewma - self.L * std

        # Check for anomaly
        if x > ucl or x < lcl:
            return {
                'anomaly': True,
                'value': x,
                'expected': self.ewma,
                'ucl': ucl,
                'lcl': lcl
            }

        return {'anomaly': False}

# Usage
detector = EWMADetector(alpha=0.2, L=3)
for count in hourly_person_counts:
    result = detector.update(count)
    if result['anomaly']:
        alert(f"Unusual traffic: {result}")
```

---

#### **Algorithm 11: Isolation Forest**

**Purpose:** ML-based anomaly detection using ensemble of isolation trees.

**Core Idea:**
- Anomalies are "few and different"
- They are easier to isolate (fewer splits needed in tree)
- Normal points require more splits to isolate

**Path Length:**
```
h(x) = path length to isolate point x

For normal point: h(x) is large (deep in tree)
For anomaly: h(x) is small (isolated quickly)
```

**Anomaly Score:**
```
s(x, n) = 2^(-E[h(x)] / c(n))

Where:
- E[h(x)] = average path length over all trees
- c(n) = average path length for BST of n samples
- c(n) = 2H(n-1) - 2(n-1)/n
- H(n) = ln(n) + 0.5772 (Euler's constant)

Interpretation:
- s ≈ 1 → anomaly
- s ≈ 0.5 → normal
- s ≈ 0 → definitenormal (very safe)

Threshold: s > 0.6 → classify as anomaly
```

**Implementation:**
```python
from sklearn.ensemble import IsolationForest

# Feature extraction for behavioral analysis
def extract_behavior_features(track):
    return [
        track.avg_speed,              # Average speed
        track.max_speed,               # Maximum speed
        track.total_distance,          # Total distance traveled
        track.dwell_time,              # Time spent stationary
        track.direction_changes,       # Number of direction changes
        len(track.zones_visited),      # Number of zones visited
        track.time_of_day,             # Hour of day (0-23)
        track.day_of_week              # Day of week (0-6)
    ]

# Train on normal behavior (historical data)
normal_tracks = get_tracks(last_30_days=True, exclude_anomalies=True)
X_train = np.array([extract_behavior_features(t) for t in normal_tracks])

# Train Isolation Forest
clf = IsolationForest(
    contamination=0.1,    # Expected % of anomalies (10%)
    n_estimators=100,     # Number of trees
    max_samples=256,      # Samples per tree
    random_state=42
)
clf.fit(X_train)

# Detect anomalies in new tracks
new_track = current_track
features = extract_behavior_features(new_track)

# Predict
anomaly_score = clf.decision_function([features])[0]
is_anomaly = clf.predict([features])[0] == -1

# Interpret score
# Score range: typically [-0.5, 0.5]
# More negative = more anomalous
normalized_score = 1 / (1 + np.exp(anomaly_score))  # Sigmoid to [0,1]

if is_anomaly:
    severity = "high" if normalized_score > 0.8 else "medium"
    alert({
        'anomaly': True,
        'severity': severity,
        'score': normalized_score,
        'features': features
    })
```

---

#### **Algorithm 12: Sliding Window Analysis**

**Purpose:** Detect patterns and anomalies over time windows.

**Window Definition:**
```
Window W_t = [t - w, t]

Where:
- w = window size (e.g., 60 seconds)
- t = current time
```

**Sliding Window:**
```
Step size s = stride (e.g., 10 seconds)

Windows:
W₁ = [t₀, t₀ + w]
W₂ = [t₀ + s, t₀ + s + w]
W₃ = [t₀ + 2s, t₀ + 2s + w]
...
```

**Feature Extraction per Window:**
```
For window W:
    features = {
        mean_speed: mean([p.speed for p in W]),
        max_speed: max([p.speed for p in W]),
        direction_variance: var([p.direction for p in W]),
        position_entropy: H([p.zone for p in W]),
        object_count: len(unique_objects(W)),
        dwell_time: sum([p.stationary_time for p in W])
    }
```

**Entropy (Measure of Unpredictability):**
```
H(X) = -Σ p(xi) × log₂(p(xi))
       i

Where:
- p(xi) = probability of zone i
- Higher entropy → more random movement
- Lower entropy → predictable/focused movement

Example (zone visits in window):
Zones: [A, A, A, B] → H = -0.75×log₂(0.75) - 0.25×log₂(0.25) = 0.81 bits
Zones: [A, B, C, D] → H = -4×(0.25×log₂(0.25)) = 2.0 bits (more random)
```

**Change Point Detection:**
```
Compare consecutive windows W_t and W_{t+1}:

distance = Σ |feature_i(W_t) - feature_i(W_{t+1})|
           i

If distance > threshold:
    → Behavior change detected at time t
```

**Implementation:**
```python
def sliding_window_analysis(track, window_size=60, stride=10):
    """
    Analyze track using sliding windows

    Args:
        track: List of positions with timestamps
        window_size: Window duration in seconds
        stride: Step size in seconds

    Returns:
        List of window analyses
    """
    results = []

    start_time = track[0].timestamp
    end_time = track[-1].timestamp

    current_time = start_time
    while current_time + window_size <= end_time:
        # Extract window
        window = [
            p for p in track
            if current_time <= p.timestamp < current_time + window_size
        ]

        if len(window) < 3:  # Skip if too few points
            current_time += stride
            continue

        # Extract features
        speeds = [p.speed for p in window]
        zones = [p.zone for p in window]

        features = {
            'timestamp': current_time,
            'mean_speed': np.mean(speeds),
            'max_speed': np.max(speeds),
            'std_speed': np.std(speeds),
            'zone_entropy': calculate_entropy(zones),
            'unique_zones': len(set(zones)),
            'dwell_ratio': sum(1 for s in speeds if s < 0.1) / len(speeds)
        }

        # Compare with baseline
        baseline = get_baseline_features(track.camera_id, track.hour_of_day)
        anomaly_score = 0

        for key in features:
            if key in baseline:
                z = abs(features[key] - baseline[key]['mean']) / baseline[key]['std']
                if z > 2:  # More than 2 std dev
                    anomaly_score += z

        features['anomaly_score'] = anomaly_score
        features['is_anomaly'] = anomaly_score > 5  # Threshold

        results.append(features)
        current_time += stride

    return results

def calculate_entropy(values):
    """Shannon entropy of value distribution"""
    from collections import Counter
    counts = Counter(values)
    total = len(values)

    entropy = 0
    for count in counts.values():
        p = count / total
        entropy -= p * np.log2(p)

    return entropy
```

---

## 3. Data Processing Algorithms

### Algorithm 13: MinHash + LSH (Locality Sensitive Hashing)

**Purpose:** Fast approximate similarity search for event descriptions.

**MinHash Algorithm:**

**Problem:** Computing Jaccard similarity for all pairs is expensive (O(n²))

**Jaccard Similarity:**
```
J(A, B) = |A ∩ B| / |A ∪ B|

Where A, B are sets of shingles (n-grams)

Example:
Text A: "person entered building"
Text B: "person exited building"

Shingles (2-grams):
A = {pe, er, rs, so, on, en, nt, te, er, re, ed, bu, ui, il, ld, di, in, ng}
B = {pe, er, rs, so, on, ex, xi, it, te, ed, bu, ui, il, ld, di, in, ng}

J(A,B) = |{pe,er,rs,so,on,te,ed,bu,ui,il,ld,di,in,ng}| / |all unique shingles|
       = 14 / 22 = 0.636
```

**MinHash Signature:**
```
For each hash function hi:
    MinHash_i(A) = min{hi(x) | x ∈ A}

Signature(A) = [MinHash_1(A), MinHash_2(A), ..., MinHash_k(A)]

Property:
P(MinHash_i(A) = MinHash_i(B)) = J(A, B)

With k hash functions:
Estimated J(A,B) = (# of matching MinHash values) / k
```

**LSH (Locality Sensitive Hashing):**
```
Organize MinHash signatures into bands:

Signature = [h1, h2, h3, h4, h5, h6] (k=6)
Bands = 2, Rows per band = 3

Band 1: [h1, h2, h3]
Band 2: [h4, h5, h6]

Hash each band independently.
If two items hash to same bucket in ANY band → candidate pair

Probability of being candidate:
P = 1 - (1 - s^r)^b

Where:
- s = Jaccard similarity
- r = rows per band
- b = number of bands

Tune (b,r) to get desired threshold
```

**Implementation:**
```python
from datasketch import MinHash, MinHashLSH

# Initialize LSH index
lsh = MinHashLSH(threshold=0.7, num_perm=128)

# Index event descriptions
for event_id, description in events:
    # Create MinHash
    m = MinHash(num_perm=128)

    # Add shingles (words for simplicity)
    for word in description.split():
        m.update(word.encode('utf8'))

    # Insert into LSH index
    lsh.insert(event_id, m)

# Query similar events
query_desc = "person entered restricted area"
query_minhash = MinHash(num_perm=128)
for word in query_desc.split():
    query_minhash.update(word.encode('utf8'))

# Get candidate similar events (fast!)
similar_event_ids = lsh.query(query_minhash)

# Compute exact Jaccard for candidates only
for event_id in similar_event_ids:
    exact_similarity = compute_jaccard(query_desc, events[event_id])
```

---

### Algorithm 14: TF-IDF (Term Frequency-Inverse Document Frequency)

**Purpose:** Weight importance of words in event descriptions for search.

**Term Frequency:**
```
TF(word, doc) = count(word in doc) / total_words_in_doc

Variant (log normalization):
TF(word, doc) = 1 + log(count(word in doc))
```

**Inverse Document Frequency:**
```
IDF(word) = log(N / df(word))

Where:
- N = total number of documents
- df(word) = number of documents containing word

Variant (smooth IDF):
IDF(word) = log((N + 1) / (df(word) + 1)) + 1
```

**TF-IDF Score:**
```
TF-IDF(word, doc) = TF(word, doc) × IDF(word)

High TF-IDF means:
- Word appears frequently in this document (high TF)
- Word is rare across all documents (high IDF)
- → Distinctive word for this document
```

**Cosine Similarity for Documents:**
```
similarity(doc1, doc2) = cos(θ) = (v1 · v2) / (||v1|| × ||v2||)

Where:
- v1, v2 = TF-IDF vectors
- ||v|| = L2 norm = √(Σ vi²)

Range: [0, 1] for TF-IDF vectors
```

**Implementation:**
```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Event descriptions
descriptions = [
    "person entered main entrance",
    "vehicle parked in restricted zone",
    "person detected near exit door",
    "multiple people gathered in lobby",
    "person carrying backpack entered building"
]

# Create TF-IDF matrix
vectorizer = TfidfVectorizer(
    max_features=1000,     # Limit vocabulary
    ngram_range=(1, 2),    # Unigrams and bigrams
    stop_words='english'   # Remove common words
)

tfidf_matrix = vectorizer.fit_transform(descriptions)

# Query
query = "person entered building with bag"
query_vector = vectorizer.transform([query])

# Compute similarities
similarities = cosine_similarity(query_vector, tfidf_matrix)[0]

# Get top matches
top_indices = np.argsort(similarities)[::-1][:3]

for idx in top_indices:
    print(f"Similarity: {similarities[idx]:.3f} - {descriptions[idx]}")

# Output:
# Similarity: 0.712 - person carrying backpack entered building
# Similarity: 0.524 - person entered main entrance
# Similarity: 0.301 - person detected near exit door
```

---

## 4. Mathematical Formulas Reference

### Distance Metrics

#### **Euclidean Distance:**
```
d_E(p, q) = √(Σ (pi - qi)²)
             i=1 to n

2D: d = √((x₂-x₁)² + (y₂-y₁)²)
3D: d = √((x₂-x₁)² + (y₂-y₁)² + (z₂-z₁)²)
```

#### **Manhattan Distance:**
```
d_M(p, q) = Σ |pi - qi|
            i=1 to n

2D: d = |x₂-x₁| + |y₂-y₁|
```

#### **Cosine Distance:**
```
d_cos(A, B) = 1 - cos(θ) = 1 - (A·B)/(||A|| × ||B||)

Range: [0, 2]
```

#### **Mahalanobis Distance:**
```
d_M(x, μ) = √((x - μ)ᵀ × Σ⁻¹ × (x - μ))

Where:
- μ = mean vector
- Σ = covariance matrix

Accounts for correlations between variables
```

---

### Similarity Metrics

#### **Cosine Similarity:**
```
cos(θ) = (A · B) / (||A|| × ||B||)
       = Σ(Ai × Bi) / (√(ΣAi²) × √(ΣBi²))

Range: [-1, 1]
For non-negative vectors: [0, 1]
```

#### **Jaccard Similarity:**
```
J(A, B) = |A ∩ B| / |A ∪ B|

Range: [0, 1]
```

#### **Pearson Correlation:**
```
r(X, Y) = cov(X,Y) / (σ_X × σ_Y)
        = Σ((Xi - X̄)(Yi - Ȳ)) / √(Σ(Xi - X̄)² × Σ(Yi - Ȳ)²)

Range: [-1, 1]
```

---

### Statistical Measures

#### **Mean (μ):**
```
μ = (1/n) × Σ xi
             i=1 to n
```

#### **Variance (σ²):**
```
σ² = (1/n) × Σ (xi - μ)²
              i=1 to n
```

#### **Standard Deviation (σ):**
```
σ = √(variance) = √((1/n) × Σ (xi - μ)²)
```

#### **Covariance:**
```
cov(X,Y) = (1/n) × Σ (xi - X̄)(yi - Ȳ)
                    i=1 to n
```

#### **Correlation Coefficient:**
```
ρ(X,Y) = cov(X,Y) / (σ_X × σ_Y)
```

---

### Information Theory

#### **Entropy (Shannon):**
```
H(X) = -Σ p(xi) × log₂(p(xi))
       i

Measured in bits
```

#### **Cross-Entropy:**
```
H(p, q) = -Σ p(xi) × log(q(xi))
           i

Used in classification loss
```

#### **KL-Divergence:**
```
D_KL(P || Q) = Σ p(xi) × log(p(xi) / q(xi))
                i

Measures difference between distributions
```

#### **Mutual Information:**
```
I(X; Y) = Σ  Σ p(x,y) × log(p(x,y) / (p(x) × p(y)))
          x  y

Measures dependence between variables
```

---

### Activation Functions

#### **Sigmoid:**
```
σ(x) = 1 / (1 + e^(-x))

Range: (0, 1)
Derivative: σ'(x) = σ(x) × (1 - σ(x))
```

#### **ReLU (Rectified Linear Unit):**
```
ReLU(x) = max(0, x) = {x if x > 0, 0 otherwise}

Derivative: ReLU'(x) = {1 if x > 0, 0 otherwise}
```

#### **Softmax:**
```
softmax(zi) = e^(zi) / Σ e^(zj)
                       j=1 to K

Converts logits to probabilities
Σ softmax(zi) = 1
```

---

### Loss Functions

#### **Mean Squared Error (MSE):**
```
MSE = (1/n) × Σ (yi - ŷi)²
               i=1 to n

Used for regression
```

#### **Cross-Entropy Loss (Binary):**
```
L = -[y × log(ŷ) + (1-y) × log(1-ŷ)]

Used for binary classification
```

#### **Cross-Entropy Loss (Multi-class):**
```
L = -Σ yi × log(ŷi)
     i=1 to C

Where C = number of classes
```

---

## 5. Implementation Architecture

### Overall Algorithm Flow in Netra.AI

**IMPORTANT:** Two separate pipelines - Data Ingestion (continuous) and Query Processing (on-demand)

---

#### **Pipeline 1: DATA INGESTION (Continuous - Real-time)**

This runs 24/7, processing video frames and storing detections.

```
Camera Feeds (RTSP/IP Webcam)
    ↓
┌─────────────────────────────────────────┐
│ YOLOv10 Detection                       │
│ - Detect objects frame-by-frame        │
│ - Output: bounding boxes + classes     │
│ - Algorithms: CNN, IoU, NMS             │
└─────────────────────────────────────────┘
    ↓
┌─────────────────────────────────────────┐
│ DeepSORT Tracking                       │
│ - Assign track IDs                      │
│ - Kalman filter motion prediction       │
│ - CNN appearance features               │
│ - Hungarian algorithm matching          │
│ - Output: tracks with unique IDs        │
└─────────────────────────────────────────┘
    ↓
┌─────────────────────────────────────────┐
│ Basic Data Enrichment (Backend)         │
│ - Generate timestamps                   │
│ - Calculate basic metrics (speed, etc)  │
│ - Create template-based NL description  │
│ - Extract bounding box center coords    │
│ - Assign camera/zone info               │
└─────────────────────────────────────────┘
    ↓
┌─────────────────────────────────────────┐
│ STORAGE (OpenSearch + ChromaDB)         │
│                                         │
│ OpenSearch stores:                      │
│ - Raw detection data                    │
│ - Track IDs and paths                   │
│ - Timestamps                            │
│ - Camera/zone info                      │
│ - Basic NL descriptions                 │
│                                         │
│ ChromaDB stores:                        │
│ - Vector embeddings of descriptions     │
│ - For semantic search (RAG)             │
└─────────────────────────────────────────┘
    ↑
    │ ALL DATA STORED HERE
    │ (No correlation yet - just raw detections + tracks)
```

**Key Point:** MCP is NOT in this pipeline! Data flows directly to storage.

---

#### **Pipeline 2: QUERY PROCESSING (On-demand - When user asks)**

This runs only when user makes a query via conversational interface.

```
User asks: "Show me all people in the last hour"
    ↓
┌─────────────────────────────────────────┐
│ LLM (Ollama - Llama 3.3 / Qwen 2.5)    │
│ - Receives user query                   │
│ - Decides which MCP tools to call       │
│ - Formulates tool parameters            │
└─────────────────────────────────────────┘
    ↓
┌─────────────────────────────────────────────────────────────┐
│ MCP SERVER (Tool Execution Layer)                           │
│                                                              │
│ Tool: get_detections(time="last 1 hour", class="person")   │
│    ↓                                                         │
│ ┌─────────────────────────────────────────────────────┐    │
│ │ Step 1: FETCH from OpenSearch                       │    │
│ │ - Query OpenSearch for matching records             │    │
│ │ - Retrieve raw detections + tracks                  │    │
│ │ - Time filtering, class filtering                   │    │
│ └─────────────────────────────────────────────────────┘    │
│    ↓                                                         │
│ ┌─────────────────────────────────────────────────────┐    │
│ │ Step 2: CORRELATION & ENRICHMENT (Backend logic)    │    │
│ │                                                      │    │
│ │ Temporal Correlation:                               │    │
│ │ - Link tracks across cameras (Hungarian)            │    │
│ │ - Find journey paths                                │    │
│ │ - Calculate dwell times                             │    │
│ │                                                      │    │
│ │ Spatial Correlation:                                │    │
│ │ - KNN proximity search (who's near whom)           │    │
│ │ - DBSCAN clustering (find crowds)                   │    │
│ │ - Voronoi zone assignment                           │    │
│ │                                                      │    │
│ │ Co-occurrence Analysis:                             │    │
│ │ - PMI calculation (what appears together)           │    │
│ │ - Apriori patterns                                  │    │
│ │ - Association rules                                 │    │
│ │                                                      │    │
│ │ Behavioral Analysis:                                │    │
│ │ - Z-score anomaly detection                         │    │
│ │ - EWMA trend analysis                               │    │
│ │ - Isolation forest scoring                          │    │
│ │ - Sliding window patterns                           │    │
│ │                                                      │    │
│ │ Data Enrichment:                                    │    │
│ │ - Build knowledge graph on-the-fly                  │    │
│ │ - Generate rich semantic metadata                   │    │
│ │ - Pre-compute aggregations (counts, summaries)      │    │
│ │ - Create detailed NL descriptions                   │    │
│ └─────────────────────────────────────────────────────┘    │
│    ↓                                                         │
│ ┌─────────────────────────────────────────────────────┐    │
│ │ Step 3: RETURN ENRICHED DATA                        │    │
│ │                                                      │    │
│ │ Returns to LLM:                                     │    │
│ │ {                                                    │    │
│ │   "total_count": 47,                                │    │
│ │   "detections": [...],                              │    │
│ │   "correlations": {                                 │    │
│ │     "people_in_groups": 3,                          │    │
│ │     "solo_individuals": 44,                         │    │
│ │     "unusual_behaviors": 2                          │    │
│ │   },                                                 │    │
│ │   "summary": "47 people detected. Peak at 2:30 PM", │    │
│ │   "knowledge_graph": {...}                          │    │
│ │ }                                                    │    │
│ └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
    ↓
┌─────────────────────────────────────────┐
│ LLM (Ollama)                            │
│ - Receives enriched, correlated data    │
│ - Generates natural language response   │
│ - Formats answer for user               │
└─────────────────────────────────────────┘
    ↓
┌─────────────────────────────────────────┐
│ User receives answer:                   │
│                                         │
│ "I found 47 people in the last hour.   │
│ Most activity was at 2:30 PM with 12   │
│ people. There were 3 groups of people   │
│ and 2 individuals showed unusual        │
│ loitering behavior near the entrance."  │
└─────────────────────────────────────────┘
```

---

### Key Architecture Principles

#### ✅ **Data Ingestion (Always Running):**
1. YOLO detects objects
2. DeepSORT tracks objects
3. Basic enrichment (timestamps, coords, simple descriptions)
4. **STORE EVERYTHING in OpenSearch** ← No correlation yet!
5. Store embeddings in ChromaDB for RAG

#### ✅ **Query Processing (On-demand):**
1. User asks question
2. LLM decides which MCP tools to call
3. **MCP tools fetch from OpenSearch**
4. **MCP tools do correlation/enrichment in real-time**
5. MCP returns enriched data to LLM
6. LLM generates natural language answer

---

### Why This Architecture?

**Separation of Concerns:**
- ✅ **Ingestion is fast** - just detect, track, store (no heavy processing)
- ✅ **Storage is complete** - all raw data preserved for any future query
- ✅ **Correlation is on-demand** - only compute what's needed for current query
- ✅ **Scalable** - can add new correlation algorithms without reprocessing stored data
- ✅ **Flexible** - different queries can use different correlation strategies

**MCP Role:**
- **NOT a data pipeline component** (not between DeepSORT and storage)
- **IS a query-time processing layer** (between storage and LLM)
- Acts as **smart middleware** that:
  - Fetches relevant data from OpenSearch
  - Applies correlation algorithms on-the-fly
  - Enriches data with computed insights
  - Returns structured + semantic data to LLM

**OpenSearch Role:**
- **Single source of truth** for all detection data
- Stores raw detections, tracks, timestamps, metadata
- Queried by MCP tools when user asks questions
- Historical data accumulated over time

---

### Data Flow Summary

```
INGESTION:  Camera → YOLO → DeepSORT → [Basic Enrichment] → OpenSearch
                                                                ↓
                                                          (Stores everything)
                                                                ↓
QUERY:      User → LLM → MCP Tools → [Fetch from OpenSearch] → [Correlation] → LLM → User
                                ↑_______________________________|
                                      (Query-time processing)
```

---

### Algorithm Complexity Summary

| Algorithm | Time Complexity | Space Complexity | Use Case |
|-----------|----------------|------------------|----------|
| YOLOv10 | O(1) per frame | O(1) | Object detection |
| Kalman Filter | O(n) | O(n²) | Motion prediction |
| Hungarian | O(n³) | O(n²) | Assignment matching |
| KNN (brute) | O(n) per query | O(n) | Proximity search |
| KNN (KD-tree) | O(log n) avg | O(n) | Proximity search |
| DBSCAN | O(n log n) | O(n) | Clustering |
| PMI | O(1) | O(1) | Co-occurrence |
| Apriori | O(2^n) worst | O(n) | Pattern mining |
| Z-score | O(1) | O(1) | Anomaly detection |
| EWMA | O(1) | O(1) | Trend analysis |
| Isolation Forest | O(t × n log n) | O(t × n) | Anomaly detection |
| MinHash/LSH | O(k) build, O(1) query | O(n × k) | Fast similarity |
| TF-IDF | O(n × m) | O(n × m) | Text search |

Where:
- n = number of objects/tracks
- m = vocabulary size
- k = number of hash functions
- t = number of trees

---

## 6. Algorithm Selection Justification

### Why These Algorithms?

#### **YOLOv10**
- ✅ State-of-the-art real-time detection
- ✅ No NMS → 46% faster than YOLOv9
- ✅ 30+ FPS on edge devices
- ✅ Pre-trained on COCO (80 classes)
- ⚠️ GPU recommended but works on CPU

**Alternative considered:** YOLO-NAS, Faster R-CNN
**Why YOLO chosen:** Best speed/accuracy tradeoff for real-time

---

#### **DeepSORT**
- ✅ Proven tracking algorithm (widely used)
- ✅ Combines motion + appearance
- ✅ Handles occlusion well
- ✅ Built-in re-identification
- ⚠️ Short-term re-ID only (minutes)

**Alternative considered:** ByteTrack, StrongSORT
**Why DeepSORT:** Balance of simplicity and performance

---

#### **Kalman Filter**
- ✅ Optimal for linear motion
- ✅ Fast (O(n) per update)
- ✅ Handles noisy measurements
- ✅ Standard in tracking
- ⚠️ Assumes linear motion

**Alternative considered:** Particle Filter, Extended Kalman Filter
**Why Kalman:** Most efficient for our use case

---

#### **Hungarian Algorithm**
- ✅ Optimal assignment solution
- ✅ Handles many-to-many matching
- ✅ Well-tested implementation
- ⚠️ O(n³) complexity

**Alternative considered:** Greedy matching, Auction algorithm
**Why Hungarian:** Guarantees optimal solution

---

#### **PMI for Co-occurrence**
- ✅ Simple and interpretable
- ✅ O(1) computation
- ✅ Well-understood in NLP
- ✅ Works with sparse data

**Alternative considered:** Chi-squared, Mutual Information
**Why PMI:** Most intuitive for explaining to users

---

#### **Isolation Forest**
- ✅ Unsupervised (no labeled anomalies needed)
- ✅ Handles high-dimensional data
- ✅ Fast training and inference
- ✅ Works with complex patterns

**Alternative considered:** One-Class SVM, Autoencoders
**Why Isolation Forest:** Best balance of performance and simplicity

---

#### **TF-IDF + Cosine Similarity**
- ✅ Industry standard for text search
- ✅ Fast and interpretable
- ✅ Works well with RAG
- ✅ Sparse vectors (memory efficient)

**Alternative considered:** BM25, BERT embeddings
**Why TF-IDF:** Simple, fast, good enough for event descriptions

---

## 7. References and Further Reading

### Academic Papers

1. **YOLOv10:** Wang, A., et al. (2024). "YOLOv10: Real-Time End-to-End Object Detection." NeurIPS 2024.

2. **DeepSORT:** Wojke, N., et al. (2017). "Simple Online and Realtime Tracking with a Deep Association Metric." ICIP 2017.

3. **Kalman Filter:** Kalman, R.E. (1960). "A New Approach to Linear Filtering and Prediction Problems." Journal of Basic Engineering.

4. **Hungarian Algorithm:** Kuhn, H.W. (1955). "The Hungarian Method for the Assignment Problem." Naval Research Logistics Quarterly.

5. **Isolation Forest:** Liu, F.T., et al. (2008). "Isolation Forest." ICDM 2008.

6. **PMI:** Church, K.W., Hanks, P. (1990). "Word Association Norms, Mutual Information, and Lexicography." Computational Linguistics.

7. **Apriori:** Agrawal, R., Srikant, R. (1994). "Fast Algorithms for Mining Association Rules." VLDB 1994.

8. **MinHash/LSH:** Broder, A.Z. (1997). "On the resemblance and containment of documents." SEQUENCES 1997.

9. **TF-IDF:** Salton, G., McGill, M.J. (1986). "Introduction to Modern Information Retrieval."

10. **DBSCAN:** Ester, M., et al. (1996). "A Density-Based Algorithm for Discovering Clusters." KDD 1996.

---

### Online Resources

- **YOLOv10 Documentation:** https://docs.ultralytics.com/models/yolov10/
- **DeepSORT Implementation:** https://github.com/nwojke/deep_sort
- **scikit-learn Documentation:** https://scikit-learn.org/
- **Kalman Filter Tutorial:** https://www.kalmanfilter.net/
- **Isolation Forest Paper:** https://cs.nju.edu.cn/zhouzh/zhouzh.files/publication/icdm08b.pdf

---

**END OF TECHNICAL DOCUMENTATION**

---

**Document Version:** 1.0
**Last Updated:** January 2026
**Prepared for:** Netra.AI (नेत्र.AI) Final Year Project
**Total Algorithms Documented:** 14
**Total Mathematical Formulas:** 50+
