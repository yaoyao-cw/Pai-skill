# Empire Rank Timeline · 帝国排行时间轴

A 24-second, 30 fps comparison of five selected empires. The visual reference is Cottereau’s [100 Largest Empires in History](https://www.youtube.com/watch?v=sPeRba-dZj4).

## Picture and motion

- Open on heavy white capitals across charcoal, an uninterrupted blue ocean, pale coastlines and the Umayyad territories in coral. Omit the thumbnail’s black player margins.
- At 2.0, 5.8, 10.2, 14.6 and 19.2 seconds, land on a new peak year. A front-facing Three.js orthographic camera pans and pushes across the Canvas map. Each local place name anchors the viewer geographically.
- Match the map fill to its bar. Rank only the entries revealed so far, on one fixed scale in millions of km². Open a slot, stamp the name and lifespan beside the value, then extend the bar. The rail advances by observation, with equal space for each milestone.
- In landscape, place the standings to the right. In portrait, stack the map above them and shorten it as the list grows. Keep the year rail below both.
- Use the renderer’s `docu_drone` bed. A whoosh leads each change, an impact marks the year and a short stamp lands as the bar settles.

## Map and data

The demo embeds simplified public-domain [Natural Earth land and lake outlines at 1:50m](https://www.naturalearthdata.com/downloads/50m-physical-vectors/). The historical masks are hand-drawn approximations clipped to land. The bars use [published peak-area estimates](https://en.wikipedia.org/wiki/List_of_largest_empires#Empires_at_their_greatest_extent) independently of the projection. The 1309 snapshot groups the [Mongol successor khanates](https://thewheeleratlas.com/topics/mongol-empire). The British span follows the [1583–1997 Oxford timeline](https://moodle2.units.it/pluginfile.php/445225/mod_resource/content/1/British%20empire%201583%20-%201997%20-%20Oxford%20Reference.pdf).

Edit `peaks` in chronological order. Each record holds a cue in seconds, a lifespan, a peak year and area, a fill, camera framing, a city and SVG path commands in longitude and latitude. The stage derives rank order, chapter boundaries, label cues and percussion from these records.
