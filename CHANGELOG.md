# Changelog
## [0.4.0] - 2026-11-30
### Added
- Per-skill adaptive levels (`engine/levels.py`)
- `build_session` accepts a `levels` argument
- Tests for level updates and level-aware sessions

## [0.3.0] - 2026-11-29
### Added
- Session builder: 15 balanced questions, rising difficulty per round
- Scoring engine: points, speed bonus, per-skill scores, mistakes list
- Terminal version (`play.py`) and `docs/scoring.md`

## [0.2.0] - 2026-11-29
### Added
- Question generators for memory, pattern, observation, Stroop and reaction time
- Deterministic generation with seed and difficulty levels 1-5
- Automated tests (pytest) and GitHub Actions workflow
- `demo.py` script and `docs/question-generators.md`

## [0.1.0] - 2026-11-29
### Added
- Initial project structure
- Virtual environment and dependencies
- README and design decisions