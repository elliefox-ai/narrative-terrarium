#!/usr/bin/env python3
"""
Narrative Terrarium — a closed-system character simulation.

Six characters in a noble house. They scheme, fight, confide, and betray.
Compressed narrative codes drive curated prose. Relationships evolve.
Patterns emerge.

Usage:
    python terrarium.py                  # 5-day simulation
    python terrarium.py --days 10        # custom duration
    python terrarium.py --seed 42        # reproducible run
"""

import random
import sys
import argparse
from dataclasses import dataclass, field
from collections import defaultdict
from phrase_bank import BANK, RESONANCE, DYNAMIC_MODIFIERS, COUNT_TIERS, PRIOR_REFERENCES


# ============================================================
# PRONOUNS
# ============================================================

PRONOUNS = {
    "he":  {"his": "his",  "him": "him",  "He": "He",  "was": "was"},
    "she": {"his": "her",  "him": "her",  "He": "She", "was": "was"},
    "they": {"his": "their", "him": "them", "He": "They", "was": "were"},
}


# ============================================================
# CHARACTERS
# ============================================================

@dataclass
class Character:
    id: str
    name: str
    short: str
    role: str
    pronoun: str
    traits: list
    drives: dict       # drive: weight
    rank: int          # 1 = highest power
    energy: float      # probability of acting per period
    tone_weights: dict # tone: weight


CHARACTERS = [
    Character(
        "duke", "Duke Aldric Veylan", "Aldric", "Ruler of House Veylan",
        "he",
        traits=["paranoid", "measured", "proud"],
        drives={"control": 0.9, "loyalty": 0.7, "knowledge": 0.5},
        rank=1, energy=0.85,
        tone_weights={"paranoid": 0.3, "cold": 0.25, "measured": 0.2, "tense": 0.15, "formal": 0.1},
    ),
    Character(
        "heir", "Lady Sera Veylan", "Sera", "Heir to House Veylan",
        "she",
        traits=["ambitious", "cunning", "charming"],
        drives={"power": 0.9, "recognition": 0.6, "freedom": 0.5},
        rank=2, energy=0.9,
        tone_weights={"measured": 0.25, "warm": 0.2, "sardonic": 0.2, "cold": 0.15, "tense": 0.1, "playful": 0.1},
    ),
    Character(
        "bracht", "Commander Bracht", "Bracht", "Captain of the Guard",
        "he",
        traits=["loyal", "blunt", "disciplined"],
        drives={"duty": 0.9, "loyalty": 0.7, "strength": 0.4},
        rank=3, energy=0.7,
        tone_weights={"formal": 0.25, "tense": 0.25, "cold": 0.2, "measured": 0.15, "warm": 0.15},
    ),
    Character(
        "vorn", "Magister Vorn", "Vorn", "Royal Advisor and Scholar",
        "he",
        traits=["sardonic", "secretive", "brilliant"],
        drives={"knowledge": 0.8, "survival": 0.7, "influence": 0.6},
        rank=3, energy=0.8,
        tone_weights={"sardonic": 0.3, "measured": 0.25, "cold": 0.2, "paranoid": 0.15, "warm": 0.1},
    ),
    Character(
        "tessara", "Lady Tessara Kell", "Tessara", "Visiting Diplomat from House Kell",
        "she",
        traits=["warm", "calculating", "graceful"],
        drives={"information": 0.8, "advantage": 0.7, "alliance": 0.5},
        rank=4, energy=0.75,
        tone_weights={"warm": 0.3, "measured": 0.2, "sardonic": 0.2, "cold": 0.15, "playful": 0.15},
    ),
    Character(
        "wren", "Wren", "Wren", "Servant",
        "they",
        traits=["quiet", "observant", "underestimated"],
        drives={"knowledge": 0.9, "survival": 0.6, "justice": 0.4},
        rank=5, energy=0.6,
        tone_weights={"cold": 0.25, "measured": 0.25, "paranoid": 0.2, "sardonic": 0.15, "tense": 0.15},
    ),
]

