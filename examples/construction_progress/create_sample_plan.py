# ruff: noqa: E501  (wide rows keep the sample table readable)
"""Generate a sample renovation plan workbook used by the prototype."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

AREAS = [
    # area_id, name, floor-plan rectangle in metres (x_min, y_min, x_max, y_max)
    ("A1", "Cozinha", 0.0, 0.0, 4.0, 4.0),
    ("A2", "Banheiro", 4.0, 0.0, 8.0, 4.0),
    ("A3", "Sala", 0.0, 4.0, 4.0, 8.0),
    ("A4", "Quarto", 4.0, 4.0, 8.0, 8.0),
]

TEAM = [
    # person_id, name, role, vest_color, hourly_cost (BRL)
    ("P1", "Carlos", "Pedreiro", "laranja", 45.0),
    ("P2", "Joao", "Servente", "amarelo", 25.0),
    ("P3", "Marcos", "Eletricista", "azul", 55.0),
    ("P4", "Ana", "Encanadora", "verde", 55.0),
    ("P5", "Rita", "Pintora", "vermelho", 40.0),
    ("P6", "Paulo", "Gesseiro", "roxo", 45.0),
]

TASKS = [
    # task_id, task, area_id, person_id, start, working_days, man_hours,
    # quantity, unit, predecessor
    (
        "T01",
        "Demolicao de revestimentos",
        "A1",
        "P2",
        "2027-01-04",
        3,
        24,
        30,
        "m2",
        "",
    ),
    (
        "T02",
        "Demolicao de revestimentos",
        "A2",
        "P2",
        "2027-01-07",
        3,
        24,
        22,
        "m2",
        "",
    ),
    (
        "T03",
        "Instalacoes hidraulicas",
        "A2",
        "P4",
        "2027-01-12",
        4,
        32,
        12,
        "pontos",
        "T02",
    ),
    (
        "T04",
        "Instalacoes hidraulicas",
        "A1",
        "P4",
        "2027-01-18",
        3,
        24,
        8,
        "pontos",
        "T01",
    ),
    (
        "T05",
        "Instalacoes eletricas",
        "A1",
        "P3",
        "2027-01-11",
        3,
        24,
        15,
        "pontos",
        "T01",
    ),
    ("T06", "Instalacoes eletricas", "A3", "P3", "2027-01-14", 3, 24, 18, "pontos", ""),
    ("T07", "Instalacoes eletricas", "A4", "P3", "2027-01-19", 3, 24, 14, "pontos", ""),
    ("T08", "Impermeabilizacao", "A2", "P1", "2027-01-18", 2, 16, 10, "m2", "T03"),
    ("T09", "Contrapiso", "A1", "P1", "2027-01-21", 2, 16, 12, "m2", "T04"),
    ("T10", "Contrapiso", "A2", "P1", "2027-01-25", 2, 16, 6, "m2", "T08"),
    ("T11", "Revestimento ceramico", "A1", "P1", "2027-01-27", 5, 40, 30, "m2", "T09"),
    ("T12", "Revestimento ceramico", "A2", "P1", "2027-02-03", 5, 40, 22, "m2", "T10"),
    ("T13", "Forro de gesso", "A3", "P6", "2027-01-25", 3, 24, 20, "m2", "T06"),
    ("T14", "Forro de gesso", "A4", "P6", "2027-01-28", 3, 24, 14, "m2", "T07"),
    ("T15", "Forro de gesso", "A2", "P6", "2027-02-10", 2, 16, 6, "m2", "T12"),
    ("T16", "Pintura", "A3", "P5", "2027-02-02", 4, 32, 70, "m2", "T13"),
    ("T17", "Pintura", "A4", "P5", "2027-02-08", 3, 24, 50, "m2", "T14"),
    ("T18", "Pintura", "A1", "P5", "2027-02-11", 2, 16, 35, "m2", "T11"),
    ("T19", "Loucas e metais", "A2", "P4", "2027-02-15", 2, 16, 6, "pecas", "T15"),
    ("T20", "Limpeza final", "A3", "P2", "2027-02-17", 2, 16, 64, "m2", "T19"),
]

CAMERAS = [
    # camera_id, mount position, covered area_ids
    ("C1", "canto noroeste", "A1;A3"),
    ("C2", "canto nordeste", "A2;A4"),
    ("C3", "canto sudoeste", "A1;A2"),
    ("C4", "canto sudeste", "A3;A4"),
]


def build_sheets() -> dict[str, pd.DataFrame]:
    """Return the sample plan as one DataFrame per workbook sheet."""
    return {
        "Ambientes": pd.DataFrame(
            AREAS, columns=["area_id", "ambiente", "x_min", "y_min", "x_max", "y_max"]
        ),
        "Equipe": pd.DataFrame(
            TEAM, columns=["pessoa_id", "nome", "funcao", "cor_colete", "custo_hora"]
        ),
        "Tarefas": pd.DataFrame(
            TASKS,
            columns=[
                "tarefa_id",
                "tarefa",
                "area_id",
                "pessoa_id",
                "inicio",
                "dias_uteis",
                "horas_homem",
                "quantidade",
                "unidade",
                "predecessora",
            ],
        ),
        "Cameras": pd.DataFrame(
            CAMERAS, columns=["camera_id", "posicao", "areas_cobertas"]
        ),
    }


def main() -> None:
    """Write the sample workbook to the path given on the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("data/obra_exemplo.xlsx"))
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(args.output) as writer:
        for name, frame in build_sheets().items():
            frame.to_excel(writer, sheet_name=name, index=False)
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
