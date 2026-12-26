# Contributing to GeekerwanLab / GLaDiOS

Thank you for contributing to GLaDiOS and its runtime ecosystem!

## 1. Issue Routing ("Single Entry, Distributed Fix")

- **All user-facing issues** (game compatibility reports, crashes, audio/graphics glitches, App UI, signing/JIT deployment, feature RFCs) must be filed in **`GeekerwanLab/GLaDiOS`**.
- **Dependency repositories** (`wine`, `fex`, `dxmt`, `mesa-kosmickrisp`, `moltenvk`, `dxc-mingw`, `tolkara`, `macos-on-ios-public`, `unity-mono`, `mono-corefx`, `bcd-games`) are reserved for maintainer-triaged root-cause PRs and tracking issues referencing the main issue (`Fixes GeekerwanLab/GLaDiOS#123`).

## 2. Branch Naming

| Repository Type | Protected Branches | Working Branches |
| --- | --- | --- |
| Main (`GLaDiOS`) | `main` | `feat/<topic>`, `fix/<id>-<topic>`, `chore/bump-<dep>-<tag>`, `docs/<topic>` |
| Dependency Forks | `upstream` (read-only), `gladios/main` (default) | `feat/<topic>`, `fix/<topic>`, `upstream-sync/<ver>` |

## 3. Commit Message Convention

Use Conventional Commits with provenance trailers:

```text
<type>(<scope>): <concise summary, <= 72 chars>

<optional rationale explaining WHY>

Fixes: GeekerwanLab/GLaDiOS#123
Upstream-Source: <upstream PR/commit URL & original author, if applicable>
Signed-off-by: Your Name <you@example.com>
```

Allowed `<type>`: `feat`, `fix`, `perf`, `refactor`, `build`, `ci`, `docs`, `test`, `chore`, `legal`, `revert`.

- For **MIT / Apache** upstream forks (`mesa-kosmickrisp`, `tolkara`, `moltenvk`, etc.), keep commits small and atomic so patches remain easy to rebase or upstream, and **never mix GPL code into MIT/Apache repositories**.

## 4. Cross-Repository Change Workflow

Never add ad-hoc `.patch` files to the main repository for code owned by a dependency repo. Follow the 3-step workflow:

1. **Dependency PR**: Submit and merge the fix into `gladios/main` of the target dependency repo.
2. **Release Tag**: Tag the dependency repo and publish prebuilt artifacts + `SHA256SUMS` to its GitHub Release (never include Apple proprietary binaries such as `libmetalirconverter.dylib`).
3. **Main Lockfile Bump PR**: Update `deps.lock.json` in `GLaDiOS`, run `python3 -B scripts/gen_notices.py --check`, and reference both the dependency PR and the main Issue.

## 5. License, Attribution & Privacy Rules

- **Never commit** signing certificates, `.mobileprovision`, `.p12`, `.ipa`, device UDIDs, Apple IDs, pairing files, local `/Users/...` paths, game assets, Apple proprietary libraries (`libmetalirconverter.dylib`), or Microsoft VC++ Redist binaries.
- Preserve all upstream copyright headers, `BCD Material` notices, and license texts.
- New original files in `GLaDiOS` carry:
  ```swift
  // SPDX-License-Identifier: GPL-3.0-only
  // Copyright (c) 2026 GeekerwanLab
  // Additional permission under GPL-3.0 section 7: see legal/LICENSE-EXCEPTION.md.
  ```