HOUSE = "House Veylan"

PERIODS = ["Dawn", "Morning", "Afternoon", "Evening", "Night"]


# ============================================================
# RELATIONSHIP MODEL
# ============================================================

@dataclass
class Relationship:
    """Tracks the state between two characters."""
    trust: float = 0.5
    fear: float = 0.2
    affinity: float = 0.3
    interaction_count: int = 0
    last_action: str = None
    pair_history: list = field(default_factory=list)

    def dynamic(self):
        """Return the current power dynamic label."""
        if self.fear > 0.6:
            return "cornered"
        if self.trust < 0.2 and self.affinity < 0.2:
            return "escalating"
        if self.trust > 0.7 and self.affinity > 0.6:
            return "bonding"
        return None  # let the engine decide


# ============================================================
# ACTION EFFECTS ON RELATIONSHIPS
# ============================================================

ACTION_EFFECTS = {
    "insult":     {"trust": -0.15, "affinity": -0.10, "fear": +0.05},
    "compliment": {"trust": +0.10, "affinity": +0.05},
    "confide":    {"trust": +0.15, "affinity": +0.08},
    "spar":       {"trust": +0.05, "affinity": +0.05},
    "scheme":     {"trust": -0.03, "fear": +0.02},
    "command":    {"fear": +0.05},
    "bribe":      {"trust": +0.05, "fear": -0.03, "affinity": +0.03},
    "befriend":   {"trust": +0.10, "affinity": +0.10},
    "threaten":   {"trust": -0.10, "fear": +0.20},
    "gossip":     {"trust": -0.03},
    "provoke":    {"trust": -0.05, "affinity": -0.05},
    "report":     {"trust": +0.02},
    "advise":     {"trust": +0.05, "affinity": +0.03},
    "bestow":     {"trust": +0.10, "affinity": +0.08, "fear": -0.03},
}

ACTIONS = list(ACTION_EFFECTS.keys())


# ============================================================
# INTERACTION ENGINE
# ============================================================

