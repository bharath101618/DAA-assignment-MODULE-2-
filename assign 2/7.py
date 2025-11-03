import math

# Step 1: Find distance between two points
def distance(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)

# Step 2: Simple brute-force method for small number of points
def brute_force(points):
    min_dist = float('inf')
    pair = ()
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            d = distance(points[i], points[j])
            if d < min_dist:
                min_dist = d
                pair = (points[i], points[j])
    return min_dist, pair

# Step 3: Divide and Conquer function
def closest_pair(points):
    # Base case: when there are 3 or fewer points
    if len(points) <= 3:
        return brute_force(points)

    # Step 4: Divide into left and right halves
    mid = len(points) // 2
    left = points[:mid]
    right = points[mid:]

    # Step 5: Recursively find closest pairs in both halves
    d_left, pair_left = closest_pair(left)
    d_right, pair_right = closest_pair(right)

    # Step 6: Find smaller of the two distances
    if d_left < d_right:
        d_min = d_left
        best_pair = pair_left
    else:
        d_min = d_right
        best_pair = pair_right

    # Step 7: Find points near the dividing line
    mid_x = points[mid][0]
    strip = [p for p in points if abs(p[0] - mid_x) < d_min]

    # Step 8: Check nearby points in the strip
    strip.sort(key=lambda x: x[1])  # sort by y
    for i in range(len(strip)):
        for j in range(i + 1, len(strip)):
            if (strip[j][1] - strip[i][1]) >= d_min:
                break
            d = distance(strip[i], strip[j])
            if d < d_min:
                d_min = d
                best_pair = (strip[i], strip[j])

    return d_min, best_pair

# Step 9: Input points
points = [(2, 3), (12, 30), (5, 1), (3, 4), (12, 10), (40, 50)]
points.sort()  # sort by x-coordinate

# Step 10: Find closest pair
min_dist, closest_points = closest_pair(points)

# Step 11: Output
print("Closest points:", closest_points)
print("Minimum distance:", min_dist)
