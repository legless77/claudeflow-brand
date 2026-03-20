# ClaudeFlow Brand — Full Roadmap

## What We're Building

An end-to-end AI brand content engine. You give it a topic or URL.
It produces a finished video + posts it to every platform automatically.

```
TOPIC / URL
    |
    v
[Script Agent]  — Claude writes script in brand voice
    |
    v
[Footage Agent] — Pexels API pulls relevant stock clips
    |
    v
[Voice Agent]   — EdgeTTS (free) or ElevenLabs (premium)
    |
    v
[Subtitle Agent]— Whisper transcribes, FFmpeg burns in
    |
    v
[Assembly Agent]— MoviePy stitches it all together
    |
    v
[Quality Gate]  — brand voice check, length check
    |
    v
[Post Agent]    — Blotato API posts to all platforms
    |
    v
LIVE ON: TikTok, Instagram Reels, YouTube Shorts, Twitter, LinkedIn
```

---

## Phase 1 — The Engine (build the video printer)

### 1.1 Script Generation
- [ ] Claude prompt template with brand voice rules
- [ ] Word count targeting (130 words/min)
- [ ] Topic research using google-mcp (news + trends)
- [ ] **Agent:** Prompt-Engineer designs template, Build-Fixer implements

### 1.2 Stock Footage
- [ ] Pexels API integration (search + download clips)
- [ ] Keyword extraction from script
- [ ] Cache downloaded clips locally
- [ ] **Need:** PEXELS_API_KEY
- [ ] **Agent:** Build-Fixer

### 1.3 Voiceover (TTS)
- [ ] EdgeTTS integration (free, fast — for dev + testing)
- [ ] ElevenLabs MCP integration (premium, realistic — for production)
- [ ] Voice selection matching brand tone (calm, measured)
- [ ] **Need:** ELEVENLABS_API_KEY
- [ ] **Agent:** Build-Fixer

### 1.4 Subtitles
- [ ] Whisper transcription of audio
- [ ] SRT file generation
- [ ] FFmpeg subtitle burn-in with brand fonts/colors
- [ ] Portrait (9:16) and landscape (16:9) support
- [ ] **Agent:** TDD-Guide (tests for subtitle sync)

### 1.5 Video Assembly
- [ ] MoviePy: clip sequencing + audio sync
- [ ] FFmpeg: final render at 1080x1920 (portrait) or 1920x1080 (landscape)
- [ ] Background music layer (optional, low volume)
- [ ] Intro/outro branding
- [ ] **Agent:** Architect designs, Build-Fixer implements

### 1.6 Quality Gate Hook
- [ ] Script brand voice validation (no em dashes, no banned words)
- [ ] Duration check (under platform limits)
- [ ] Pre-render review step (show script, wait for approval)
- [ ] **Agent:** Code-Reviewer + Security-Reviewer

---

## Phase 2 — Brand Integration (connect to the distribution machine)

### 2.1 Blotato Bridge
- [ ] Upload finished video to Blotato media endpoint
- [ ] Map video to platform-specific formats (Reel, TikTok, Short)
- [ ] Reuse existing parallel posting agents from AI Social Media Manager
- [ ] **Agent:** API-Designer

### 2.2 Caption Generation
- [ ] Auto-generate platform-specific captions from script
- [ ] Twitter (280 chars), LinkedIn (3000), Instagram/TikTok (2200)
- [ ] Same brand voice rules as existing hook
- [ ] **Agent:** Prompt-Engineer

### 2.3 Image Generation (for text posts + thumbnails)
- [ ] Fal.ai MCP — FLUX for thumbnails and carousel images
- [ ] Brand-consistent style prompts
- [ ] **Need:** FAL_API_KEY
- [ ] **Agent:** Prompt-Engineer

### 2.4 Content Calendar Integration
- [ ] Feed generated videos into /plan-week workflow
- [ ] Schedule via useNextFreeSlot (Blotato)
- [ ] **Agent:** Doc-Updater

---

## Phase 3 — Autonomous Ops (runs itself)

### 3.1 Trend Discovery
- [ ] google-mcp: daily trending topics in brand niche
- [ ] research-mcp: deep research on chosen topic
- [ ] Auto-select best topic based on engagement potential
- [ ] **Agent:** Planner

### 3.2 Content Repurposing Pipeline
- [ ] Input: YouTube URL or article URL
- [ ] Output: video script + 10 platform posts
- [ ] Whisper transcription of source video
- [ ] **Agent:** Planner + Prompt-Engineer

### 3.3 Batch Production
- [ ] Generate 5-10 videos in one run
- [ ] Queue system for rendering
- [ ] Schedule across the week automatically
- [ ] **Agent:** Architect + Debugger

### 3.4 Performance Feedback Loop
- [ ] Pull engagement data from Blotato
- [ ] Feed metrics back into topic selection
- [ ] Refine prompts based on what performs
- [ ] **Agent:** Planner + Refactor-Cleaner

---

## API Keys Needed

| Key | Where to Get | Cost | Priority |
|-----|-------------|------|----------|
| PEXELS_API_KEY | pexels.com/api | Free | Phase 1 |
| ELEVENLABS_API_KEY | elevenlabs.io | Free (10k/mo) | Phase 1 |
| FAL_API_KEY | fal.ai | Pay per use (~cheap) | Phase 2 |
| BLOTATO_API_KEY | Already have it | Paid | Phase 2 |

---

## Build Order (exact sequence)

1. **Now:** Get API keys, set up config/.env
2. **Next:** Prompt-Engineer writes script generation prompt
3. **Then:** Build-Fixer implements Pexels footage fetcher
4. **Then:** Build-Fixer implements EdgeTTS voiceover
5. **Then:** TDD-Guide builds + tests subtitle generation
6. **Then:** Architect + Build-Fixer assembles full pipeline
7. **Then:** Run end-to-end test: topic in, video out
8. **Then:** API-Designer connects Blotato
9. **Then:** Ship Phase 1, iterate on quality
10. **Then:** Phase 2, then Phase 3

---

## The Competitive Edge

Everyone else is doing text posts. We're doing video — automated, branded,
and wired directly into a proven posting pipeline. That's the gap. That's the moat.
