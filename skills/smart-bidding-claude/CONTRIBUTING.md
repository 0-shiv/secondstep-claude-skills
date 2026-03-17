# Contributing to Smart Bidding Claude

Thanks for your interest in contributing! This project helps Google Ads professionals audit and optimize their Smart Bidding configurations using Claude Code.

## How to Contribute

### Reporting Issues

- Use GitHub Issues to report bugs or suggest features
- Include sample data (anonymized) when reporting analysis issues
- Specify which `/bid` command is affected

### Submitting Changes

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Make your changes
4. Test with sample campaign data
5. Commit with a clear message (`git commit -m "Add portfolio overlap detection"`)
6. Push to your fork (`git push origin feature/your-feature`)
7. Open a Pull Request

### Code Standards

- **SKILL.md files**: Keep under 500 lines. Use the existing frontmatter format.
- **Python scripts**: Follow PEP 8. Use type hints. Include docstrings.
- **Directory names**: Use kebab-case (`bid-strategy-audit`, not `bidStrategyAudit`).
- **Agent files**: One agent per file in `agents/`. Use descriptive filenames.

### What We Need Help With

- Additional bid strategy analysis patterns
- Support for more data input formats (Google Ads API v17+, SA360 exports)
- Benchmark data for different industries and campaign types
- Localization of recommendations for non-USD currencies
- Edge case handling (seasonal accounts, low-volume campaigns)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
