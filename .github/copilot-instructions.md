# Repository Context

This is a Python Data Structures and Algorithms practice repository for LeetCode problems.
There is no application entry point or library package; the repository is organized around
standalone `Solution` classes and pytest cases.

The supported Python floor is `>=3.12`; the local environment is pinned by `.python-version`
to Python 3.15. README references 3.14, but the executable and project metadata are the
authoritative local setup.

## Environment and Commands

- Use `uv`; the project is not a packaged application (`[tool.uv] package = false`).
- Initialize dependencies with `uv sync` from the repository root.
- Use bash commands from the repository root.
- Run the complete test suite with `uv run pytest`.
- Run one topic directory with `uv run pytest tests/<topic>/ -v`.
- Run one problem test with `uv run pytest tests/<topic>/test_p<4-digit-id>_<slug>.py -v`.
- Run a named test with `uv run pytest tests/<topic>/test_p<4-digit-id>_<slug>.py::test_<name> -v`.
- Lint with `uv run ruff check .`; apply safe lint fixes with `uv run ruff check . --fix`.
- Check formatting with `uv run ruff format --check .`; format files with `uv run ruff format .`.
- pytest discovers `test_*.py` files under `tests/`; pytest configuration is in `pyproject.toml`.
- Do not add a build command: this repository has no package build step.

## Architecture

- `solutions/<topic>/p<4-digit-id>_<slug>.py` contains the implementation for one LeetCode problem.
- `tests/<topic>/test_p<4-digit-id>_<slug>.py` contains the corresponding pytest cases.
- A solution and its test use the same topic and four-digit problem ID/slug.
- Keep new test coverage beside the corresponding implementation; do not place practice
  solutions in an application-style entry point or package module.
- `docs/theory.md` is the only documentation file currently present. README learning-resource
  paths describe planned documentation that may not exist yet.
- The topic names use the repository's package directories:
  `arrays_hashing`, `two_pointers`, `sliding_window`, `binary_search`, `linked_lists`,
  `trees`, `tries`, `heaps`, `backtracking`, `graphs`, `dynamic_programming`,
  `greedy`, `intervals`, `math_geometry`, `stack_queue`, `binary_search_trees`,
  and `bit_manipulation`.
- `tests/helpers/linked_list.py` provides `ListNode`, `build_linked_list`, and
  `linked_list_to_list`.
- `tests/helpers/binary_tree.py` provides `TreeNode` and `build_tree` for level-order
  LeetCode-style tree inputs.

## Solution and Test Conventions

- Keep the problem implementation in `solutions/<topic>/p<4-digit-id>_<slug>.py`.
- Keep the matching test in `tests/<topic>/test_p<4-digit-id>_<slug>.py`.
- Implement a top-level `Solution` class and the exact LeetCode method name/signature.
  Preserve parameter and return types; do not add CLI behavior or extra public API.
- Use `from __future__ import annotations` in test helper classes for forward references.
- Linked-list and tree tests should use the shared helpers instead of defining duplicate
  `ListNode` or `TreeNode` implementations.
- Keep the test file importable and use representative examples, edge cases, and
  parametrization where it reduces repeated assertions.
- Document each solution with the problem ID, title, difficulty, algorithmic pattern,
  approach, time complexity, space complexity, and important edge cases.
- Add complexity and correctness reasoning appropriate to the chosen approach; the repository
  is for learning algorithm patterns, not only producing passing submissions.

## Code Style

- Ruff is configured for 88-character lines, Python 3.12 syntax, double quotes, and spaces.
- Ruff checks E, F, I, UP, and B rules.
- Format or lint the smallest affected files when iterating; run the full suite before
  considering a repository-wide change complete.
- The VS Code workspace uses `.venv/Scripts/python.exe`, enables pytest for `tests`, and
  formats/organizes imports on save with Ruff.
