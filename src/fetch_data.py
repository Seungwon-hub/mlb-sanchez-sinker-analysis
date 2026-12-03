"""Cristopher Sánchez (MLBAM ID 650911) Statcast 투구 데이터를 받아 data/pitcher.csv로 저장합니다."""
from pathlib import Path

from pybaseball import statcast_pitcher

PITCHER_ID = 650911
START, END = "2023-03-01", "2026-11-05"

out = Path(__file__).resolve().parents[1] / "data" / "pitcher.csv"
out.parent.mkdir(parents=True, exist_ok=True)

raw = statcast_pitcher(START, END, PITCHER_ID)
raw.to_csv(out, index=False)
print(f"saved {len(raw):,} pitches -> {out}")
