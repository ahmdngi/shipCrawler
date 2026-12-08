# Hyperframes Composition Brief: ShipCrawler

## Objective
Create a short launch-style brag video for ShipCrawler.

## Output
- Composition directory: brag-output/composition/
- Rendered video: brag-output/brag.mp4
- Format: landscape — 1280x720
- Duration: 20 seconds

## Source Material
- Project root: /root/git-repos-personal/shipcrawler
- Primary files read: templates/index.html, static/css/shipcrawler.css, README.md
- Product name: ShipCrawler
- Tagline / strongest claim: Agentic OSINT Terminal — phase-by-phase agentic investigation, each phase runs sequentially and streams live
- Key UI or visual moment to recreate: the investigation.mjs terminal window with phase lines streaming in, the summary bar, and the report tabs dropping in
- Copy that must appear verbatim:
  - "Agentic OSINT Terminal"
  - "Phase-by-phase agentic investigation. Each phase runs sequentially"
  - "ShipCrawler OSINT v7.4"
  - "Built by Ahmed Nagi Nasr"

## Creative Direction
- Tone preset: polished
- Creative direction: quiet premium security terminal film
- Interpretation: restraint as the creative choice — fewer scenes, longer holds, the product speaks for itself, no hype voiceover
- Angle: a real maritime OSINT tool with a published IEEE Access methodology, shown as an elegant terminal product. The drama comes from the phase stream and the report package landing, not from hype.
- Hook: the terminal prompt appears and blinks —  — then a vessel is dropped in and the phase stream begins
- Outro / punchline: "ShipCrawler. Agentic OSINT for the maritime domain."
- Avoid:
  - Generic SaaS language
  - Abstract filler visuals
  - Unrelated visual redesign

## Visual Identity
- Background: oklch(93% 0.012 90) — light paper (#f4f6f8 in sRGB neighborhood)
- Text: oklch(15% 0.01 90) — near-black ink
- Accent: oklch(62% 0.18 160) — green (#3aa76d family)
- Display font: Inter
- Body font: JetBrains Mono for terminal/mono passages, Inter for labels
- Visual references from the project:
  - The investigation.mjs terminal window with red/yellow/green dots and blinking prompt cursor
  - The phase lines streaming in one by one, completed phases turning green
  - The summary stat bar (phases, duration, reports, tool calls, sources, searches, shodan, model)
  - The report tab bar: Overview, Technical, Red Team, Detection, Assessment
  - The green accent gradient on "Agentic" in the hero

## Storyboard
Use the storyboard in brag-output/brag-plan.md as the creative contract.

Scene summary:
1. Prompt — 3.0s — terminal window appears, titlebar dots, blinking prompt cursor, empty prompt line
2. Target drop — 2.5s — cursor to target field, vessel identifier typed, search button activates
3. Phase stream — 7.0s — six phases arrive one by one in the terminal, completed phases turn green, summary bar fills
4. Report package — 5.0s — report tabs appear, a structured findings card drops in as the payoff
5. Outro — 2.5s — ShipCrawler settles, tagline under it, fade out

## Audio
- Audio role: warm professional bed
- Audio arc: fade in under the hook, sit under the phase flow, fade out as the report package lands
- Music: happy-beats-business-moves-vol-12-by-ende-dot-app.mp3 (steady and clean, fits polished)
- Music treatment: low-to-moderate volume bed, fade out under the final logo/report drop
- Music cue guidance: bundled preset for vol-12; target the strongest cue for the report-package payoff; beat-grid windows for the six phase lines arriving
- Audio-reactive treatment: subtle — terminal glow and phase-badge presence may breathe slightly with music RMS; no waveform/equalizer visuals
- Audio-coupled moments:
  - Scene 1 — the terminal prompt blink on entry
  - Scene 3 — each phase line landing as a small motion accent
  - Scene 4 — the report tabs appearing on the payoff
- SFX selection guidance: sparse, professional; one clean cue on the report-package drop, one soft accent on the first phase landing; prefer low/medium high-frequency-risk files for repeated or polished moments; read sfx-analysis.md during composition
- SFX analysis guidance: skills/brag/assets/sfx/sfx-analysis.md (repo) or ~/.claude/skills/brag/assets/sfx/sfx-analysis.md (installed)
- Exact SFX choice: Hyperframes should choose filenames, timestamps, density, and volume based on the implemented animation
- Audio files: music copied into brag-output/composition/assets/music/; SFX copied by Hyperframes into assets/sfx/

## Hyperframes Instructions
Load the composition-building Hyperframes domain skills — hyperframes-core, hyperframes-animation, hyperframes-creative, hyperframes-keyframes, hyperframes-cli. /brag is its own workflow: do not enter the hyperframes entry-point intent interview and do not route into its generic promo / launch-video workflow. Prefer native Hyperframes conventions over anything in /brag.

Requirements:
- Show at least one real UI, copy, or visual element from the source project.
- Keep all text readable in the final render.
- Keep the video within 15-25 seconds.
- Include the planned music/SFX layer unless audio was explicitly disabled or documented as intentionally silent.
- Treat /brag audio notes as guidance, not a fixed cue sheet. Choose SFX after the visual animation exists.
- Treat music cue metadata as optional timing hints. Hyperframes decides exact animation timing and should ignore cues that hurt readability, scene pacing, or the product story.
- Major reveals may move toward nearby strong cues within about 0.15s. Smaller entrances may align to nearby beat points within about 0.10s. Use only 1-3 strong cue locks in a 15-25s video unless the edit clearly benefits from more.
- Use SFX to support motion and interaction: card sounds for card-like reveals, short announcement cues for major payoffs, key/click sounds for text or user actions, and restraint when the edit is already busy.
- Honor planned music treatment such as fade-outs, ducking, beat-aligned reveals, or letting a final SFX ring over the music, using the best Hyperframes-supported implementation.
- When music is present and the treatment is not none, consider Hyperframes audio-reactive workflow: extract audio data and use RMS/frequency bands for subtle, brand-specific motion. Good targets are glow, depth, background warmth, card presence, title emphasis, or other existing visual elements. Avoid waveform/equalizer visuals, musical-note graphics, generic particle systems, strobing, or heavy pulsing.
- Use local assets for audio and any required runtime/media dependencies when possible.
- Run hyperframes check before render — it is brag's single gate.
