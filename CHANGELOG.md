# Changelog

All notable changes to nexus-pilot-fleet will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.1] - 2026-12-29

### Added
- MCP tool annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) on all 12 tools.

### Fixed
- SQLite connections are now closed explicitly, fixing Windows CI failures from locked database files during test cleanup.



### Added
- M8ven Verified Publisher badge in README.
- Codex MCP configuration snippet in README.
- `engines.node >= 18` declaration in package.json.
- This changelog.

### Changed
- npm keywords refreshed (added Codex; duplicates removed where present).
