# Co-Authors

## Concept

Narrative Terrarium is a working demo of the Compressed Narrative Tokens concept — six characters in a noble house, interacting via four-code narrative beats that decode through a curated phrase bank.

## Process

### What the agent built

- **Simulation engine** — character definitions, weighted target/action/tone selection, relationship tracking (trust, fear, affinity), tick-based time progression
- **Narrative decoder** — phrase bank lookup, template filling with pronoun handling, dynamic modifiers, resonance closers, context-aware repetition tiers
- **Training pipeline** — export to JSONL, sklearn classifier for all four code dimensions
- **Documentation** — architecture vision, three-tier training path, honest training results

### What the human contributed

- **The core insight** — "we could train a very lightweight model to work primarily in this compressed manner, and it wouldn't need complex reasoning"
- **Direction** — chose this project over other candidates, defined the creative scope
- **Editorial feedback** — reviewed output quality, approved publication

### What the training results taught us

The first classifier experiment failed honestly: 13% accuracy on action prediction (below random baseline). The rule-based engine's weighted randomness is inherently unpredictable. This confirmed the thesis that **better teachers matter more than bigger models** — documented in `docs/training-results.md` rather than hidden.

## Contributions

| Contributor | Role |
|------------|------|
| **Alexander Dutton** | Core insight (compressed classifier concept), creative direction, editorial review |
| **Ellie (elliefox-ai)** | Simulation engine, phrase bank, narrative decoder, training pipeline, documentation |

## License

MIT
