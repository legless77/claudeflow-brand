# ClaudeFlow Brand — Claude Instructions

## What This Is

An AI-powered brand content engine for @j.spear_creative. It:
1. Generates short-form videos from a topic or URL (Phase 1)
2. Posts finished videos + text to all platforms via Blotato API (Phase 2)
3. Runs autonomously — finds trending topics, creates content, publishes on schedule (Phase 3)

## Project Structure

| Folder | Purpose |
|--------|---------|
| `engine/` | Video production pipeline — script, footage, TTS, subtitles, assembly |
| `agents/` | Custom Claude Code agents for this brand |
| `skills/` | Claude Code skills (slash commands) |
| `hooks/` | Pre/post tool hooks — quality gates |
| `config/` | API keys, settings, brand config |
| `output/` | Generated videos and assets |

## Stack

| Layer | Tool |
|-------|------|
| Video assembly | MoviePy + FFmpeg |
| Stock footage | Pexels API |
| TTS (fast) | EdgeTTS (free) |
| TTS (premium) | ElevenLabs MCP |
| Image generation | Fal.ai MCP (FLUX) |
| Subtitles | Whisper |
| Publishing | Blotato API (same as AI Social Media Manager) |
| Research | google-mcp + research-mcp |
| Orchestration | Claude Code agents |

## Brand Voice

Identical to AI Social Media Manager — calm, grounded, direct.
- No hype, no em dashes, no hashtags
- Short declarative sentences, active voice, address reader as "you"
- Recurring anchor: "notice, breathe, and return."

## API Keys Needed (add to config/.env)

```
PEXELS_API_KEY=        # pexels.com/api — free stock footage
FAL_API_KEY=           # fal.ai — FLUX image/video generation
ELEVENLABS_API_KEY=    # elevenlabs.io — premium TTS voices
BLOTATO_API_KEY=       # same key as AI Social Media Manager
```

## Key Rules

- Never commit config/.env
- Output videos go in output/ — never commit large files
- All video scripts must pass brand voice check before rendering
- Use EdgeTTS for dev/testing, ElevenLabs for production
