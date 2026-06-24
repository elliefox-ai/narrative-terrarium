# Training Results: First Pass

## What We Did

Trained four sklearn GradientBoosting classifiers on 2,247 labeled examples from a 100-day simulation. Each example has 41 features (rank, relationship state, trait one-hots) and four code labels (action, tone, dynamic, resonance).

## Results

| Dimension | Classes | Accuracy | Majority Baseline | Verdict |
|-----------|---------|----------|-------------------|---------|
| action    | 13      | 13.1%    | 15.0%             | ❌ Below baseline |
| tone      | 9       | 23.1%    | 23.2%             | ❌ At baseline (random) |
| dynamic   | 11      | 73.8%    | 74.4%             | ⚠️ Trivial (converged) |
| resonance | 10      | 56.4%    | 56.3%             | ⚠️ Trivial (converged) |

## What This Means

The classifier learned nothing useful. Here's why:

### 1. The teacher is mostly random

The rule-based engine makes weighted random choices. A paranoid duke has `tone_weights = {paranoid: 0.3, cold: 0.25, ...}` — but the actual tone is picked by `rng.choices()`. The classifier sees the same input state produce different tones on different runs. There's no deterministic pattern to learn.

### 2. Relationship state converges

After 100 days, trust/fear/affinity saturate for all pairs. Every relationship hits `fear > 0.6` → dynamic = "cornered" for almost every interaction. The classifier learns "always predict cornered" — which is 74% accurate and completely useless.

### 3. Action selection is high-entropy

The weighted action selection spreads probability across 10+ actions for most states. The classifier can't distinguish "insult at 0.15 weight" from "provoke at 0.14 weight" — both are nearly equally likely, and the RNG decides.

## What Would Actually Work

The problem isn't the classifier. The problem is the training data. A classifier can only learn patterns that exist.

### Fix 1: Make the teacher less random

Reduce stochasticity in the rule-based engine. Instead of weighted random selection, use deterministic threshold-based rules for some decisions. This creates learnable patterns the classifier can discover.

### Fix 2: LLM-curated training data

Use a frontier model (Claude, GPT-4) to generate labeled examples:
- Give it a character state and relationship
- Ask "what would this character do?"
- Use its answer as a labeled example

This produces training data with genuine reasoning behind the labels, not weighted randomness.

### Fix 3: Human-authored scenarios

Write 500-1000 hand-crafted scenarios with agreed-upon codes. This is expensive but produces the highest quality training signal.

### Fix 4: Add missing features

The current 41 features don't capture everything the rules use. The engine considers things like:
- What the character did last time (recency effects)
- What was done *to* them recently
- The specific drive combination, not just individual drive weights
- Interaction count per specific pair (not just global count)

Adding these would give the classifier more signal.

## The Real Insight

This result confirms the architecture document's core thesis: **the classifier quality is bounded by the training data quality, not the model.** A rule-based engine with heavy randomness produces data that's inherently unpredictable. You can't train a model to predict randomness.

The path forward is better teachers, not bigger models.

## Next Steps

1. **Add deterministic rules** for edge cases (low trust + low rank → always insult/provoke, never compliment)
2. **Generate LLM-curated data** — 500 examples from a frontier model, quality-checked
3. **Add richer features** — per-pair history, recency, action sequences
4. **Re-train** — expect action accuracy to jump from 13% to 40-60% with better data
