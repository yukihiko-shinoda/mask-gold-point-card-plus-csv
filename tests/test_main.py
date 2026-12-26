"""Tests for main.py."""

import runpy
from typing import TYPE_CHECKING

import pytest

from main import MaskingGoldPointCardPlusCSV
from main import main
from main import mask
from tests.conftest import EXPECTED_ROWS
from tests.conftest import MAIN_PATH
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

    def test_init(self, input_csv: "Path") -> None:
        masking = MaskingGoldPointCardPlusCSV(input_csv, USED_STORE_TO_EXCLUDE)
        assert masking.output_file_name == input_csv.with_name("202602_masked.csv")

    def test_write_masked(self, input_csv: "Path") -> None:
        MaskingGoldPointCardPlusCSV(input_csv, USED_STORE_TO_EXCLUDE).write_masked()
        assert read_rows(input_csv.with_name("202602_masked.csv")) == EXPECTED_ROWS


class TestMain:
    """Tests for main() and running as a script."""

    @pytest.mark.usefixtures("argv_main")
    def test_main(self, input_csv: "Path") -> None:
        main()
        assert read_rows(input_csv.with_name("202602_masked.csv")) == EXPECTED_ROWS

    @pytest.mark.usefixtures("argv_script")
    def test_run_as_script(self, input_csv: "Path") -> None:
        runpy.run_path(str(MAIN_PATH), run_name="__main__")
        assert read_rows(input_csv.with_name("202602_masked.csv")) == EXPECTED_ROWS
