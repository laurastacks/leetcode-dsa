# LeetCode DSA

A structured Python repository for practicing **Data Structures & Algorithms**, solving LeetCode problems, and preparing for technical interviews.

## Tech Stack

- Python 3.14
- [uv](https://docs.astral.sh/uv/) – Python and dependency management
- [pytest](https://docs.pytest.org/) – Testing
- [Ruff](https://docs.astral.sh/ruff/) – Linting and formatting

## Getting Started

Clone the repository and initialize the environment:

```powershell
git clone <repository-url>
cd leetcode-dsa

uv sync
```

Run the test suite:

```powershell
uv run pytest
```

## Project Structure

```text
leetcode-dsa/
├── solutions/     # LeetCode solutions organized by topic
├── tests/         # Individual problem tests
│   └── helpers/   # Shared data structures and utilities
├── docs/          # Progress, notes, and learning resources
├── .vscode/       # Editor configuration
├── pyproject.toml
├── uv.lock
└── README.md
```

## Common Commands

| Command | Description |
|---|---|
| `uv sync` | Install dependencies |
| `uv run pytest` | Run all tests |
| `uv run pytest tests/arrays_hashing/ -v` | Test a topic |
| `uv run pytest tests/arrays_hashing/test_p0001_two_sum.py -v` | Test one problem |
| `uv run ruff check .` | Lint code |
| `uv run ruff check . --fix` | Automatically fix supported lint issues |
| `uv run ruff format .` | Format Python files |
| `uv run ruff format --check .` | Check formatting |

## Solution Conventions

Each problem has a dedicated solution and corresponding test file.

```text
solutions/arrays_hashing/p0001_two_sum.py
tests/arrays_hashing/test_p0001_two_sum.py
```

Solutions follow LeetCode's expected submission format:

```python
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]: ...
```

Every solution should document:

- Problem ID, title, and difficulty
- Algorithmic pattern and approach
- Time and space complexity
- Important edge cases

## Learning Resources

- `docs/problem-index.md` – Problem index and completion status
- `docs/progress.md` – Learning progress
- `docs/complexity.md` – Big O reference
- `docs/python-for-dsa.md` – Useful Python techniques
- `docs/patterns/` – Algorithmic pattern notes
- `docs/lessons-learned.md` – Mistakes and key insights

## Learning Philosophy

The goal is to understand algorithms, not merely collect accepted submissions.

For every problem:

1. Understand the constraints.
2. Identify relevant patterns.
3. Consider a brute-force approach.
4. Analyze and optimize.
5. Implement and test.
6. Explain correctness and complexity.
7. Record the key insight.