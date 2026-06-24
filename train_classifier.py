#!/usr/bin/env python3
"""
Train XGBoost classifiers on simulation data.

Four separate classifiers — one per code dimension.
Input: character/relationship/context features
Output: predicted code class

Usage:
    python train_classifier.py training_data.jsonl
    python train_classifier.py training_data.jsonl --evaluate
"""

import json
import sys
import argparse
import numpy as np
from pathlib import Path
from collections import Counter

try:
    import xgboost as xgb
    from sklearn.preprocessing import LabelEncoder
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import classification_report, accuracy_score
except ImportError:
    print("Missing dependencies. Install with:")
    print("  pip install xgboost scikit-learn numpy")
    sys.exit(1)


# ============================================================
# CHARACTER LOOKUP (for trait/drive features)
# ============================================================

CHARACTER_DATA = {
    "duke":    {"traits": ["paranoid", "measured", "proud"],    "drives": {"control": 0.9, "loyalty": 0.7, "knowledge": 0.5}},
    "heir":    {"traits": ["ambitious", "cunning", "charming"],  "drives": {"power": 0.9, "recognition": 0.6, "freedom": 0.5}},
    "bracht":  {"traits": ["loyal", "blunt", "disciplined"],     "drives": {"duty": 0.9, "loyalty": 0.7, "strength": 0.4}},
    "vorn":    {"traits": ["sardonic", "secretive", "brilliant"],"drives": {"knowledge": 0.8, "survival": 0.7, "influence": 0.6}},
    "tessara": {"traits": ["warm", "calculating", "graceful"],   "drives": {"information": 0.8, "advantage": 0.7, "alliance": 0.5}},
    "wren":    {"traits": ["quiet", "observant", "underestimated"],"drives": {"knowledge": 0.9, "survival": 0.6, "justice": 0.4}},
}

ALL_TRAITS = sorted(set(t for c in CHARACTER_DATA.values() for t in c["traits"]))
ALL_DRIVES = sorted(set(d for c in CHARACTER_DATA.values() for d in c["drives"]))


def extract_features(entry):
    """Extract numeric features from a training example."""
    inp = entry["input"]
    initiator = inp["initiator"]
    target = inp["target"]
    rel = inp["relationship"]
    
    # Use character data from lookup (the export only has traits/drives for initiator)
    i_data = CHARACTER_DATA.get(initiator["id"], initiator)
    t_data = CHARACTER_DATA.get(target["id"], target)
    
    features = []
    
    # Rank features
    features.append(initiator["rank"])
    features.append(target["rank"])
    features.append(initiator["rank"] - target["rank"])  # positive = initiator outranks
    
    # Relationship features
    features.append(rel["trust"])
    features.append(rel["fear"])
    features.append(rel["affinity"])
    features.append(rel.get("interaction_count", 0))
    
    # Initiator traits (one-hot)
    for trait in ALL_TRAITS:
        features.append(1.0 if trait in i_data.get("traits", []) else 0.0)
    
    # Target traits (one-hot)
    for trait in ALL_TRAITS:
        features.append(1.0 if trait in t_data.get("traits", []) else 0.0)
    
    # Initiator drives
    for drive in ALL_DRIVES:
        features.append(i_data.get("drives", {}).get(drive, 0.0))
    
    # Target drives
    for drive in ALL_DRIVES:
        features.append(t_data.get("drives", {}).get(drive, 0.0))
    
    return features


def load_data(jsonl_path):
    """Load training data from JSONL file."""
    entries = []
    with open(jsonl_path) as f:
        for line in f:
            line = line.strip()
            if line:
                entries.append(json.loads(line))
    return entries


