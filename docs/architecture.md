# Architecture: The Endgame

## The Core Insight

The prototype uses a rule-based classifier. The endgame is a **trained lightweight model** that classifies interactions into four codes. The prose is never generated at runtime — it lives in the phrase bank.

```
Game State ──► [Classifier Model] ──► 4 codes ──► [Phrase Bank] ──► Prose
              (3B params, ~4 tokens)                (curated templates)
```

## Why Not Just Generate Prose?

| Approach | Tokens/tick | Latency | Cost | Quality Control |
|----------|-------------|---------|------|-----------------|
| LLM prose generation | 100-200 | 2-5s | $$$$ | Stochastic, drifts |
| Compressed codes + decoder | 4 | <50ms | $ | Curated, consistent |

At simulation scale (hundreds of characters × thousands of ticks), this is the difference between viable and impractical.

## What the Model Actually Learns

The classifier doesn't learn to write. It learns to **behave consistently**:

- A paranoid duke, when trust is low, tends toward `insult:cold` or `threaten:paranoid`
- A loyal soldier, when mentoring, tends toward `spar:formal` or `advise:measured`
- A sardonic advisor, when cornered, shifts to `scheme:sardonic` or `provoke:cold`

The model learns the **mapping** from (character state, relationship state, situation) → (action, tone, dynamic, resonance). That's a classification problem, not a generation problem.

## Training Data

The beauty: training data is cheap and infinite.

1. **Rule-based bootstrap** — The prototype's engine generates labeled examples for free. Every interaction produces (state → codes). Run 100,000 simulations, get 100,000 labeled examples.

2. **Human curation** — Edit the outputs. "Actually, the duke wouldn't gossip — he'd command." Each correction is a training signal.

3. **LLM annotation** — Use a frontier model to label interactions from the opposite direction: given a narrative scenario, what codes best describe it? Cheap synthetic data at scale.

4. **Player feedback** — In an interactive context, implicit signals (did the player find this interaction believable?) become reward signals.

## Why Classification > Generation

Three structural advantages:

### 1. Finite Output Space
Four codes × small vocabulary = ~24,000 possible outputs. The model isn't choosing from 50,000 vocabulary tokens across 100 positions. It's picking from 24,000 combinations. That's tractable for tiny models.

### 2. No Autoregressive Loop
Text generation is sequential — each token depends on the previous. Classification is parallel — all four codes predicted simultaneously. Latency drops by 100x.

### 3. Auditable Behavior
Want to know why the duke insulted the servant? Inspect the classifier's input weights and the phrase bank entry. Try doing that with a 70B parameter prose model.

## The Full Stack

```
Layer 0: Simulation Engine
    Character state, relationships, world events
    ↓
Layer 1: Classifier (the trained model)
    Input:  character drives, traits, rank
            relationship trust/fear/affinity
            interaction count, recent history
            situational modifiers
    Output: action × tone × dynamic × resonance
    ↓
Layer 2: Context Resolver
    Repetition tracking, prior event references
    Selects phrase bank variants
    ↓
Layer 3: Phrase Bank Decoder
    Templates filled with character names, pronouns
    Assembled into prose paragraphs
    ↓
Layer 4: Presentation
    Text, voice (TTS with tone-mapped emotion tags), UI
```

## Voice Integration (Future)

The four-code output maps naturally to TTS systems that accept emotion/style tags:

- **Tone** → speaking style (cold, warm, sardonic, cruel)
- **Dynamic** → pacing and emphasis (dominant = slower, escalating = faster)
- **Action** → delivery context (spar = breathless, confide = hushed)

A model like Higgs Audio v3 accepts inline emotion/prosody tags. The compressed codes become voice direction without any additional model in between.

## What This Enables

- **Real-time strategy games** where court intrigue plays out live
- **RPG NPCs** with consistent personality and evolving relationships
- **Interactive fiction** where dozens of characters act simultaneously
- **Social simulation research** — modeling how trust networks evolve under stress

## Known Limitations

1. **Finite vocabulary.** The phrase bank covers what it covers. Novel situations fall back to generic templates.
2. **No emergent language.** The system assembles pre-written pieces. Surprise comes from combination, not generation.
3. **Genre-locked.** The current code set is tuned for political drama. Other genres need new vocabularies.
4. **Cold start.** Until the classifier is trained, the rule-based engine makes simpler choices.
