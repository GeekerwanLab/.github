# GeekerwanLab

Welcome to **GeekerwanLab** — home of **GLaDiOS** (*Games Launcher and Desktop games on iOS*), an open-source Windows & native macOS game runtime and launcher for iOS / iPadOS.

- **Official Website & Agent Deploy Spec**: [https://www.gladios.org](https://www.gladios.org) · [`AGENTS.md`](https://www.gladios.org/AGENTS.md)

## Active Repositories

### Main Repository
- **[`GLaDiOS`](https://github.com/GeekerwanLab/GLaDiOS)** — Main iOS app (`App/`, `Core/`), multi-repo orchestration (`deps.lock.json`, `scripts/sync.py`), centralized `legal/`, and deployment tooling (`gladios-deploy`).

### Windows Runtime & Graphics Forks
- **[`bcd-games`](https://github.com/GeekerwanLab/bcd-games)** — Runtime host (`app/Madeira`), `madeira-d3d12`, `MadeiraDock`, `SwiftSteam`, MetalFX / XeSS bridge (clean-slate based on BCD 0.1.1023).
- **[`wine`](https://github.com/GeekerwanLab/wine)** — Official fork of `wine-mirror/wine` (LGPL-2.1-or-later) with iOS ARM64EC / WoW64 / WASAPI / WineMetal adaptations.
- **[`fex`](https://github.com/GeekerwanLab/fex)** — Official fork of `FEX-Emu/FEX` with iOS ARM64EC & WoW64 JIT adaptations.
- **[`dxmt`](https://github.com/GeekerwanLab/dxmt)** — Official fork of `3Shain/dxmt` with D3D11/D3D9, DXGI HDR10, and Metal 3/4 optimizations.
- **[`mesa-kosmickrisp`](https://github.com/GeekerwanLab/mesa-kosmickrisp)** — Mesa KosmicKrisp (Vulkan on Metal) & OSMesa adaptations tracking `gitlab.freedesktop.org/mesa/mesa`.
- **[`moltenvk`](https://github.com/GeekerwanLab/moltenvk)** — Official fork of `KhronosGroup/MoltenVK`.
- **[`dxc-mingw`](https://github.com/GeekerwanLab/dxc-mingw)** — Official fork of `microsoft/DirectXShaderCompiler` with MinGW-w64 cross-compile support.

### Native Mac Runtime (MacLab) Forks
- **[`tolkara`](https://github.com/GeekerwanLab/tolkara)** — Official fork of `tolkara/tolkara` with GLaDiOS MacLab & BG3/Unity adapters.
- **[`macos-on-ios-public`](https://github.com/GeekerwanLab/macos-on-ios-public)** — Official fork of `zorrobyte/macos-on-ios-public`.
- **[`unity-mono`](https://github.com/GeekerwanLab/unity-mono)** — Official fork of `Unity-Technologies/mono` for iOS ARM64 interpreter & Boehm GC roots.
- **[`mono-corefx`](https://github.com/GeekerwanLab/mono-corefx)** — Official fork of `mono/corefx`.

### Support
- **[`GeekerwanLab.github.io`](https://github.com/GeekerwanLab/GeekerwanLab.github.io)** — Official website (`www.gladios.org`), Agent deployment spec (`AGENTS.md`), and performance triage skill distribution.
- **[`vendor-archives`](https://github.com/GeekerwanLab/vendor-archives)** — Read-only manifest & GitHub Releases mirror for unmodified third-party archives and build toolchains.
- **[`.github`](https://github.com/GeekerwanLab/.github)** — Organization-wide Issue/PR templates, contributing guidelines, and unified label definitions.

## Issue Routing

Please file all **game compatibility reports**, **App/UI/deployment bugs**, and **feature RFCs** in **[`GeekerwanLab/GLaDiOS`](https://github.com/GeekerwanLab/GLaDiOS/issues)**.