class Engine:
    def __init__(self, seed=None):
        self.rng = random.Random(seed)
        self.relationships = {}
        self.pair_counts = defaultdict(int)  # (initiator_id, target_id) → count
        self.tick_history = []               # [(tick, char_id, action, target_id)]
        self.all_events = []                  # full event dicts for export
        self.characters = {c.id: c for c in CHARACTERS}
        
        # Initialize relationships
        ids = list(self.characters.keys())
        for i, a in enumerate(ids):
            for b in ids[i+1:]:
                key = tuple(sorted([a, b]))
                self.relationships[key] = Relationship()
    
    def get_relationship(self, a_id, b_id):
        key = tuple(sorted([a_id, b_id]))
        return self.relationships[key]
    
    def pick_target(self, initiator):
        """Choose interaction target based on drives and relationships."""
        candidates = [c for c in CHARACTERS if c.id != initiator.id]
        
        weights = []
        for target in candidates:
            rel = self.get_relationship(initiator.id, target.id)
            
            # Base weight from relationship state
            w = 1.0
            
            # Power-seekers target superiors and allies
            if "power" in initiator.drives:
                if target.rank <= initiator.rank:
                    w += initiator.drives["power"] * 0.5
                else:
                    w += initiator.drives["power"] * 0.2
            
            # Control-seekers target subordinates with low loyalty
            if "control" in initiator.drives:
                if target.rank > initiator.rank:
                    w += initiator.drives["control"] * 0.4
            
            # Knowledge-seekers target people with secrets or power
            if "knowledge" in initiator.drives:
                if target.rank <= 2:
                    w += initiator.drives["knowledge"] * 0.4
            
            # Low trust attracts conflict (they want to test enemies)
            if rel.trust < 0.3:
                w += 0.3
            # High affinity attracts interaction (they seek allies)
            if rel.affinity > 0.5:
                w += 0.3
            
            # Rank proximity matters
            if abs(initiator.rank - target.rank) <= 1:
                w += 0.2
            
            weights.append(max(w, 0.1))
        
        return self.rng.choices(candidates, weights=weights, k=1)[0]
    
    def choose_action(self, initiator, target):
        """Determine the action based on character drives and relationship."""
        rel = self.get_relationship(initiator.id, target.id)
        
        action_weights = {}
        
        for action in ACTIONS:
            w = 0.5  # base weight
            
            # Control drive → command, threaten, advise
            if "control" in initiator.drives:
                if action in ("command", "threaten", "advise"):
                    w += initiator.drives["control"] * 0.3
                if target.rank > initiator.rank and action in ("command", "report"):
                    w += initiator.drives["control"] * 0.2
            
            # Power drive → scheme, provoke, confide
            if "power" in initiator.drives:
                if action in ("scheme", "provoke", "confide"):
                    w += initiator.drives["power"] * 0.3
                if target.rank < initiator.rank and action == "scheme":
                    w += initiator.drives["power"] * 0.4
            
            # Knowledge drive → gossip, confide, advise
            if "knowledge" in initiator.drives:
                if action in ("gossip", "confide", "advise"):
                    w += initiator.drives["knowledge"] * 0.3
            
            # Loyalty drive → report, advise, spar
            if "loyalty" in initiator.drives:
                if action in ("report", "advise", "spar"):
                    w += initiator.drives["loyalty"] * 0.3
            
            # Duty drive → report, command, spar
            if "duty" in initiator.drives:
                if action in ("report", "command", "spar"):
                    w += initiator.drives["duty"] * 0.4
            
            # Survival drive → confide, befriend, report
            if "survival" in initiator.drives:
                if action in ("confide", "befriend", "report"):
                    w += initiator.drives["survival"] * 0.3
            
            # Information drive → gossip, confide, advise
            if "information" in initiator.drives:
                if action in ("gossip", "confide", "advise"):
                    w += initiator.drives["information"] * 0.4
            
            # Low trust → hostile actions
            if rel.trust < 0.3:
                if action in ("insult", "provoke", "scheme", "threaten"):
                    w += (0.3 - rel.trust) * 2
            
            # High trust → positive actions
            if rel.trust > 0.6:
                if action in ("confide", "compliment", "spar", "befriend", "bestow"):
                    w += (rel.trust - 0.6) * 2
            
            # High fear → submissive actions
            if rel.fear > 0.5:
                if action in ("report", "command" if initiator.rank < target.rank else "confide",):
                    w += (rel.fear - 0.5) * 1.5
            
            # High affinity → warm actions
            if rel.affinity > 0.5:
                if action in ("spar", "compliment", "confide", "befriend"):
                    w += (rel.affinity - 0.5) * 1.5
            
            # Rank: superiors command, subordinates report
            if initiator.rank < target.rank:
                if action == "command":
                    w += 0.4
            elif initiator.rank > target.rank:
                if action == "report":
                    w += 0.3
            
            action_weights[action] = max(w, 0.05)
        
        return self.rng.choices(
            list(action_weights.keys()),
            weights=list(action_weights.values()),
            k=1
        )[0]
    
    def choose_tone(self, initiator):
        """Choose tone based on character personality."""
        tones = list(initiator.tone_weights.keys())
        weights = list(initiator.tone_weights.values())
        return self.rng.choices(tones, weights=weights, k=1)[0]
    
    def determine_dynamic(self, initiator, target, action):
        """Determine the power dynamic of this interaction."""
        rel = self.get_relationship(initiator.id, target.id)
        
        # Check relationship's own dynamic first
        dyn = rel.dynamic()
        if dyn:
            return dyn
        
        options = []
        if initiator.rank < target.rank:
            options = ["dominant", "testing", "measured" if "measured" in initiator.traits else "cold"]
        elif initiator.rank > target.rank:
            options = ["testing", "masking", "submissive", "equal"]
        else:
            options = ["equal", "escalating", "bonding", "performing"]
        
        # Action-specific dynamics
        if action == "scheme":
            options = ["masking", "testing", "performing"]
        elif action == "spar":
            options = ["equal", "escalating", "bonding"]
        elif action == "threaten":
            options = ["dominant", "cornered", "escalating"]
        elif action == "confide":
            options = ["bonding", "masking", "equal"]
        elif action == "command":
            options = ["dominant", "performing"]
        
        return self.rng.choice(options)
    
    def determine_resonance(self, initiator, target, action, rel):
        """Determine what lingers after this interaction."""
        count = self.pair_counts[(initiator.id, target.id)]
        
        if action in ("insult", "provoke", "threaten") and rel.trust < 0.2:
            return "new_rivalry"
        if action == "confide" and rel.trust > 0.5:
            return "shared_secret"
        if action == "scheme":
            return "hidden_agenda"
        if action == "spar" and count > 2:
            return "grudging_respect"
        if action in ("compliment", "bestow") and rel.affinity > 0.5:
            return "deepened_bond"
        if action == "threaten":
            return "wounded_pride"
        if action == "command" and initiator.rank == 1:
            return "quiet_dominance"
        if action == "confide" and rel.trust < 0.4:
            return "unsettled_debt"
        
        # Default: pick based on relationship state
        if rel.trust < 0.3:
            return "shifted_loyalty"
        if rel.affinity > 0.5:
            return "deepened_bond"
        
        return self.rng.choice(list(RESONANCE.keys()))
    
    def update_relationship(self, initiator, target, action):
        """Apply relationship effects of the action."""
        rel = self.get_relationship(initiator.id, target.id)
        effects = ACTION_EFFECTS.get(action, {})
        
        for attr, delta in effects.items():
            current = getattr(rel, attr)
            setattr(rel, attr, max(0.0, min(1.0, current + delta)))
        
        rel.interaction_count += 1
        rel.last_action = action
        self.pair_counts[(initiator.id, target.id)] += 1
        rel.pair_history.append(action)
    
    def step(self, tick, period_name):
        """Run one time period. Returns list of (initiator, target, action, tone, dynamic, resonance, codes)."""
        events = []
        
        # Shuffle character order for this period
        order = self.rng.sample(CHARACTERS, len(CHARACTERS))
        
        for char in order:
            if self.rng.random() > char.energy:
                continue
            
            target = self.pick_target(char)
            action = self.choose_action(char, target)
            tone = self.choose_tone(char)
            dynamic = self.determine_dynamic(char, target, action)
            rel = self.get_relationship(char.id, target.id)
            resonance = self.determine_resonance(char, target, action, rel)
            
            # Check if we have this (action, tone) in the bank
            if (action, tone) not in BANK:
                # Find closest available tone
                available_tones = [t for (a, t) in BANK if a == action]
                if available_tones:
                    # Pick the one closest to the character's preference
                    tone = self.rng.choice(available_tones)
                else:
                    # Action not in bank at all — skip
                    continue
            
            self.update_relationship(char, target, action)
            
            count = self.pair_counts[(char.id, target.id)]
            self.tick_history.append((tick, char.id, action, target.id))
            
            events.append({
                "initiator": char,
                "target": target,
                "action": action,
                "tone": tone,
                "dynamic": dynamic,
                "resonance": resonance,
                "count": count,
                "tick": tick,
                "period": period_name,
            })
            self.all_events.append(events[-1])
        
        return events


