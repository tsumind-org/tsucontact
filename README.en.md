<img src="assets/brand/app/icon-256.png" alt="TsuContact logo" height="96">

# TsuContact

[Tiếng Việt](README.md) · **English**

[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/16836/badge)](https://www.bestpractices.dev/projects/16836)

A desktop tool that converts **CSV contact lists to vCard (.vcf)** for importing into phones. Contacts are processed on
your computer: no account, no telemetry. The only network request checks `tsumind.com` for a newer version.

A [TsuMIND](https://tsumind.com) product. Website: <https://contact.tsumind.com>. Formerly named `tsudev-contact`
(renamed 16/11/2026, [ADR-0001](docs/adr/0001-ten-san-pham-tsu-contact.md)); old repository links redirect here.

## Install (Windows 10/11 x64)

With [Scoop](https://scoop.sh) (verifies SHA-256, updates automatically):

```powershell
scoop bucket add tsumind https://tsumind.com/git/scoop-bucket
scoop install tsumind/tsucontact
```

Or download the installer `tsucontact_<version>_windows-x64-setup.exe` (per-user, no admin rights, Start Menu shortcut,
standard uninstall) or the portable `tsucontact_<version>_windows-x64-portable.zip` from the
[latest release](https://github.com/tsumind-org/tsucontact/releases/latest); no Python needed. Verify it before running:

```powershell
Get-FileHash .\tsucontact_<version>_windows-x64-setup.exe -Algorithm SHA256   # compare with SHA256SUMS.txt
gh attestation verify .\tsucontact_<version>_windows-x64-setup.exe --repo tsumind-org/tsucontact
gh attestation verify .\SHA256SUMS.txt --repo tsumind-org/tsucontact    # SHA256SUMS is Sigstore-signed
```

Releases up to 26.11.2201 were built before the organization was renamed: verify them with
`--repo tsudev-org/tsucontact`, or offline: `gh attestation download <file> --repo tsumind-org/tsucontact`, then
`gh attestation verify <file> --bundle sha256:<digest>.jsonl --repo tsudev-org/tsucontact`. <!-- TMNC-EXCEPTION: provenance of old releases names the old org -->

The executable is not yet Authenticode-signed, so Windows SmartScreen may warn on first run.

## Code signing policy

What is signed, team roles, multi-factor authentication and privacy: [docs/CODE_SIGNING_POLICY.md](docs/CODE_SIGNING_POLICY.md)
(web: https://contact.tsumind.com/code-signing-policy/). The project intends to apply for free code signing by the SignPath
Foundation; once accepted: "Free code signing provided by [SignPath.io](https://about.signpath.io), certificate by
[SignPath Foundation](https://signpath.org)".

## Features

- Drag and drop a CSV file; encoding (UTF-8, UTF-16, Windows-1258) and delimiter are detected automatically.
- Automatic column mapping for Vietnamese/English headers and Google Contacts exports, with sample values.
- Row-by-row validation: Vietnamese phone number normalisation (`+84`, leading zeros dropped by Excel, several numbers
  in one cell), e-mail, birthdays (including Excel serial dates), duplicate detection.
- vCard 3.0 output per RFC 6350 (Android, iPhone, Google Contacts, Outlook) and an error report CSV.
- Hardened against vCard and CSV formula injection; contact data stays in memory only.
- Vietnamese (default) and English UI; Light / Dark / System themes.

## Development

```bash
python -m venv .venv && . .venv/bin/activate
pip install --require-hashes --no-deps -r requirements.txt -r requirements-dev.txt
QT_QPA_PLATFORM=offscreen python -m pytest -q
python tsucontact.pyw
```

Architecture: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Threat model: [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md). Reporting vulnerabilities:
[SECURITY.md](SECURITY.md) (private GitHub advisories, never public issues).

## License

[Apache-2.0](LICENSE), see [NOTICE](NOTICE) and [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md). The TsuMIND name and
logo are trademarks and are not covered by the license.
