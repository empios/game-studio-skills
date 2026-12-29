#!/usr/bin/env python3
"""Deterministic Monte Carlo combat/economy balance simulator template (stdlib only)."""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import Any

DEFAULT_CONFIG: dict[str, Any] = {
    "player_hp": 36,
    "energy_per_turn": 3,
    "enemy_hp": 44,
    "enemy_dmg_range": [6, 10],
    "max_turns": 20,
    "cards": [
        {"id": "knife", "cost": 1, "dmg": 6, "block": 0, "heal": 0},
        {"id": "kevlar", "cost": 1, "dmg": 0, "block": 7, "heal": 0},
        {"id": "shotgun", "cost": 2, "dmg": 14, "block": 0, "heal": 0},
        {"id": "medkit", "cost": 2, "dmg": 0, "block": 2, "heal": 9},
        {"id": "molotov", "cost": 2, "dmg": 11, "block": 0, "heal": 0},
    ],
}


def simulate_run(cfg: dict[str, Any], rng: random.Random, strategy: str) -> tuple[bool, int, dict[str, int]]:
    hp = int(cfg["player_hp"])
    max_hp = hp
    enemy_hp = int(cfg["enemy_hp"])
    dmg_lo, dmg_hi = int(cfg["enemy_dmg_range"][0]), int(cfg["enemy_dmg_range"][1])
    cards = list(cfg["cards"])
    picks: dict[str, int] = {c["id"]: 0 for c in cards}

    for turn in range(1, int(cfg["max_turns"]) + 1):
        energy = int(cfg["energy_per_turn"])
        block = 0
        hand = [rng.choice(cards) for _ in range(4)]

        if strategy == "aggro":
            hand.sort(key=lambda c: c["dmg"] / max(1, c["cost"]), reverse=True)
        elif strategy == "defensive":
            hand.sort(key=lambda c: (c["block"] + c["heal"] * 1.1) / max(1, c["cost"]), reverse=True)
        else:
            rng.shuffle(hand)

        for card in hand:
            if card["cost"] <= energy:
                energy -= int(card["cost"])
                enemy_hp -= int(card["dmg"])
                block += int(card["block"])
                hp = min(max_hp, hp + int(card["heal"]))
                picks[card["id"]] += 1

        if enemy_hp <= 0:
            return True, turn, picks

        incoming = max(0, rng.randint(dmg_lo, dmg_hi) - block)
        hp -= incoming
        if hp <= 0:
            return False, turn, picks

    return False, int(cfg["max_turns"]), picks


def main() -> int:
    parser = argparse.ArgumentParser(description="Seeded Monte Carlo game balance simulator.")
    parser.add_argument("--config", help="Optional JSON config overriding DEFAULT_CONFIG")
    parser.add_argument("--runs", type=int, default=500, help="Runs per strategy")
    parser.add_argument("--seed", type=int, default=42, help="Deterministic PRNG seed")
    parser.add_argument("--json", action="store_true", help="Emit JSON report")
    args = parser.parse_args()

    cfg = DEFAULT_CONFIG
    if args.config:
        cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))

    report: dict[str, Any] = {"seed": args.seed, "runsPerStrategy": args.runs, "strategies": {}}
    for strat in ("aggro", "defensive", "random"):
        rng = random.Random(args.seed)
        wins = 0
        total_turns = 0
        total_picks: dict[str, int] = {c["id"]: 0 for c in cfg["cards"]}
        for _ in range(args.runs):
            won, turns, picks = simulate_run(cfg, rng, strat)
            wins += int(won)
            total_turns += turns
            for k, v in picks.items():
                total_picks[k] += v
        report["strategies"][strat] = {
            "winrate": round(wins / max(1, args.runs), 4),
            "avgTurns": round(total_turns / max(1, args.runs), 2),
            "picks": total_picks,
        }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Balance Report (seed={args.seed}, runs={args.runs}/strategy):")
        for strat, data in report["strategies"].items():
            print(f"  - {strat:<10} winrate={data['winrate']:.1%}  avgTurns={data['avgTurns']:.2f}  picks={data['picks']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
