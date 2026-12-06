"""Load a renovation plan workbook and compute its planned S-curve."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

REQUIRED_SHEETS = ("Ambientes", "Equipe", "Tarefas", "Cameras")


@dataclass
class Plan:
    """Sheets of a renovation plan workbook."""

    areas: pd.DataFrame
    team: pd.DataFrame
    tasks: pd.DataFrame
    cameras: pd.DataFrame


def load_plan(path: Path) -> Plan:
    """Read the workbook, validate its sheets and derive each task's end date."""
    sheets = pd.read_excel(path, sheet_name=None)
    missing = [name for name in REQUIRED_SHEETS if name not in sheets]
    if missing:
        raise ValueError(f"workbook is missing sheets: {missing}")

    tasks = sheets["Tarefas"].copy()
    tasks["inicio"] = pd.to_datetime(tasks["inicio"])
    # End date is the last working day the task occupies (Mon-Fri calendar).
    end_days = np.busday_offset(
        tasks["inicio"].to_numpy(dtype="datetime64[D]"),
        tasks["dias_uteis"].to_numpy() - 1,
        roll="forward",
    )
    tasks["fim"] = pd.to_datetime(end_days)
    return Plan(
        areas=sheets["Ambientes"],
        team=sheets["Equipe"],
        tasks=tasks,
        cameras=sheets["Cameras"],
    )


def planned_daily_hours(tasks: pd.DataFrame) -> pd.DataFrame:
    """Spread each task's man-hours evenly across its working days."""
    rows = []
    for task in tasks.itertuples():
        days = pd.bdate_range(task.inicio, task.fim)
        per_day = task.horas_homem / len(days)
        rows.extend((task.tarefa_id, day, per_day) for day in days)
    return pd.DataFrame(rows, columns=["tarefa_id", "data", "horas_previstas"])


def planned_s_curve(tasks: pd.DataFrame) -> pd.DataFrame:
    """Return planned daily and cumulative progress, weighted by man-hours."""
    daily = planned_daily_hours(tasks).groupby("data")["horas_previstas"].sum()
    calendar = pd.bdate_range(daily.index.min(), daily.index.max())
    daily = daily.reindex(calendar, fill_value=0.0)
    total = daily.sum()
    curve = pd.DataFrame(
        {
            "horas_previstas": daily.to_numpy(),
            "horas_acumuladas": np.cumsum(daily.to_numpy()),
        },
        index=pd.Index(calendar, name="data"),
    )
    curve["avanco_previsto_pct"] = 100.0 * curve["horas_acumuladas"] / total
    return curve