# ============================================================
# NARRATIVE DECODER
# ============================================================

class Narrator:
    def __init__(self, engine):
        self.engine = engine
    
    def fill_template(self, template, initiator, target):
        """Fill in variable placeholders."""
        ip = PRONOUNS[initiator.pronoun]
        tp = PRONOUNS[target.pronoun]
        
        return template.format(
            i=initiator.short,
            t=target.short,
            i_his=ip["his"],
            i_him=ip["him"],
            i_He=ip["He"],
            t_his=tp["his"],
            t_him=tp["him"],
            t_role=target.role.lower(),
            f=HOUSE,
        )
    
    def decode(self, event):
        """Turn an event into narrative prose."""
        initiator = event["initiator"]
        target = event["target"]
        action = event["action"]
        tone = event["tone"]
        dynamic = event["dynamic"]
        resonance = event["resonance"]
        count = event["count"]
        
        parts = []
        
        # Main passage from phrase bank
        templates = BANK.get((action, tone), BANK.get((action, "measured"), []))
        if not templates:
            return f"{initiator.short} {action}ed {target.short}."
        
        template = self.engine.rng.choice(templates)
        parts.append(self.fill_template(template, initiator, target))
        
        # Dynamic modifier
        dyn_templates = DYNAMIC_MODIFIERS.get(dynamic, [])
        if dyn_templates:
            dyn = self.fill_template(self.engine.rng.choice(dyn_templates), initiator, target)
            parts.append(dyn)
        
        # Context-aware continuation (repetition tracking)
        tier = self._get_count_tier(count)
        if tier and tier in ("emerging", "habit", "defining"):
            tier_templates = self._get_tier_templates(tier)
            if tier_templates:
                cont = self.fill_template(self.engine.rng.choice(tier_templates), initiator, target)
                parts.append(cont)
        
        # Prior event reference
        prior = self._check_prior_events(initiator.id, target.id, action)
        if prior:
            parts.append(self.fill_template(prior, initiator, target))
        
        # Resonance closer
        res_templates = RESONANCE.get(resonance, [])
        if res_templates:
            res = self.fill_template(self.engine.rng.choice(res_templates), initiator, target)
            parts.append(res)
        
        return " ".join(parts)
    
    def _get_count_tier(self, count):
        if count >= 7:
            return "defining"
        if count >= 4:
            return "habit"
        if count >= 2:
            return "emerging"
        return None
    
    def _get_tier_templates(self, tier):
        for threshold in sorted(COUNT_TIERS.keys(), reverse=True):
            if tier in COUNT_TIERS[threshold]:
                return COUNT_TIERS[threshold][tier]
        return None
    
    def _check_prior_events(self, initiator_id, target_id, current_action):
        """Check for interesting prior event combinations."""
        history = [
            (tick, char, act, tgt) for tick, char, act, tgt in self.engine.tick_history
            if char == initiator_id and tgt == target_id
        ]
        
        if not history:
            return None
        
        # Get the previous action
        prev_actions = [act for _, _, act, _ in history if act != current_action]
        if not prev_actions:
            return None
        
        prev = prev_actions[-1]
        key = (current_action, f"after_{prev}")
        
        return PRIOR_REFERENCES.get(key)


