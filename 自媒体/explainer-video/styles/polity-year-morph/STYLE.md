# 142 · Year-by-Year Political Atlas / 版图逐年变形地图

A continuous map shot in the visual language of [Ollie Bye](https://www.youtube.com/@OllieBye). The early caliphates expand from Arabia to Iberia over 90 annual ticks, from 632 to 721 CE. Keep the date and the key fixed so the viewer can follow the advancing green edge.

## Art direction

- **Camera** — Use a north-up orthographic view with a slow push toward the Mediterranean. Landscape opens across Eurasia. Portrait follows the frontier west and pairs the key with a larger inset below the map.
- **Map** — Set saturated political fills against charcoal water and mid-gray land. Use hairline boundaries, muted rivers and small outlined place names. The green stays constant when the dynasty changes in 661.
- **Detail** — Match the dot on the map to the white-rimmed circular inset. Cut between locations before each event. A single ring marks its date. Leave the lower third empty between captions.
- **Timing** — Run at 30 fps for 24 seconds. The date advances every eight frames, accompanied by a soft `data_tick` over `docu_drone`. Both maps use the same fractional year. The last eight frames hold 721 CE.

## Reusing the map

Edit `east`, `west` and `iberia` as dated rows of corresponding longitude and latitude pairs. Keep the point count and order consistent within each sequence. Set `details` for the local views and `milestones` for the captions. Each inset entry gives its first year, name, longitude, latitude, event year and width in degrees.

The embedded coastlines, lakes and rivers are simplified [Natural Earth 1:50m physical vectors](https://www.naturalearthdata.com/downloads/50m-physical-vectors/). The political outlines are illustrative and interpolated between selected dates. Gray land includes areas omitted from this account. Use a dated boundary dataset for quantitative area comparisons.

The chronology draws on [OpenStax on the early caliphates](https://openstax.org/books/world-history-volume-1/pages/11-2-the-arab-islamic-conquests-and-the-first-islamic-states), [The New Cambridge History of Islam](https://almuslih.org/wp-content/uploads/Library/Robinson%2C%20C%20%28ed%29%20-%20The%20New%20Cambridge%20History%20of%20Islam%20%E2%80%93%20Vol%201.pdf#page=230), [UNESCO on Kairouan](https://whc.unesco.org/en/list/499) and the [Historical Atlas of Islam map of the Maghreb and Spain](https://sites.la.utexas.edu/mhc/files/2009/10/14_ruthven_nanji_66-69.pdf#page=2).