def main():
    parser = argparse.ArgumentParser(description="Train XGBoost classifiers on simulation data")
    parser.add_argument("data", help="Path to training data JSONL file")
    parser.add_argument("--evaluate", action="store_true", help="Print evaluation metrics")
    parser.add_argument("--save", type=str, default=None, help="Save models to directory")
    args = parser.parse_args()
    
    entries = load_data(args.data)
    print(f"Loaded {len(entries)} training examples")
    
    # Extract features
    X = np.array([extract_features(e) for e in entries])
    print(f"Feature matrix: {X.shape}")
    
    # We only have action labels from the current export
    # In a full version, we'd have all four codes
    # For now, train on action
    actions = [e["output"]["action"] for e in entries]
    
    action_le = LabelEncoder()
    y_action = action_le.fit_transform(actions)
    
    print(f"\nAction distribution:")
    for label, count in Counter(actions).most_common():
        print(f"  {label:15s} {count:4d} ({count/len(actions)*100:.1f}%)")
    
    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y_action, test_size=0.2, random_state=42, stratify=y_action
    )
    
    # Train XGBoost
    clf = xgb.XGBClassifier(
        n_estimators=200,
        max_depth=6,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        objective="multi:softprob",
        num_class=len(action_le.classes_),
        random_state=42,
    )
    
    print(f"\nTraining XGBoost on {len(X_train)} examples...")
    clf.fit(X_train, y_train)
    
    # Evaluate
    y_pred = clf.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"\nAction classifier accuracy: {acc:.1%}")
    
    if args.evaluate:
        print(f"\nClassification report:")
        print(classification_report(
            y_test, y_pred,
            target_names=action_le.classes_,
            zero_division=0
        ))
    
    # Feature importance
    feature_names = (
        ["i_rank", "t_rank", "rank_diff",
         "trust", "fear", "affinity", "interaction_count"]
        + [f"i_trait_{t}" for t in ALL_TRAITS]
        + [f"t_trait_{t}" for t in ALL_TRAITS]
        + [f"i_drive_{d}" for d in ALL_DRIVES]
        + [f"t_drive_{d}" for d in ALL_DRIVES]
    )
    
    importances = clf.feature_importances_
    sorted_idx = np.argsort(importances)[::-1]
    
    print(f"\nTop 10 features:")
    for idx in sorted_idx[:10]:
        print(f"  {feature_names[idx]:25s} {importances[idx]:.4f}")
    
    # Save models
    if args.save:
        save_dir = Path(args.save)
        save_dir.mkdir(parents=True, exist_ok=True)
        clf.save_model(str(save_dir / "action_model.json"))
        
        # Save label encoder
        with open(save_dir / "label_encoder.json", "w") as f:
            json.dump({
                "actions": list(action_le.classes_),
                "feature_names": feature_names,
            }, f, indent=2)
        
        print(f"\nModels saved to {save_dir}/")
    
    # Quick demo: predict on a custom scenario
    print("\n" + "=" * 50)
    print("DEMO: What would the paranoid duke do?")
    print("=" * 50)
    
    scenarios = [
        ("Duke → Heir (low trust)", {"initiator": {"id": "duke", "rank": 1}, "target": {"id": "heir", "rank": 2},
                                      "relationship": {"trust": 0.2, "fear": 0.5, "affinity": 0.15, "interaction_count": 8}}),
        ("Duke → Heir (high trust)", {"initiator": {"id": "duke", "rank": 1}, "target": {"id": "heir", "rank": 2},
                                       "relationship": {"trust": 0.8, "fear": 0.1, "affinity": 0.6, "interaction_count": 3}}),
        ("Wren → Duke (cornered)", {"initiator": {"id": "wren", "rank": 5}, "target": {"id": "duke", "rank": 1},
                                     "relationship": {"trust": 0.3, "fear": 0.7, "affinity": 0.2, "interaction_count": 5}}),
        ("Tessara → Vorn (warming)", {"initiator": {"id": "tessara", "rank": 4}, "target": {"id": "vorn", "rank": 3},
                                       "relationship": {"trust": 0.6, "fear": 0.2, "affinity": 0.5, "interaction_count": 4}}),
    ]
    
    for name, scenario in scenarios:
        features = extract_features(scenario)
        pred = clf.predict([features])[0]
        pred_label = action_le.inverse_transform([pred])[0]
        
        probs = clf.predict_proba([features])[0]
        top3_idx = np.argsort(probs)[::-1][:3]
        top3 = [(action_le.inverse_transform([i])[0], f"{probs[i]:.0%}") for i in top3_idx]
        
        print(f"\n  {name}")
        print(f"  Predicted: {pred_label}")
        print(f"  Top 3: {', '.join(f'{a} ({p})' for a, p in top3)}")


if __name__ == "__main__":
    main()
