# Training Path: From Rule-Based to Learned Classifier

## The Problem

Given a character's state and relationship context, predict four codes:

```
Input:  {character traits, drives, rank, energy,
          relationship trust/fear/affinity,
          interaction count, last action, period of day,
          target traits, target rank}

Output: (action, tone, dynamic, resonance)
        20 × 12 × 10 × 10 = 24,000 combinations
```

This is a **multi-output classification** problem. Not text generation. Not seq2seq. Four parallel classification heads.

## Three Tiers of Sophistication

### Tier 1: Gradient-Boosted Trees (No GPU, No Training Data)

**Model:** XGBoost or LightGBM — 4 separate classifiers, one per code dimension.

**Why:** The input is already structured numeric data (trust=0.3, fear=0.6, rank=2, drive_power=0.9). XGBoost eats tabular data alive. No embeddings, no tokenization, no GPU.

**Size:** ~100KB per classifier. Microseconds of latency. Could run on a Raspberry Pi.

**Training data:** The rule-based engine generates it for free. Run 10,000 simulations with varied seeds, log every (state → codes) decision. That's your labeled dataset.

```python
# Pseudocode
import xgboost as xgb

# Features per interaction
features = [
    initiator_rank, target_rank, rank_diff,
    trust, fear, affinity,
    interaction_count, energy,
    drive_control, drive_power, drive_knowledge, ...
    initiator_paranoid, initiator_ambitious, ...  # trait one-hots
    target_paranoid, target_ambitious, ...
    period_dawn, period_morning, ...  # time one-hots
]

# Four classifiers
action_clf  = xgb.XGBClassifier(num_class=20)
tone_clf    = xgb.XGBClassifier(num_class=12)
dynamic_clf = xgb.XGBClassifier(num_class=10)
resonance_clf = xgb.XGBClassifier(num_class=10)
```

**Pros:** Trivial to implement. Interpretable (you can see which features drive each decision). No GPU. Trains in seconds.

**Cons:** Can't learn interactions between features that the tree structure doesn't capture. Won't generalize beyond what the rule-based engine produces.

**Verdict:** Start here. It'll be 90% as good as the complex options and takes an afternoon.

### Tier 2: Fine-Tuned Small Transformer (3B params)

**Model:** Take a small open model — Cohere North Mini Code (3B active, Apache 2.0), Gemma 4 4B QAT, or Qwen 2.5 3B — and fine-tune for structured code output.

**Input format:**
```
CHARACTER: Duke Aldric (rank 1, paranoid, control=0.9, loyalty=0.7)
TARGET: Lady Sera (rank 2, ambitious, cunning)
RELATIONSHIP: trust=0.30, fear=0.40, affinity=0.25, interactions=6
CONTEXT: morning, day 2

OUTPUT CODES:
action: tone: dynamic: resonance:
```

**Output format:**
```
action: insult
tone: cold
dynamic: measured
resonance: new_rivalry
```

**Training data:** Same bootstrap from the rule-based engine, reformatted as input→output pairs. Can be augmented with:

- **LLM annotation** — Feed Claude/GPT narrative scenarios, ask "what codes describe this interaction?" Get human-quality labels.
- **Human curation** — Edit the worst outputs from the bootstrap data.

**Hardware:** LoRA fine-tuning of a 3B model needs ~8GB VRAM. An RTX 3080 can do it. Google Colab free tier (T4) can do it.

```python
# Using Hugging Face + PEFT
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer

model = AutoModelForCausalLM.from_pretrained("Cohere/North-Mini-Code-3B")
lora_config = LoraConfig(
    r=16, lora_alpha=32,
    target_modules=["q_proj", "v_proj"],
    task_type="CAUSAL_LM"
)
model = get_peft_model(model, lora_config)
# Fine-tune on formatted (state → codes) pairs
```

**Pros:** Learns nuanced patterns. Can generalize to situations the rules didn't anticipate. Still fast — 4 output tokens.

**Cons:** Needs training data cleanup. More opaque than trees. Requires a GPU for training (not inference — quantized 3B runs on CPU).

