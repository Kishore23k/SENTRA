# Contributing to SENTRA

Thank you for your interest in contributing to SENTRA!

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow

## How to Contribute

### Reporting Issues

1. Check if issue already exists
2. Provide clear description
3. Include steps to reproduce
4. Share error messages and logs
5. Specify environment details

### Submitting Changes

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Write or update tests
5. Follow code style guidelines
6. Commit with clear messages: `git commit -m "feat: description"`
7. Push to your fork
8. Submit a pull request

## Development Setup

See [DEVELOPMENT.md](DEVELOPMENT.md)

## Code Style

### Python
```bash
# Format code
black .

# Check style
flake8 .

# Run type checking
mypy .
```

### TypeScript/React
```bash
# Format code
npm run format

# Check style
npm run lint
```

## Testing

### Backend
```bash
pytest
pytest -v
pytest --cov
```

### Frontend
```bash
npm test
npm run type-check
```

## Commit Messages

Follow conventional commits:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `style:` Code style
- `test:` Tests
- `chore:` Maintenance

Example: `feat: add sentiment trending graph`

## Pull Request Process

1. Update documentation
2. Add tests for new features
3. Update CHANGELOG
4. Ensure all tests pass
5. Request review from maintainers
6. Address feedback

## Areas for Contribution

- **Bug fixes** - Report and fix issues
- **Features** - New functionality
- **Documentation** - Improve guides
- **Testing** - Add test coverage
- **Performance** - Optimize code
- **Security** - Report vulnerabilities
- **UI/UX** - Design improvements

## Getting Help

- Check documentation
- Search existing issues
- Ask in discussions
- Contact maintainers

## License

By contributing, you agree your code will be under the same license as the project.

---

Thank you for making SENTRA better! 🚀
