# 26 · Split Timeline Heist

**The Ten Seconds Before the Landing** · 24 seconds · 30 fps · 720 frames

A gold saloon brakes beneath an arched window. The viewer sees the jump twice, first suspended in midair and then in real time from two converging points of view. The timing and passenger sequence are fictional staging for this demo.

The visual reference is the supplied thumbnail for Primal Space’s [The Escape of Europe’s Smartest Criminal](https://www.youtube.com/watch?v=P0BUbWXvySE). The channel and video figures in `style.json` are a snapshot from December 12, 2026. The demo builds its own geometry and uses no embedded video frames.

## Building the shot

- **Compose on the diagonal.** Place the camera above the street, looking down from the right toward the façade. Run the curb from upper left to lower right. In the opening wide shot, keep the window, the falling figure and the car on the left, leaving a broad plane of stone for the headline.
- **Give the light something to catch.** Recess the opening, bevel the window trim, and let the sash cast a moving shadow. Use a warm directional key, cool rim, fine mineral texture and a dark vignette. Thin reflected strips should travel across the roof, glass and chrome as the lens moves.
- **Reserve orange for the person.** Against pale limestone and near-black glass, a single orange figure carries the action. The outline of elbows, knees, hands and shoes should remain legible at thumbnail size. Fade the glow as the passenger enters the cabin.
- **Cut the red field to the words.** Set heavy white capitals on two adjoining vermilion strips. Size both lines from the longer one and center the shorter strip. The curved white arrow points first to the person and finally to the empty opening. Keep its tail clear of the second line.

| Material | Color |
| --- | --- |
| Limestone and pale trim | `#C5B8A4` · `#F5EBD6` |
| Deep window and reflected gold | `#17232B` · `#EAB565` |
| Figure, type field and lettering | `#FF560B` · `#F32809` · `#FFFFFF` |

## Edit and sound

| Seconds | Picture | Sound cue |
| --- | --- | --- |
| 0–4 | Orbit the airborne figure in extreme slow motion. “NEVER SEEN AGAIN” points back toward the jump. | Shutter, then a whoosh into the flashback |
| 4–7.6 | Flash back to “10 SECONDS EARLIER”. Track the grille and front wheel as the car approaches. | Stamp |
| 7.6–12.8 | Split the frame. The sash opens as the car brakes. A single clock counts down in tenths. | Latch and one tick per second |
| 12.8–14.5 | Return to one street view. Follow the fall into the roof, then let the suspension settle. | Air rush and sub drop at 14 seconds |
| 14.5–19 | Follow the passenger to the pavement, around the rear wheel and into the car. Leave the image free of type. | Footfall, latch and door close |
| 19–24 | Track the rear quarter. At 20.9 seconds, cut back to the wide view and crane up to the empty window. | Departure whoosh |

The score is `docu_drone`. The stage metadata carries a narration draft and timecoded Foley cues for the film builder.

## Camera and layout contract

The demo uses one Three.js world and an orthographic camera. Each view sets its own span, projection center and viewport. During the split, both cameras sample the same pose, wheel travel, door angles and shadow map. Derive every transformation from the stage time so a seek to frame 420 lands the soles on the roof and sets the clock to zero.

| Format | Opening | Synchronized views |
| --- | --- | --- |
| 1920 × 1080 | Headline on the right of the figure | Window left, street right, clock centered over the upper seam |
| 1080 × 1920 | Headline above the arch, sedan below the figure | Window above, street below, clock across the center seam |

Use `st.isPortrait` for framing and `st.safe` for copy. Measure the active typeface before painting the red strips. Send every word and clock digit through `st.drawText` for the stage’s bounds registry. Preserve the full canvas in both formats.

For visual review, compare the silhouette and arrow at 2 seconds, the two views at 11.9 seconds, and tire clearance at 14 seconds in both formats. Check the return to the empty window after the door shuts.