# ============================================================
# OUTPUT FORMATTING
# ============================================================

def format_event(event, prose):
    """Format a single event for display."""
    codes = f"[{event['action']}:{event['tone']}:{event['dynamic']}:{event['resonance']}]"
    header = f"  {event['initiator'].name} → {event['target'].name}"
    
    lines = []
    lines.append(header)
    lines.append(f"  {codes}")
    lines.append("")
    # Wrap prose at 70 chars, indented
    words = prose.split()
    line = "  "
    for word in words:
        if len(line) + len(word) + 1 > 72:
            lines.append(line.rstrip())
            line = "  "
        line += word + " "
    if line.strip():
        lines.append(line.rstrip())
    
    return "\n".join(lines)


def print_day_header(day, total_days):
    width = 60
    print()
    print("═" * width)
    title = f"DAY {day} of {total_days}"
    padding = (width - len(title)) // 2
    print(" " * padding + title)
    print("═" * width)


def print_period(name):
    print()
    print(f"─ {name} ─")
    print()


def print_relationship_summary(engine):
    """Print a summary of how relationships have evolved."""
    print()
    print("═" * 60)
    print("  RELATIONSHIP SUMMARY")
    print("═" * 60)
    print()
    
    seen = set()
    for (a_id, b_id), rel in sorted(engine.relationships.items()):
        pair = tuple(sorted([a_id, b_id]))
        if pair in seen:
            continue
        seen.add(pair)
        
        a = engine.characters[a_id]
        b = engine.characters[b_id]
        
        trust_bar = "░" * int(rel.trust * 10) + "░" * (10 - int(rel.trust * 10))
        trust_filled = "█" * int(rel.trust * 10) + "░" * (10 - int(rel.trust * 10))
        fear_filled = "█" * int(rel.fear * 10) + "░" * (10 - int(rel.fear * 10))
        aff_filled = "█" * int(rel.affinity * 10) + "░" * (10 - int(rel.affinity * 10))
        
        print(f"  {a.short:>10} ↔ {b.short:<10}  "
              f"trust={trust_filled}  fear={fear_filled}  bond={aff_filled}  "
              f"({rel.interaction_count} interactions)")


