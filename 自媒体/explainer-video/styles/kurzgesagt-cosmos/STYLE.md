# Kurzgesagt Bold Vector Cosmos · Kurzgesagt 高饱和扁平矢量宇宙科普

**A Rainbow in a Crystal / 晶体里的彩虹** follows a pilot and a robot as they lift a crystal out of the spray, test it and watch white light separate into colors. The 24-second demo runs at 30 fps. Its five shots share one visual anchor, a lilac prism with a white glint on its upper point.

The six supplied in-video frames from [Kurzgesagt – In a Nutshell](https://www.youtube.com/@kurzgesagt) guide the staging. The top row gives us the waterline, screen light and deep green machine room. The bottom row establishes the scale of the faces, the hand between them and the marbled sky. The [catalog benchmark](https://www.youtube.com/watch?v=ujkD4SxPKOI) identifies the channel. The optics story and shot timings are original.

## Color and light

| Paint | Where to use it |
| --- | --- |
| Sky `#78EBF9` · water `#56FFE8` · foam `#F2FFFA` | Separate sky and sea with a thin dark turquoise horizon. Long white strokes race past in the foreground. |
| Hull `#12547A` · visor seal `#304B65` | Give light objects a dark neighbor. Keep the edge thickest under the boat and inside the helmet. |
| Lab `#153E32` · screen violet `#3D1662` · magenta `#ED278F` | Keep the corners dark. Pool green light on the desk and let the magenta screen silhouette the wing. |
| Suit `#58A697` · mint `#A5D6BE` · lemon `#F8FD55` | Repeat the mint on the shoulder caps and helmet. Yellow warms the face from below. |
| Coral `#FF5770` · gold `#FFD349` | Carry the pilot’s scarf and the robot’s gold shell into the bands of the final planet. |
| Indigo `#364085` · lavender `#C692C6` · peach `#FFBC84` | Fold these hues into the distant sky. Preserve sharp silhouettes in front of it. |

Use broad, rounded Bézier shapes for faces, wings and armor. Cut angular facets only into the prism. Reserve soft radial light for the sun, crystal, screen and reflected color. Let the darkest shapes touch bright fills without a uniform black outline. Fill each native frame edge to edge.

## Shot plan

| Time | Action and camera | Visual check |
| --- | --- | --- |
| 0–4.5 s | Track alongside a speedboat. The robot lifts the crystal as the pilot looks over. Accelerate toward the glint. | The wake moves faster than the cloud banks. Both hands stay under the stone. |
| 4.5–9 s | Cut to a lamp-lit lab. A bird taps the keyboard. The beam hits the virtual prism and the lens pushes into the display. | The wing reaches the key before the spectrum appears. Keep the desk props below the screen. |
| 9–13 s | Cut close on the pilot. Follow the eyes as a green reflection sweeps across the visor and clears the chin. | The eyes lead the head turn. Keep the face visible through the reflection. |
| 13–18.5 s | Move in as the glove lifts and turns the crystal. Ease back to show the colors spreading toward the robot. | White enters on the left. Red leaves above violet. The robot’s eyes turn amber. |
| 18.5–24 s | Reverse the characters and pull back from the crystal. A ringed world rises over the beam in a swirling sky. | Let both characters look up at the same sample. Hold the wide view through the last frame. |

The beam is a qualitative diagram. Seven adjoining bands make the order legible at small sizes. Their angles and widths are exaggerated. The final sky is an imaginative view of the spectrum.

## Native framing and lettering

- **1920 × 1080** keeps text within x 96–1824 and y 72–988. Track the entire boat, frame the bird to the left of the laptop, then bracket the crystal with two large faces. Both labels use the open upper right.
- **1080 × 1920** keeps text within x 72–1008 and y 140–1700. Raise the horizon relative to the deck, bring the mouse and diagrams below the keys, stagger the faces and lower the hand. Stack planet, prism and crew vertically. Center the labels above the action.
- The reference stills carry little text. Use just **White light** and **Dispersion**. Each lifts into place and clears before the next cut. Set an 800-weight geometric sans through `st.drawText` with a measured width from `st.safe`. Keep the lettering outside camera transforms.

## Playback and review

`ExplainerStage` selects the shot by absolute time. `st.isPortrait` controls blocking at each seek. Build the spray table once from a fixed seed and generate the marbling once from a continuous color field. All poses, light positions and camera moves derive from the requested second. The local Three.js `Vector2` supplies beam normals. Canvas 2D draws the artwork.

Use `editorial_pulse` under the lift chime, key press and final reveal. Narration, caption cues and sound events live in stage metadata. The demo keeps the illustration clear of burned-in subtitles.

For the host’s six stills, sample **2.0, 6.7, 10.25, 14.25, 16.9 and 22.0 seconds**. The two crystal close-ups show the change from a single beam to the spectrum. Check the nearest frames on either side of each hard cut and verify the two labels with the host fonts.
