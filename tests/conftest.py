# SPDX-FileCopyrightText: Copyright (c) 2026 Yukihiko Shinoda
# SPDX-License-Identifier: MIT
"""Fixtures for tests."""

import csv
import sys
from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    from pathlib import Path

ENCODING = "shift_jis_2004"
USED_STORE_TO_EXCLUDE = "ソフトバンクでんき"
HEADER = ("利用日", "利用店名", "利用者", "支払方法", "利用金額", "支払金額", "備考")
INPUT_ROWS = (
    HEADER,
    ("2026/02/01", "ヨドバシカメラ", "本人", "1回", "1000", "1000", "メモ"),
    ("2026/02/05", USED_STORE_TO_EXCLUDE, "本人", "1回", "5000", "5000", "電気料金"),
    ("2026/02/10", "コンビニ", "家族", "1回", "300", "300", ""),
)
EXPECTED_ROWS = (
    HEADER,
    ("2026/02/01", "****", "本人", "1回", "1000", "1000", "****"),
    ("2026/02/05", USED_STORE_TO_EXCLUDE, "本人", "1回", "5000", "5000", "電気料金"),
    ("2026/02/10", "****", "家族", "1回", "300", "300", ""),
)


def read_rows(path: Path) -> tuple[tuple[str, ...], ...]:
    with path.open("r", encoding=ENCODING, newline="") as file:
        return tuple(tuple(row) for row in csv.reader(file))


@pytest.fixture(name="input_csv")
def fixture_input_csv(tmp_path: Path) -> Path:
    """Create an input CSV file in the temporary directory."""
    path = tmp_path / "202602.csv"
    with path.open("w", encoding=ENCODING, newline="") as file:
        csv.writer(file).writerows(INPUT_ROWS)
    return path


@pytest.fixture
def argv(input_csv: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "argv", ["mask-gold-point-card-plus-csv", str(input_csv), USED_STORE_TO_EXCLUDE])
