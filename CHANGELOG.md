# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.2] - 2026-12-29

### Changed

- Update ntc-templates to 9.4.1 and rich to 15.0.0.

### Fixed

- Cisco IOS: serial numbers containing a hyphen are no longer cut off in the
  inventory.

## [0.2.1] - 2026-11-08

### Security

- Update cryptography, paramiko, pynacl and pygments to releases without
  known vulnerabilities.

### Changed

- README documents all options, exit codes and the license.

## [0.2.0] - 2026-10-22

### Added

- Rewrite as a Python package with a command line, a Python API and portable
  binaries for Windows and Linux.

[Unreleased]: https://github.com/SG303/sshawk/compare/v0.2.2...HEAD
[0.2.2]: https://github.com/SG303/sshawk/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/SG303/sshawk/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/SG303/sshawk/releases/tag/v0.2.0
