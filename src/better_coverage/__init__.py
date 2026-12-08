"""Jest-style coverage tables for pytest.

`better_coverage` is a pytest plugin that prints pytest-cov results in the
same console format as Jest and Istanbul: a directory tree of files with
statement, branch and line percentages, the uncovered line ranges, and the
same colour thresholds.

## Installation

```bash
pip install better-coverage
```

The plugin registers itself through the `pytest11` entry point, so there
is nothing to configure and nothing to import.

## Usage

Run pytest with pytest-cov enabled:

```bash
pytest --cov=your_package --cov-report=xml
```

Add `--cov-branch` to fill in the branch column. When coverage is not
enabled, the plugin prints nothing.

## Example output

```text
-------------|---------|----------|---------|-------------------
File         | % Stmts | % Branch | % Lines | Uncovered Line #s
-------------|---------|----------|---------|-------------------
All files    |   62.50 |        ? |   62.50 |
 __init__.py |   50.00 |        ? |   50.00 | 6-8
 ops.py      |  100.00 |        ? |  100.00 |
-------------|---------|----------|---------|-------------------
```

The only public API is the hook in `better_coverage.reporter`, which pytest
calls for you.
"""

from importlib.metadata import version as _distribution_version


def version() -> str:
    """Return the installed version of better-coverage.

    Returns:
        Version string from the package metadata
    """
    return _distribution_version("better-coverage")
