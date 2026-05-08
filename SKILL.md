# FluxxyyLab (Core Skill)

## Goal
Forecast likely market reaction to an idea/feature by simulating 300 personas in structured debate and generating action-priority output.

## Inputs
- Idea/feature description
- Intended user segment
- Price or monetization hypothesis
- Market/context assumptions
- Optional constraints: regulation, budget, timeline

## 4-Round Simulation
1. Initial reaction: each persona gives first-response sentiment.
2. Opposition challenge: contrary personas attack weak assumptions.
3. Re-evaluation: personas update stance after hearing arguments.
4. Decision pass: adopt / wait / reject + confidence.

## Persona rules
- Use personas from `data/persona_catalog.json`.
- Preserve disagreement and outliers.
- Do not collapse minority objections if risk impact is high.

## Output requirements
- Overall scorecard
- Segment-wise reaction map
- Top objections and triggers
- High-leverage changes list
- Launch decision: GO / GO_WITH_GUARDS / NO_GO
- 7-day improvement roadmap

## Hard constraints
- No fabricated market facts
- Explicitly mark assumptions
- Confidence score for every major conclusion
