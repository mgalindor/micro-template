# Changelog

Format based on [Keep a Changelog](https://keepachangelog.com/), versioning follows [SemVer](https://semver.org/).

## [1.0.1] - 2026-12-14

### Fixed

- `Dockerfile`: removed `--mount` flags to comply with Railway's build rules.

## [1.0.0] - 2026-12-14

### Added

- User management module: users, roles, JWT login and permission checks.
- `GET /api/info` with the API name and version.
- Frontend footer showing the frontend and API versions.
- `SafeText` type for text fields with a restricted character set.
- Date-prefixed Alembic migration filenames.