# ============================================================
# MAIN
# ============================================================

def main():
    parser = argparse.ArgumentParser(description="Narrative Terrarium")
    parser.add_argument("--days", type=int, default=5, help="Number of days to simulate")
    parser.add_argument("--seed", type=int, default=None, help="Random seed for reproducibility")
    parser.add_argument("--export", type=str, default=None, help="Export training data to JSONL file")
    args = parser.parse_args()
    
    engine = Engine(seed=args.seed)
    narrator = Narrator(engine)
    
    print()
    print("╔══════════════════════════════════════════════════════════╗")
    print("║          NARRATIVE TERRARIUM — House Veylan             ║")
    print("║          Six characters. One house. No exit.            ║")
    print("╚══════════════════════════════════════════════════════════╝")
    
    # Print character roster
    print()
    print("  DRAMATIS PERSONAE")
    print("  " + "─" * 50)
    for c in CHARACTERS:
        drives_str = ", ".join(c.drives.keys())
        print(f"  {c.name:30s}  Rank {c.rank}")
        print(f"  {'':30s}  Drives: {drives_str}")
        print()
    
    for day in range(1, args.days + 1):
        print_day_header(day, args.days)
        
        for period in PERIODS:
            print_period(period)
            
            events = engine.step(day, period)
            
            if not events:
                print("  (quiet)")
                continue
            
            for event in events:
                prose = narrator.decode(event)
                print(format_event(event, prose))
                print()
    
    print_relationship_summary(engine)
    print()
    print("═" * 60)
    print("  END OF SIMULATION")
    print("═" * 60)
    print()

    # Export training data if requested
    if args.export:
        import json
        with open(args.export, "w") as f:
            for event in engine.all_events:
                char = event["initiator"]
                target = event["target"]
                rel = engine.get_relationship(char.id, target.id)
                entry = {
                    "input": {
                        "initiator": {
                            "id": char.id, "rank": char.rank,
                            "traits": char.traits, "drives": char.drives,
                        },
                        "target": {
                            "id": target.id, "rank": target.rank,
                            "traits": target.traits,
                        },
                        "relationship": {
                            "trust": round(rel.trust, 3),
                            "fear": round(rel.fear, 3),
                            "affinity": round(rel.affinity, 3),
                            "interaction_count": rel.interaction_count,
                        },
                        "context": {"tick": event["tick"]},
                    },
                    "output": {
                        "action": event["action"],
                        "tone": event["tone"],
                        "dynamic": event["dynamic"],
                        "resonance": event["resonance"],
                    },
                }
                f.write(json.dumps(entry) + "\n")
        print(f"  Training data exported to {args.export} ({len(engine.all_events)} examples)")
        print()


if __name__ == "__main__":
    main()
