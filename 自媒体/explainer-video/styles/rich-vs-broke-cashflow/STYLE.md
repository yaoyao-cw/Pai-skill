# 63 · Paycheck Leak vs Asset Flywheel

**Two routes for one paycheck** runs for 24 seconds at 30 fps. The opening composition follows the supplied thumbnail for [Rich Dad Poor Dad by Robert Kiyosaki (Detailed Summary)](https://www.youtube.com/watch?v=eDa1U9qJKxo) from Escaping Ordinary (B.C Marx). The subsequent shots use the two characters to explain a car loan, a possible dividend and reinvestment. The channel figures in `style.json` come from the supplied December 12, 2026 snapshot.

## Art direction

Keep the suited figure facing left against violet skyscrapers. His white glasses, dark beard and yellow tie should read at thumbnail size. The other figure faces right against a rose skyline. His red knit cap, lowered brows, cup and open hand carry the pose. A narrow cream seam separates the skylines behind their shoulders.

Use a full-width plum band, heavy gold capitals for the first phrase and fine white capitals for the second. Both weights use the same geometric outlines. Leave the city visible through the open spaces between objects. Keep the financial symbols consistent across cuts. Green arrows circulate around the factory, while a red track carries money away.

## Shot map

| Seconds | Headline | Action |
| --- | --- | --- |
| 0–4 | Rich Dad / Poor Dad | Push in on the two profiles as the nearer towers drift past the distant roofs. |
| 4–7.5 | One paycheck / Two paths | An open pay envelope feeds the wheel on the left and the car on the right. |
| 7.5–11.5 | Car loan / Cash out | Cut to the rose skyline. Coins follow the descending track into the car. |
| 11.5–16 | Shares / Cash in | Cut to the violet skyline. The factory stays upright as the wheel turns and coins travel back toward the shareholder. |
| 16–20 | Dividends / Reinvested | Move in on the two directions of travel between the envelope and the factory. |
| 20–24 | Assets / Liabilities | Return to the split city. Compare the circulating coins with the payment leaving the frame. |

The loan is the liability. Dividends are conditional and the loop illustrates the choice to reinvest them. The moving coins show direction, without specifying a rate of return.

## Production notes

- Edit `shots` for cut times, title phrases and narration cues. The narration and captions are stage metadata. The headline carries the on-screen copy. The music bed is `docu_drone`.
- The artwork uses a 480-unit horizontal grid. At 1920 × 1080 the title shares a baseline and the objects spread across the frame. At 1080 × 1920 the phrases stack, the portraits move closer, and the reinvestment loop runs vertically.
- `headline` fits the outlined capitals to the stage safe area. Extend `letters` when adding a new glyph. Keep the bounds registered in `st.frameTexts` for both title groups.
- `relief` projects shallow solids through a Three.js perspective camera into the canvas. `rail` samples a cubic curve for both its ink and coin positions. Keep the wheel hub, arrow rotation and orbiting coins on the same phase.
- Evaluate poses, camera offsets and specular sweeps directly at the requested time. The city uses fixed seeds and the paper texture stays stationary during camera moves.
