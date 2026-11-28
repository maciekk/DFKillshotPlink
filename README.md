# DFKillshotPlink

A small C# mod for **7 Days to Die**, ported and updated for a Darkness Falls setup from the older **Reach Killshot Overlay** component in [ReachGamingModsVault](https://github.com/BLUDRAG/ReachGamingModsVault), by Blu Malice / Reach Gaming.

This is a continuation of that existing mod, not a new implementation: the kill detection, animated overlay, headshot counter, and bundled sound come from upstream. Local work adds a standalone build project and adjusts overlay timing.

Despite the shorter repository name, this is **not a sound-only mod**: it retains the upstream animated kill overlay and its bundled headshot sound.

- Shows the localized name of the zombie, animal, or player killed by the local player.
- Plays the bundled sound on a **killing headshot**, not on every head hit.
- Shows a consecutive headshot-kill counter; a non-headshot kill resets it.
- Local changes extend the overlay hold time to 1 second and adjust its final fade timing.

## Compatibility

The `DF` prefix identifies the intended Darkness Falls setup, not a dependency on Darkness Falls APIs. The mod uses base-game kill events and Unity APIs; it does not reference Darkness Falls assemblies, items, buffs, or custom variables.

The local build target is a Darkness Falls installation whose core metadata identifies it as **DF 6.0.0.20 for 7 Days to Die V1.2**. The Release build succeeds against that installation's assemblies; this is not a claim of in-game validation or support for every DF release.

Vanilla V1.2 may also work, but has not been verified. Newer vanilla releases (including V3) are **not verified or supported by this repository**: their game APIs and Unity runtime/assets may differ, so a rebuild and possibly code or asset changes would be needed. Incompatibility with V3 has not itself been demonstrated.

Build against your intended installation's assemblies. No game, Unity, or Harmony assemblies are included.

## Download and install (no build required)

1. Download **`DFKillshotPlink-v1.6.0.1.zip`** from [GitHub Releases](https://github.com/maciekk/DFKillshotPlink/releases/latest). GitHub's automatic **Source code** archives are not installable mods.
2. Close the game and remove any existing Reach Killshot Overlay installation. This mod retains its internal ID and must not be loaded alongside it.
3. Extract the ZIP into your game's applicable `Mods` directory. You should end up with `Mods/DFKillshotPlink/ModInfo.xml`, the DLL, and an `Assets/` subdirectory—not an extra nested folder.
4. Launch with **Easy Anti-Cheat disabled**; this is a DLL mod.

The prebuilt release targets the local **7D2D V1.2 / DF 6.0.0.20** installation described above. It has been built and packaged successfully but has not been newly validated in-game. Install on the client, not a dedicated server.

A `.zip.sha256` checksum is provided alongside the ZIP. On Linux, download both files into the same directory and run `sha256sum -c DFKillshotPlink-v1.6.0.1.zip.sha256`.

## Build from source

Requires a .NET SDK capable of building .NET Framework 4.8 projects, .NET Framework 4.8 reference assemblies (restored by modern SDKs when needed), and a local game/mod installation with the required managed DLLs and Harmony.

```sh
dotnet build -c Release -p:GameDir="/path/to/7 Days To Die"
```

For a different directory layout, specify both dependency paths directly:

```sh
dotnet build -c Release \
  -p:GameManagedDir="/path/to/7DaysToDie_Data/Managed" \
  -p:HarmonyPath="/path/to/0Harmony.dll"
```

The build references `Assembly-CSharp.dll`, `LogLibrary.dll`, and the Unity Core, AssetBundle, UI, Animation, and Audio assemblies from `GameManagedDir`. Harmony defaults to `GameDir/Mods/0_TFP_Harmony/0Harmony.dll`. These dependencies are not copied to the output.

Output: `bin/Release/net48/`, containing:

```text
ReachKillshotOverlay.dll
ModInfo.xml
Version.txt
Assets/
  ReachKillshotOverlayCanvas.unity3d
```

A debug-symbol `.pdb` file may also be generated; it is optional for installation. The original assembly name, namespaces, mod ID, and asset names are retained for compatibility. The Unity asset bundle is included as supplied upstream; its editable Unity project is not present here, and the C# build does not regenerate it.

### Install a local build

1. Build against the game/mod installation you intend to use.
2. Create a `DFKillshotPlink` folder inside the game's applicable `Mods` directory.
3. Copy the files listed above from the build output into that folder, preserving the `Assets/` subdirectory.
4. Remove any other installation of Reach Killshot Overlay first: this mod retains its internal ID and must not be loaded alongside it.
5. Launch the game with **Easy Anti-Cheat disabled**; this is a DLL mod.

Install on the client that needs the sound and overlay, not a dedicated server. Check the game log for `ReachKillshotOverlay.Harmony.Init` and any asset-loading errors.

To remove the mod, close the game and delete its `Mods/DFKillshotPlink` folder.

## Package a release

Requires Python 3.9+ and the build dependencies above. From the repository root:

```sh
python3 tools/package_release.py --game-dir="/path/to/7 Days To Die"
```

Alternatively, pass `--game-managed-dir` and `--harmony-path` for a custom layout. The script always builds Release first, checks version metadata, then writes `dist/DFKillshotPlink-v1.6.0.1.zip` and its SHA-256 checksum. `dist/` is ignored by Git: publish these files as **GitHub Release attachments**, not commits.

The ZIP contains a single `DFKillshotPlink/` folder with the DLL, mod metadata, asset bundle, README, and both license notices. An explicit allowlist excludes game/Unity/Harmony assemblies, debug symbols, and build intermediates. Source remains in Git and is available through each release's tag.

To prepare a new version, update `ModInfo.xml` and `Version.txt` together, update the version examples in this README, run the tests and packaging command, commit, and tag that commit as `v<version>`. Attach the ZIP and checksum to the matching GitHub Release. The initial derivative release is **1.6.0.1**, following upstream's 1.6.0.0 metadata.

Packaging tests (no game installation required):

```sh
python3 -m unittest discover -s tests -v
```

## Credits and license

This is an unofficial derivative of [Reach Killshot Overlay](https://github.com/BLUDRAG/ReachGamingModsVault/tree/261dd799914a5f8cc4098d348f7909d8749085a5/Source/ReachKillshotOverlay), credited upstream to Blu Malice and Reach Gaming / Mr. Reach. The local baseline was compared with upstream commit `261dd799914a5f8cc4098d348f7909d8749085a5`.

Local modifications and build/documentation additions are licensed under **GPL-3.0-only**, matching the sibling [DFRedNightVision](https://github.com/maciekk/DFRedNightVision) project. See [LICENSE](LICENSE).

The original upstream source and bundled Unity asset are supplied under the upstream repository's **CC0-1.0** dedication; its text is preserved in [LICENSE.upstream](LICENSE.upstream). This does not claim ownership of upstream work or relicense game dependencies.

7 Days to Die, Darkness Falls, Unity, and Harmony remain subject to their respective licenses. They are not covered by this project's license.