**Verdict:** The sweet spot. This is what you'd ship in a game.

### Tier 3: Multi-Head Classifier (Custom Architecture)

**Model:** Custom PyTorch — small transformer encoder (6 layers, 256 dim, 4 heads) with four classification heads.

```
Input features → Linear projection → Transformer encoder → 
  ├── Head 1: action (20 classes)
  ├── Head 2: tone (12 classes)
  ├── Head 3: dynamic (10 classes)
  └── Head 4: resonance (10 classes)
```

**Why:** Maximum efficiency. No decoder, no autoregressive loop, no token vocabulary. Pure classification. The entire model could be <50MB.

**Training data:** Same as above, but as tensors not text.

```python
import torch.nn as nn

class NarrativeClassifier(nn.Module):
    def __init__(self, input_dim=64, d_model=256, n_heads=4, n_layers=6):
        super().__init__()
        self.proj = nn.Linear(input_dim, d_model)
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=d_model, nhead=n_heads, batch_first=True
        )
        self.encoder = nn.TransformerEncoder(encoder_layer, n_layers)
        
        self.action_head   = nn.Linear(d_model, 20)
        self.tone_head     = nn.Linear(d_model, 12)
        self.dynamic_head  = nn.Linear(d_model, 10)
        self.resonance_head = nn.Linear(d_model, 10)
    
    def forward(self, x):
        x = self.proj(x)
        x = self.encoder(x)
        return {
            "action":   self.action_head(x),
            "tone":     self.tone_head(x),
            "dynamic":  self.dynamic_head(x),
            "resonance": self.resonance_head(x),
        }
```

**Pros:** Tiny. Fastest possible inference. Full control over architecture. Could ship on mobile.

**Cons:** Most engineering effort. No pretraining — learns from scratch. Needs clean data.

**Verdict:** Overkill for a prototype. Right answer for a production game shipping to millions of devices.

## Recommended Path

```
Tier 1 (XGBoost)          → Validate the concept with real data
    ↓
Tier 2 (Fine-tuned 3B)    → Add nuance, generalize beyond rules
    ↓
Tier 3 (Custom multi-head) → Optimize for production
```

## Data Pipeline

The key insight: **the rule-based engine IS your data factory.**

```bash
# Generate training data
python terrarium.py --days 1000 --seed 0 --export training_data.jsonl
python terrarium.py --days 1000 --seed 1 --export training_data.jsonl
# ... repeat with varied seeds and character configs
```

Each line is a labeled example:

```json
{
  "input": {
    "initiator": {"rank": 1, "traits": ["paranoid", "proud"], "drives": {"control": 0.9}},
    "target": {"rank": 2, "traits": ["ambitious", "cunning"]},
    "relationship": {"trust": 0.3, "fear": 0.4, "affinity": 0.25, "count": 6},
    "context": {"period": "morning", "day": 2}
  },
  "output": {
    "action": "insult", "tone": "cold",
    "dynamic": "measured", "resonance": "new_rivalry"
  }
}
```

Then augment:

1. **Vary character configs** — different trait/drive combinations produce different decision patterns
2. **Add LLM-curated examples** — use a frontier model to generate scenario→code pairs that the rules wouldn't produce
3. **Human edit pass** — fix the 5% of outputs that feel wrong

## Evaluation

How do you know the classifier is good?

1. **Code accuracy** — predicted code matches rule-based baseline (for Tier 2+)
2. **Novel code combinations** — does it produce code patterns the rules didn't? Are they sensible?
3. **Character consistency** — does the paranoid duke stay paranoid across 1000 interactions?
4. **Human eval** — show readers 10 generated passages, ask "does this character feel consistent?"

## What We Can Do Right Now

1. Add `--export` flag to `terrarium.py` to dump training data
2. Build the XGBoost classifier in a notebook (~2 hours of work)
3. Compare XGBoost output to rule-based output on held-out simulations
4. If promising, set up LoRA fine-tune of a 3B model

The RTX 3080 in Megatron can handle Tier 2 training. No new hardware needed.
