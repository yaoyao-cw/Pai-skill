/**
 * explainer-video · core/runtime/player.js
 * Sleek interactive 60fps preview HUD (Play/Pause, Scrubber, 16:9 <-> 9:16 Live Switcher, Safe-Zone toggle).
 * Automatically excluded when ?capture=1 is passed by the headless video renderer.
 */

export function mountPlayerHUD(stage) {
  const bar = document.createElement("div");
  bar.id = "explainer-player-hud";
  Object.assign(bar.style, {
    position: "fixed",
    bottom: "14px",
    left: "50%",
    transform: "translateX(-50%)",
    zIndex: "9999",
    display: "flex",
    alignItems: "center",
    gap: "10px",
    padding: "7px 14px",
    borderRadius: "999px",
    background: "rgba(12, 16, 24, 0.84)",
    backdropFilter: "blur(14px)",
    WebkitBackdropFilter: "blur(14px)",
    border: "1px solid rgba(255,255,255,0.14)",
    boxShadow: "0 10px 30px rgba(0,0,0,0.45)",
    color: "#F8FAFC",
    fontSize: "12px",
    fontFamily: 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace',
    userSelect: "none",
    transition: "opacity 0.25s ease",
  });

  const btnStyle = {
    background: "rgba(255,255,255,0.09)",
    border: "1px solid rgba(255,255,255,0.15)",
    color: "#F8FAFC",
    borderRadius: "999px",
    padding: "4px 10px",
    fontSize: "11px",
    fontWeight: "600",
    cursor: "pointer",
    fontFamily: "inherit",
  };

  const playBtn = document.createElement("button");
  Object.assign(playBtn.style, btnStyle);
  playBtn.textContent = stage.playing ? "⏸ Pause" : "▶ Play";

  const scrub = document.createElement("input");
  scrub.type = "range";
  scrub.min = "0";
  scrub.max = String(stage.meta.duration);
  scrub.step = "0.01";
  scrub.value = "0";
  Object.assign(scrub.style, {
    width: "180px",
    accentColor: "#38BDF8",
    cursor: "pointer",
  });

  const timeLabel = document.createElement("span");
  timeLabel.style.minWidth = "86px";
  timeLabel.style.textAlign = "center";
  timeLabel.style.color = "rgba(248,250,252,0.82)";

  const aspectBtn = document.createElement("button");
  Object.assign(aspectBtn.style, btnStyle);
  aspectBtn.textContent = stage.aspect === "16:9" ? "16:9 YT" : "9:16 Shorts";

  const safeBtn = document.createElement("button");
  Object.assign(safeBtn.style, btnStyle);
  safeBtn.textContent = "Safe";
  safeBtn.title = "Toggle Safe-Area Guide (S)";

  playBtn.addEventListener("click", () => {
    stage.playing = !stage.playing;
    playBtn.textContent = stage.playing ? "⏸ Pause" : "▶ Play";
  });

  scrub.addEventListener("input", () => {
    stage.playing = false;
    playBtn.textContent = "▶ Play";
    stage.seekTo(parseFloat(scrub.value));
  });

  aspectBtn.addEventListener("click", () => {
    const next = stage.aspect === "16:9" ? "9:16" : "16:9";
    stage.setAspect(next);
    aspectBtn.textContent = next === "16:9" ? "16:9 YT" : "9:16 Shorts";
  });

  safeBtn.addEventListener("click", () => {
    stage.showSafeGuide = !stage.showSafeGuide;
    safeBtn.style.borderColor = stage.showSafeGuide ? "#38BDF8" : "rgba(255,255,255,0.15)";
    stage.seekTo(stage.currentTime);
  });

  window.addEventListener("keydown", (e) => {
    if (e.code === "Space") {
      e.preventDefault();
      playBtn.click();
    } else if (e.key === "r" || e.key === "R") {
      stage.seekTo(0);
    } else if (e.key === "s" || e.key === "S") {
      safeBtn.click();
    }
  });

  bar.append(playBtn, scrub, timeLabel, aspectBtn, safeBtn);
  document.body.appendChild(bar);

  const fmt = (sec) => {
    const m = Math.floor(sec / 60);
    const s = (sec % 60).toFixed(1).padStart(4, "0");
    return `${m}:${s}`;
  };

  return (t) => {
    scrub.value = String(t);
    timeLabel.textContent = `${fmt(t)} / ${fmt(stage.meta.duration)}`;
  };
}
