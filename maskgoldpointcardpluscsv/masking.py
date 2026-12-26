# SPDX-FileCopyrightText: Copyright (c) 2025 Yukihiko Shinoda
# SPDX-License-Identifier: MIT
"""Masks rows excluding target transaction row in Gold Point Card Plus CSV."""

import csv
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import _csv
    from collections.abc import Iterator


def mask(line: list[str]) -> list[str]:
    """Mask second and seventh (if not empty) columns in the line."""
    masked_line = line.copy()
    masked_line[1] = "****"
    if masked_line[6]:
        masked_line[6] = "****"
    return masked_line


class MaskingGoldPointCardPlusCSV:
    """Masks rows excluding target transaction row in Gold Point Card Plus CSV."""

    def __init__(self, input_file_name: Path, used_store_to_exclude: str) -> None:
        self.input_file_name = input_file_name
        self.used_store_to_exclude = used_store_to_exclude
        self.output_file_name = Path(str(self.input_file_name).replace(".csv", "_masked.csv"))

    def write_masked(self) -> None:
        # newline="" lets csv.writer control line endings; otherwise Windows writes \r\r\n.
        with self.output_file_name.open("w", encoding="shift_jis_2004", newline="") as file:
            self._write_masked(csv.writer(file))

    def _write_masked(self, writer: _csv.Writer) -> None:
        # newline="" keeps newlines inside quoted fields as the csv module requires.
        with self.input_file_name.open("r", encoding="shift_jis_2004", newline="") as file:
            self.__write_masked(writer, iter(csv.reader(file)))

    def __write_masked(self, writer: _csv.Writer, lines: Iterator[list[str]]) -> None:
        # Copy the raw header line
        writer.writerow(next(lines))
        for line in lines:
            if self.used_store_to_exclude in line:
                writer.writerow(line)
                continue
            writer.writerow(mask(line))
