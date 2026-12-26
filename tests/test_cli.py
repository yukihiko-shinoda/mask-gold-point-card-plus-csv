# SPDX-FileCopyrightText: Copyright (c) 2026 Yukihiko Shinoda
# SPDX-License-Identifier: MIT
"""Tests for cli.py."""

from typing import TYPE_CHECKING

import pytest

from maskgoldpointcardpluscsv.cli import main
from tests.conftest import EXPECTED_ROWS
from tests.conftest import read_rows

if TYPE_CHECKING:
    from pathlib import Path


class TestMain:
    """Tests for main()."""

    @pytest.mark.usefixtures("argv")
    def test_writes_masked_csv(self, input_csv: Path) -> None:
        main()
        assert read_rows(input_csv.with_name("202602_masked.csv")) == EXPECTED_ROWS
