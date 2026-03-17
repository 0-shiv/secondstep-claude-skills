# Contributing to Negative Keywords Claude

Thank you for considering contributing to this project.

## How to Contribute

### Adding Industry Lists
1. Create a new file in `lists/` named `{industry}-negatives.txt`
2. Include 50-200 terms, one per line
3. Add category comments with `#` prefix
4. Update `skills/neg-industry-lists/SKILL.md` with the new industry
5. Submit a pull request

### Improving Existing Lists
- Found a term that shouldn't be negative for a given industry? Open an issue.
- Have terms to add? Submit a PR with the additions and reasoning.

### Improving Skills
- Each skill file in `skills/*/SKILL.md` should be self-contained and 500+ words
- Include examples, step-by-step processes, and integration notes
- Follow the existing format and tone

### Python Scripts
- Scripts should work with Python 3.8+
- Keep dependencies minimal (pandas only)
- Include docstrings and type hints
- Handle edge cases in CSV parsing (Google Ads exports vary)

## Code Style
- Python: Follow PEP 8
- Markdown: Use ATX-style headers (`#`), keep lines under 120 characters
- Lists: One term per line, lowercase, `#` comments for categories

## Pull Request Process
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test with sample data if modifying scripts
5. Submit a pull request with a clear description

## Reporting Issues
- Include the command you ran
- Include the error message or unexpected behavior
- Include sample data if relevant (anonymize sensitive data)

## License
By contributing, you agree that your contributions will be licensed under the MIT License.
