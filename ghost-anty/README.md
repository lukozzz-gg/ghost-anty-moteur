# Code source du moteur de Ghost Anty

Ghost Anty utilise une version modifiée d'[Apostate](https://github.com/heretic-tech/apostate) (Chromium modifié), sous licence GPL-3.0 (`../LICENSE`).
Modifiée par lukozzz-gg entre le 28/11/2026 et le 17/12/2026 : passage à Chromium 158.0.8127.88 puis 159.0.8154.59, correctifs et catalogue de profils (`git log ac05908..HEAD`). Base : commit amont `ac05908`.

*Source code of the engine shipped with Ghost Anty: a modified Apostate (GPL-3.0), changed by lukozzz-gg between 2026-11-28 and 2026-12-17.*

| Binaire publié | Source exacte | Relevé de fabrication |
|---|---|---|
| `apostate-159.0.8154.59-windows-x64.zip` de la version `moteur-159.0.8154.59-2` (Ghost Anty 0.1.35, Windows) | tag `moteur-159-2-windows-x64` | `MANIFEST-159-2-windows-x64.lock` |
| `apostate-159.0.8154.59-macos-arm64.zip` de la version `moteur-159.0.8154.59-2` (Ghost Anty 0.1.35, Mac) | tag `moteur-159-2-macos-arm64` | `MANIFEST-159-2-macos-arm64.lock` |
| `apostate-159.0.8154.59-windows-x64.zip` (Ghost Anty 0.1.34, Windows) | tag `moteur-159-windows-x64` | `MANIFEST-159-windows-x64.lock` |
| `apostate-158.0.8127.88-windows-x64.zip` | tag `moteur-158-windows-x64` | `MANIFEST-windows-x64.lock` |
| `apostate-158.0.8127.88-macos-arm64.zip` | tag `moteur-158-macos-arm64` | `MANIFEST-macos-arm64.lock` |

Les empreintes `patch_series_sha256` et `patch_contents_sha256` du relevé correspondent au tag.
Fabrication : voir `docs/contributing/build.mdx` et `scripts/build.sh`.
L'archive Mac est signée « ad hoc » après la fabrication : `codesign --force --deep --sign - Chromium.app`.
