"""Plot the planned S-curve of a renovation plan workbook."""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from plan import load_plan, planned_s_curve


def plot_curve(curve, output: Path) -> None:
    """Save a chart with daily planned hours as bars and cumulative % as a line."""
    fig, bars_axis = plt.subplots(figsize=(10, 5))
    bars_axis.bar(curve.index, curve["horas_previstas"], color="#c9d6e3", label="h/dia")
    bars_axis.set_ylabel("horas-homem previstas por dia")
    curve_axis = bars_axis.twinx()
    curve_axis.plot(
        curve.index, curve["avanco_previsto_pct"], color="#1f4e79", linewidth=2.5
    )
    curve_axis.set_ylim(0, 105)
    curve_axis.set_ylabel("avanço previsto acumulado (%)")
    bars_axis.set_title("Curva S planejada")
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(output, dpi=150)


def main() -> None:
    """Read the workbook, then write the planned curve as CSV and PNG."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, default=Path("data/obra_exemplo.xlsx"))
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    args = parser.parse_args()

    plan = load_plan(args.plan)
    curve = planned_s_curve(plan.tasks)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    curve.to_csv(args.output_dir / "curva_s_planejada.csv", float_format="%.2f")
    plot_curve(curve, args.output_dir / "curva_s_planejada.png")
    end = curve.index.max().date()
    total_hours = curve["horas_previstas"].sum()
    print(f"{len(plan.tasks)} tarefas, {total_hours:.0f} h-homem, fim {end}")


if __name__ == "__main__":
    main()
