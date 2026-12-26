# Mask Gold Point Card Plus CSV

[![Test](https://github.com/yukihiko-shinoda/mask-gold-point-card-plus-csv/workflows/Test/badge.svg)](https://github.com/yukihiko-shinoda/mask-gold-point-card-plus-csv/actions?query=workflow%3ATest)
[![CodeQL](https://github.com/yukihiko-shinoda/mask-gold-point-card-plus-csv/actions/workflows/github-code-scanning/codeql/badge.svg)](https://github.com/yukihiko-shinoda/mask-gold-point-card-plus-csv/actions/workflows/github-code-scanning/codeql)
[![Code Coverage](https://qlty.sh/gh/yukihiko-shinoda/projects/mask-gold-point-card-plus-csv/coverage.svg)](https://qlty.sh/gh/yukihiko-shinoda/projects/mask-gold-point-card-plus-csv)
[![Maintainability](https://qlty.sh/gh/yukihiko-shinoda/projects/mask-gold-point-card-plus-csv/maintainability.svg)](https://qlty.sh/gh/yukihiko-shinoda/projects/mask-gold-point-card-plus-csv)
[![Dependabot](https://flat.badgen.net/github/dependabot/yukihiko-shinoda/mask-gold-point-card-plus-csv?icon=dependabot)](https://github.com/yukihiko-shinoda/mask-gold-point-card-plus-csv/security/dependabot)
[![X URL](https://img.shields.io/twitter/url?style=social&url=https%3A%2F%2Fgithub.com%2Fyukihiko-shinoda%2Fmask-gold-point-card-plus-csv)](https://x.com/intent/post?text=Mask%20Gold%20Point%20Card%20Plus%20CSV&url=https%3A%2F%2Fgithub.com%2Fyukihiko-shinoda%2Fmask-gold-point-card-plus-csv&hashtags=python)

Masks rows excluding target transaction row in Gold Point Card Plus CSV.

## Requirements

- [uv](https://docs.astral.sh/uv/)

## Usage

```bash
uv run mask-gold-point-card-plus-csv <file name> <exclude string from masking>
```

## Example

```bash
uv run mask-gold-point-card-plus-csv 202506.csv ソフトバンクでんき
```
