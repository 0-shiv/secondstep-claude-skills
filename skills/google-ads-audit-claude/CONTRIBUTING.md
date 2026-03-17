# Contributing

Thank you for your interest in contributing to the Google Ads Audit skill for Claude Code.

## How to Contribute

### Reporting Issues

- Use GitHub Issues to report bugs or request features
- Include your Python version, OS, and Claude Code version
- For data parsing issues, include a sanitized sample CSV (remove account-specific data)

### Submitting Changes

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes following the code conventions below
4. Test your changes with sample data
5. Commit with a descriptive message
6. Push to your fork and open a Pull Request

### Code Conventions

**Python Scripts:**
- Follow PEP 8 style guidelines
- Use type hints for function signatures
- Include docstrings for all public functions
- Handle missing/malformed data gracefully (never crash on bad input)
- Use `os.path.abspath()` for all file paths

**Agent Files:**
- Follow the existing YAML frontmatter format
- Include execution steps, scoring criteria table, and JSON output format
- Scores must be on the 0-100 scale with documented sub-categories
- Include actionable recommendations (not just findings)

**Documentation:**
- Keep docs updated when changing functionality
- Include examples for any new commands or features

### Areas for Contribution

- Additional audit agents (e.g., Shopping campaigns, YouTube ads, App campaigns)
- Support for Google Ads API direct integration (currently CSV-only)
- Improved chart generation in PDF reports
- Localization for non-USD currencies
- Sample/test data for CI/CD
- Google Ads Script integration for automated exports

## Code of Conduct

Be respectful, constructive, and collaborative. We're all here to build better tools for the Google Ads community.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
