# Contributing to PyDevKit

Thanks for your interest in contributing! PyDevKit is a beginner-friendly
project, and contributions of all sizes are welcome.

## Getting started

1. Fork the repository and clone your fork.
2. Create a branch: `git checkout -b my-change`
3. Install the test dependency: `pip install pytest`
4. Make your change, then run the tests: `python -m pytest`
5. Commit, push, and open a pull request.

You can also edit files directly in the GitHub web editor and open a
pull request from there — no local setup required. GitHub Actions will
run the test suite on your pull request automatically.

## Guidelines

- **Standard library only.** PyDevKit intentionally has no runtime
  dependencies. Please don't add third-party packages to the library code.
- **Keep it beginner-friendly.** Prefer clear names and simple code over
  clever one-liners. Add a short docstring to new public functions.
- **Add tests.** Every new feature or bug fix should come with a pytest
  test in `tests/`.
- **One tool per module.** New tools get their own module in
  `src/pydevkit/` and a matching CLI sub-command in `cli.py`.
- **Be safe with files.** Anything that moves or deletes files must
  support a dry-run/preview mode and never overwrite existing files.

## Reporting bugs and requesting features

Please use the issue templates — they ask for the details that make an
issue easy to reproduce and fix.

## Code of conduct

Be kind and constructive. Assume good intent, explain your reasoning,
and remember many contributors are learning.
