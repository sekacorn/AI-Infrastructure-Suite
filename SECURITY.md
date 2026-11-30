# Security policy

## Supported versions

AI Infrastructure Suite is Beta software. Security fixes are applied to the latest release only.

| Version | Supported |
|---|---|
| `0.2.0b5` | yes |
| `0.2.0b4` | no |
| `0.2.0b3` | no |
| `0.2.0b2` | no |
| `0.2.0b1` | no |
| `0.1.0b4` | no |
| `0.1.0b3` | no |
| `0.1.0b2` | no |

## Reporting a vulnerability

Report a suspected vulnerability privately with **Report a vulnerability** on the repository's
[Security tab](https://github.com/sekacorn/AI-Infrastructure-Suite/security) (direct link: [github.com/sekacorn/AI-Infrastructure-Suite/security/advisories/new](https://github.com/sekacorn/AI-Infrastructure-Suite/security/advisories/new)).
This is GitHub's private vulnerability reporting: the report stays private between you and the
maintainers until an advisory is published.
Please do not open a public issue for a suspected vulnerability.

Include the affected version, reproduction steps, and the impact you observed. `ai-suite doctor --json` output is designed to be safe to attach — it contains no paths, credentials, or environment variables.

If the issue is in one of the seven ecosystem components rather than in this suite, report it to that project directly. This package contains none of their logic.

## Security properties

Enforced by tests in `tests/test_security.py`:

- **No network access** in any command.
- **No shell execution**, subprocess spawning, or service startup.
- **No secrets, absolute paths, hostnames, or environment variables** in any output. All diagnostic strings pass through a redaction filter and are length-bounded.
- **No unrequested file access.** The only file written is one named explicitly via `--output`.
- **Terminal-safe output.** Rich markup is disabled and control characters are stripped, so no third-party string can drive the terminal.
- **No PyPI API token** exists or is referenced. Publishing uses Trusted Publishing (OIDC), is manually triggered, and is gated on the `pypi` environment; `id-token: write` is scoped to the publish job alone.

## Known tradeoff

Verifying that a component is usable rather than merely installed requires importing it, which executes that package's import-time code. This is the same exposure as `import forge` in a Python shell; the suite decides only *when* it happens.

Use `--no-imports` (or `check_imports=False`) to restrict checks to installed metadata.

Full threat model: [docs/security.md](docs/security.md).
