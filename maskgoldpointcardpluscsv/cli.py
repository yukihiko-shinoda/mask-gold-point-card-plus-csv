# SPDX-FileCopyrightText: Copyright (c) 2026 Yukihiko Shinoda
# SPDX-License-Identifier: MIT
"""Command line interface."""

import sys
from pathlib import Path

from maskgoldpointcardpluscsv.masking import MaskingGoldPointCardPlusCSV


def main() -> None:
    input_file_name = Path(sys.argv[1])
    used_store_to_exclude = sys.argv[2]
    MaskingGoldPointCardPlusCSV(input_file_name, used_store_to_exclude).write_masked()
