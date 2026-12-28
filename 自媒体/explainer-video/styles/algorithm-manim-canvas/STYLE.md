# Algorithm Waves on Canvas · 算法形态渐变画布

[Dijkstra vs A*: Watching Search Waves Collide](demo/index.html) · 24 seconds · 30 fps · `minimal_pad`

## Art direction

The [@Reducible](https://www.youtube.com/@Reducible) references pair fine road lines and luminous yellow marks with large serif type. Draw the city in lavender over a grainy violet wash that falls into deep slate. Leave a dark channel between the banks. Keep the camera overhead so the two bridges stay easy to compare.

## Reading the map

- **S** marks the start and **G** the goal. Numbers on roads give traversal costs. Show selected costs during the race and every cost on the winning route in the closing shot.
- **Periwinkle** follows Dijkstra. **Lemon yellow** follows A*. A bright hollow ring marks a queued node. A filled point counts as visited when it leaves the priority queue. Both counters include S and G.
- The moving contours follow the settled nodes. The dashed line to G represents the straight-line estimate. Dijkstra ranks by accumulated cost *g*. A* ranks by *g + h*, with *h* equal to straight-line distance in map units divided by 18. Each edge costs at least its length divided by 18.

## Choreography

| Seconds | Picture |
| --- | --- |
| 0–3.7 | A golden route crosses the lower bridge. It splits into two traces, then retracts to S. |
| 3.7–10.0 | Each search settles one node every five frames. Dijkstra spreads across the near bank while A* reaches toward G. |
| 10.0–16.9 | A* stops at 39 visits. Its route lights up as Dijkstra continues to 80. |
| 16.9–24 | The city recedes. The two paths coincide, the streets return, and the 12 edge costs appear in sequence. Both paths cost 72. A* visited 41 fewer nodes on this map. |

Keep identical logical coordinates and edge weights in both formats. Place the maps side by side in landscape. Stack them in portrait, moving each formula alongside its heading. Use the same expansion cadence in both views so viewers can compare visit counts directly. The clock illustrates work per visit and does not measure processor time.
