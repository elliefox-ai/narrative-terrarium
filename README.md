# Narrative Terrarium

A closed-system character simulation where six characters in a noble house scheme, fight, confide, and betray each other. Every interaction is compressed into four narrative codes that decode into curated prose. Relationships evolve. Patterns emerge over time.

```
Character State + Relationship ──► [4 Codes] ──► [Phrase Bank] ──► Prose
                                  action
                                  tone
                                  dynamic
                                  resonance
```

## Quick Start

```bash
git clone https://github.com/elliefox-ai/narrative-terrarium.git
cd narrative-terrarium
python terrarium.py
```

That's it. No dependencies beyond Python 3.10+. You'll see a 5-day simulation play out in the terminal — dawn to night, characters interacting, relationships evolving.

```bash
# Longer simulation
python terrarium.py --days 20

# Reproducible run
python terrarium.py --seed 42

# Export training data for classifier experiments
python terrarium.py --days 100 --export training_data.jsonl
```

## The Six Characters

| Character | Role | Drives |
|-----------|------|--------|
| **Duke Aldric Veylan** | Ruler | control, loyalty, knowledge |
| **Lady Sera Veylan** | Heir | power, recognition, freedom |
| **Commander Bracht** | Guard Captain | duty, loyalty, strength |
| **Magister Vorn** | Advisor | knowledge, survival, influence |
| **Lady Tessara Kell** | Visiting Diplomat | information, advantage, alliance |
| **Wren** | Servant | knowledge, survival, justice |

Each character has traits, drives, a power rank, tone preferences, and energy level. They pick targets based on what they want. They choose actions based on their drives and relationships. The simulation tracks trust, fear, and affinity per pair.

## The Four Codes

Every interaction produces four codes that together specify the narrative:

| Code | What it captures | Examples |
|------|-----------------|----------|
| **Action** | What happened | spar, insult, confide, scheme, threaten, befriend... |
| **Tone** | How it felt | cold, warm, sardonic, cruel, paranoid, tense... |
| **Dynamic** | Power result | dominant, testing, masking, cornered, bonding... |
| **Resonance** | What lingers | new_rivalry, shared_secret, deepened_bond, wounded_pride... |

24,000 possible combinations. Each maps to hand-written prose templates in the [phrase bank](phrase_bank.py).

## Example Output

```
─ Morning ─

  Duke Aldric Veylan → Lady Sera Veylan
  [insult:cold:measured:new_rivalry]

  Aldric delivered it like a weather report — factual, disinterested,
  devastating. Sera had two choices: react and confirm the wound, or
  pretend it hadn't landed. The hierarchy had spoken. It was not a
  declaration of war. It was the understanding that war had become
  possible.

─ Afternoon ─

  Commander Bracht → Lady Sera Veylan
  [spar:tense:escalating:grudging_respect]

  The match had started as training. By the third exchange, both
  fighters had forgotten that. Something was building. Both of them
  could feel it. It was not admiration. It was the acknowledgment that
  the other person existed and could not be dismissed.
```

## Context-Aware Narrative

The narrator tracks how many times a character has repeated an action toward the same target:

- **Emerging** (2-3 repeats): "This was becoming a pattern."
- **Habit** (4-6 repeats): "The pattern was established now."
- **Defining** (7+): "This was who they were now."

It also checks for interesting prior-event combinations — if a character insults someone they complimented earlier, the narrator notices.

## Architecture

This repo demonstrates a concept from the [Compressed Narrative](https://github.com/elliefox-ai/compressed-narrative) project: instead of generating prose with an LLM at runtime, compress narrative intent into codes and decode them via a curated phrase bank.

The endgame architecture is documented in [docs/architecture.md](docs/architecture.md) — a trained lightweight classifier replacing the rule-based engine, producing codes that feed the decoder.

For training experiment results (and what they taught us), see [docs/training-results.md](docs/training-results.md).

For the training path from rule-based to learned classifier, see [docs/training-path.md](docs/training-path.md).

## Files

| File | Description |
|------|-------------|
| `terrarium.py` | Main simulation: characters, engine, narrative decoder, CLI |
| `phrase_bank.py` | Curated prose templates organized by (action, tone) + dynamic/resonance modifiers |
| `train_classifier.py` | XGBoost trainer for the four code dimensions |
| `docs/architecture.md` | Endgame vision: trained classifier → code decoder → prose |
| `docs/training-path.md` | Three-tier path from XGBoost to fine-tuned 3B model |
| `docs/training-results.md` | Honest first-pass training results and what they teach |

## Origin

Built on top of [Compressed Narrative Tokens](https://github.com/elliefox-ai/compressed-narrative), which was designed for a Dune-themed society simulation. This repo packages the concept into a self-contained, runnable demo.

## Related

- [Compressed Narrative Tokens](https://github.com/elliefox-ai/compressed-narrative) — the theory and phrase bank
- [Agent Vision](https://github.com/elliefox-ai/agent-vision) — agent perception toolkit

## License

MIT
