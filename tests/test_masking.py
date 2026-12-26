# SPDX-FileCopyrightText: Copyright (c) 2026 Yukihiko Shinoda
# SPDX-License-Identifier: MIT
"""Tests for masking.py."""

from typing import TYPE_CHECKING

from maskgoldpointcardpluscsv.masking import MaskingGoldPointCardPlusCSV
from maskgoldpointcardpluscsv.masking import mask
from tests.conftest import EXPECTED_ROWS
from tests.conftest import USED_STORE_TO_EXCLUDE
from tests.conftest import read_rows

if TYPE_CHECKING:
    from pathlib import Path


class TestMask:
    """Tests for mask()."""

    def test_masks_second_and_seventh_columns(self) -> None:
        line = ["2026/02/01", "store", "本人", "1回", "1000", "1000", "note"]
        assert mask(line) == ["2026/02/01", "****", "本人", "1回", "1000", "1000", "****"]

    def test_keeps_empty_seventh_column(self) -> None:
        line = ["2026/02/01", "store", "本人", "1回", "1000", "1000", ""]
        assert mask(line) == ["2026/02/01", "****", "本人", "1回", "1000", "1000", ""]

    def test_does_not_modify_argument(self) -> None:
        line = ["2026/02/01", "store", "本人", "1回", "1000", "1000", "note"]
        mask(line)
        assert line == ["2026/02/01", "store", "本人", "1回", "1000", "1000", "note"]


class TestMaskingGoldPointCardPlusCSV:
    """Tests for MaskingGoldPointCardPlusCSV."""

    def test_init(self, input_csv: Path) -> None:
        masking = MaskingGoldPointCardPlusCSV(input_csv, USED_STORE_TO_EXCLUDE)
        assert masking.output_file_name == input_csv.with_name("202602_masked.csv")

    def test_write_masked(self, input_csv: Path) -> None:
        MaskingGoldPointCardPlusCSV(input_csv, USED_STORE_TO_EXCLUDE).write_masked()
        assert read_rows(input_csv.with_name("202602_masked.csv")) == EXPECTED_ROWS
