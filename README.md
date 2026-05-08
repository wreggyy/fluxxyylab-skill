# FluxxyyLab

FluxxyyLab is a multi-perspective reaction simulator that helps you test ideas before launch.
It runs structured debates across 300+ human personas and returns decision-ready signals: adoption probability, virality potential, trust risk, price sensitivity, and action priorities.

This is built for founders, product teams, creators, marketers, traders, and solo builders who need fast market feedback without running slow manual studies first.

## Why FluxxyyLab exists
Great ideas fail when teams only test with people who already agree with them.
FluxxyyLab forces your idea through opposing viewpoints, budget constraints, cultural contexts, and behavior profiles so you can see where adoption breaks before launch.

## What you get
- 300+ persona panel across roles, regions, and risk profiles
- 4-round structured debate per idea
- Segment-level adoption and rejection breakdown
- Virality and trust scoring
- Pricing friction analysis
- Regulatory and reputation risk checks
- Ranked change list: what to fix first for biggest upside

## Who can use it
- Startup founders and PMs
- Marketing and growth teams
- Influencers and creators
- Trading and finance communities
- Enterprise product and strategy teams
- Policy-sensitive product teams

## Core workflow
1. Submit idea or feature.
2. Run round-based simulation across persona panel.
3. Capture objections, emotional triggers, and willingness-to-adopt.
4. Re-rank idea with opposition pressure.
5. Produce launch recommendation and fix roadmap.

## Scoring dimensions
- Adoption probability (0-100)
- Virality potential (0-100)
- Trust and credibility score (0-100)
- Price resistance (0-100)
- Retention probability (0-100)
- Regulatory risk (0-100)
- Brand backlash risk (0-100)
- Revenue potential (0-100)

## Repository layout
- `SKILL.md`: Core operating protocol
- `skill.json`: Metadata
- `data/persona_catalog.json`: 300 persona definitions
- `prompts/`: Prompt primitives
- `adapters/`: Codex, Claude, Gemini adapters
- `templates/report.md`: Standard output format
- `examples/`: Input and report samples
- `scripts/validate.ps1`: Package validation

## Quick start
```powershell
cd "E:\Github Automation\FluxxyyLab-skill"
powershell -ExecutionPolicy Bypass -File ".\scripts\validate.ps1"
```

Adapters:
- `adapters/codex/AGENTS.md`
- `adapters/claude/.claude/commands/fluxxyylab.md`
- `adapters/gemini/GEMINI.md`

## Operating principles
- Never fake certainty
- Show disagreement, not average-only output
- Keep facts and assumptions separate
- Rank changes by expected impact
- Prefer practical go-to-market decisions over generic advice

## License
MIT
