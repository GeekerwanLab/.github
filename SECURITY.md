# Security Policy

## Supported Versions

Security fixes are applied to the active `main` branch and latest published release of **`GeekerwanLab/GLaDiOS`**, and to the pinned `gladios/main` branches recorded in `deps.lock.json`.

## Reporting a Vulnerability

Please **do not** open a public GitHub issue for suspected security vulnerabilities, exploitable memory/sandbox bugs, credential leaks, or malicious release artifacts.

Instead, report privately through **GitHub Private Vulnerability Reporting**:

1. Navigate to [GeekerwanLab/GLaDiOS — Security Advisories](https://github.com/GeekerwanLab/GLaDiOS/security/advisories/new).
2. Include the affected repository/release tag, reproduction steps, impact assessment, and any suggested mitigation.
3. For issues originating in upstream projects (`wine`, `fex`, `dxmt`, `mesa-kosmickrisp`, `moltenvk`, `dxc-mingw`, `tolkara`, `unity-mono`), note whether upstream is also affected so disclosure can be coordinated.

We aim to acknowledge reports within **5 business days** and share a triage plan or fix timeline promptly.

## Privacy & Redaction Notice

Never include any of the following in public issues, pull requests, or advisories:

- Apple ID passwords, 2FA codes, signing certificates (`.p12`), provisioning profiles (`.mobileprovision`), or private keys
- Device UDIDs, pairing files, VPN configs/QR codes, or raw personal logs
- Proprietary binaries or commercial game assets
