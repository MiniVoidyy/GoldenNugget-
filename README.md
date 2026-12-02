![Artboard][NuggetLogo]

# GoldenNugget
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](LICENSE)

[Download](https://github.com/GoldensHQ/GoldenNugget/releases/latest) · [Wiki](https://github.com/GoldensHQ/GoldenNugget/wiki) · [Report a bug](https://github.com/GoldensHQ/GoldenNugget/issues/new/choose) · [Discussions](https://github.com/GoldensHQ/GoldenNugget/discussions)

> [!WARNING]
> **Always better to backup than losing data!** GoldenNugget Developers or any team member have zero responsibility for your data losses!

Unlock your device's full potential, with iOS 27 support!

Customize your device with animated wallpapers, disable pesky daemons, and more!

Make sure you have installed the [requirements](#requirements) if you are on Windows or Linux.

## Quick Start

For a packaged app, download the archive for your platform from the
[latest release](https://github.com/GoldensHQ/GoldenNugget/releases/latest).
See the [installation guide](https://github.com/GoldensHQ/GoldenNugget/wiki/Installation-and-first-launch) for setup help.

## Running from source
Requirements
Python 3.14 (older cloud also work)\
QT 6.9.6+ (6.12 is recommended)\
Rust (Mobile companion)\

1. Install the device connection tools listed in [Requirements](#requirements).
2. Create and activate a virtual environment:

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate
```
or do it via uv
```bash
uv venv
# Linux/macOS
source .venv/bin/activate 
# PowerShell (Windows)
.\.venv\Scripts\Activate.ps1
3. Install the pinned dependencies and start GoldenNugget:
```

```bash
python -m pip install -r requirements.txt # replace with legacy if needed
python main_app.py
```

## Discord server
Need support? Join our [Discord Server][server].

## On-device mobile version
[GoldenNugget Mobile][mobile] runs on your device without a computer.

## Make your own templates
[Batter Builder](https://github.com/GoldensHQ/GoldenNugget-TemplateBuilder/releases/latest)
is a visual editor for `.batter` templates with community tweaks: switches,
sliders, text boxes and choice lists, no JSON by hand. It checks the template
with GoldenNugget's rules, previews it on a virtual iPhone and submits it to the
[community catalog](https://github.com/GoldensHQ/GoldenNugget-Presets).

## Features
<details>
<summary>iOS 26.2 - 27.0+</summary>

- PosterBoard: Animated wallpapers and descriptors.
  - Community wallpapers can be found [here][WallpapersWebsite] or [here][caplayground]
  - Customizing community-made wallpapers via batter files
  - Device-Specific wallpapers in MercuryPoster can be installed
  - See documentation on the structure of tendies and batter files in [documentation.md](documentation.md)
- Templates: Custom Operations and file editing
  - Make your own with [Batter Builder](https://github.com/GoldensHQ/GoldenNugget-TemplateBuilder/releases/latest), a visual editor for templates with community tweaks
  - See documentation on the structure of batter files in [documentation.md](documentation.md)
- Status Bar
  - iOS 26:
    - Change carrier name
    - Change secondary carrier name
    - Enable/Disable the primary or secondary carriers
    - Change the number of WiFi/Cellular bars
    - Change the battery capacity
    - Change battery display detail
    - Change time text
    - Change date text (iPad only)
    - Change breadcrumb text
    - Show numeric WiFi/Cellular strength
    - Hide or show many icons in the status bar
  - iOS 27 and above:
    - Change primary and secondary carrier name
    - Change primary and secondary service badge
    - Change primary and secondary signal bars
    - Not yet verified on physical hardware, only on the iOS 27 simulator
- Springboard Options
  - Set Lock Screen Footnote
  - Set Lock Screen Idle Auto-Lock Time
  - Disable Lock After Respring
  - Disable Screen Dimming While Charging
  - Disable Low Battery Alerts
  - Hide AC Power on Lock Screen
  - Show Supervision Text on Lock Screen
  - Show Dynamic Island in Screenshots
  - Enable AirPlay support for Stage Manager
  - Show Red/Green Authentication Line on Lock Screen (See [this issue](https://github.com/leminlimez/Nugget/issues/656) for what it looks like)
  - Disable Floating Tab Bar on iPads
  - Disable AirDrop Time Limit for Everyone Option
  - Disable Breadcrumbs
  - Disable Dynamic Island
  - Disable Icon Parallax
  - Hide Search Button on Home Screen
  - Allow pairing with any watchOS version (iPad only)
- Internal Options
  - Build Version in Status Bar
  - Force Right to Left / Left to Right
  - Show Hidden Icons on Home Screen
  - iMessage, Continuity and FaceTime Debugging
  - Show Accessory Developer Settings
  - Disable Clock Icon Seconds Hand
  - Disable Spotlight Searching in Websites
  - Show Hardware Button Hints in Screenshots
  - Vibrate on Raise-to-Wake
  - App Store Debug Gesture
  - Notes App Debug Mode
  - Show Touches With Debug Info
  - Hide Respring Icon
  - Play Sound on Paste
  - Show Notifications for System Pastes
- Liquid Glass 
- Disable Daemons
- Icon Themes: custom Home Screen icons and labels as WebClips, plus downloadable icon packs
- Passcode Themes: custom passcode keypads from `.passthm` packages, written over USB/Wi-Fi with [AirLift] (no reboot) 
</details>

## Screenshots

<details>
<summary>Open the English interface screenshots</summary>

<table>
<tr>
<td><img src="docs/screenshots/home.png" alt="Home" width="320"></td>
<td><img src="docs/screenshots/tweaks.png" alt="Tweaks" width="320"></td>
<td><img src="docs/screenshots/posterboard.png" alt="PosterBoard" width="320"></td>
</tr>
<tr>
<td><img src="docs/screenshots/daemons.png" alt="Daemons" width="320"></td>
<td><img src="docs/screenshots/settings.png" alt="Settings" width="320"></td>
<td><img src="docs/screenshots/statusbar.png" alt="Status Bar" width="320"></td>
</tr>
<tr>
<td><img src="docs/screenshots/apply.png" alt="Apply" width="320"></td>
<td><img src="docs/screenshots/springboard.png" alt="SpringBoard" width="320"></td>
<td><img src="docs/screenshots/internal.png" alt="Internal" width="320"></td>
</tr>
<tr>
<td><img src="docs/screenshots/liquidglass.png" alt="Liquid Glass" width="320"></td>
<td><img src="docs/screenshots/icon-themes.png" alt="Icon Themes" width="320"></td>
<td><img src="docs/screenshots/passcode-themes.png" alt="Passcode Themes" width="320"></td>
</tr>
</table>

</details>

## Contributors 

<div align="center">

**Thanks to everyone who contributes to the project!** 🎉

<a href="https://github.com/GoldensHQ/GoldenNugget/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=GoldensHQ/GoldenNugget" alt="Contributors" />
</a>

Want to see your name here? Open a [Pull Request](https://github.com/GoldensHQ/GoldenNugget/pulls)!

</div>

## Star History

<a href="https://www.star-history.com/?type=date&repos=GoldensHQ%2FGoldenNugget">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=GoldensHQ/GoldenNugget&type=date&theme=dark&legend=top-left&sealed_token=3Suw7Y0hFqwuBPijtmeM2A7pzK2ZCvEPoousYMJzOVFnPza-Aq5SzgNnEcgveIpQsBLEOL2QRtxwZbmaxn_S_3Lf9l0jINrMfRWkjFWGo3dVYCrFRpN6dA" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=GoldensHQ/GoldenNugget&type=date&legend=top-left&sealed_token=3Suw7Y0hFqwuBPijtmeM2A7pzK2ZCvEPoousYMJzOVFnPza-Aq5SzgNnEcgveIpQsBLEOL2QRtxwZbmaxn_S_3Lf9l0jINrMfRWkjFWGo3dVYCrFRpN6dA" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=GoldensHQ/GoldenNugget&type=date&legend=top-left&sealed_token=3Suw7Y0hFqwuBPijtmeM2A7pzK2ZCvEPoousYMJzOVFnPza-Aq5SzgNnEcgveIpQsBLEOL2QRtxwZbmaxn_S_3Lf9l0jINrMfRWkjFWGo3dVYCrFRpN6dA" />
 </picture>
</a>

<div align="center">
<br>We think you can star this repo if you think this is a good project.</br>
</div>

## Requirements:
<details>
<summary>Windows</summary>
  
  - Either the [Apple Devices (from Microsoft Store)][AppleDevices] App or [iTunes (from Apple website)][iTunes]
</details>

<details>
<summary>Linux</summary>

  - [usbmuxd][usbmuxdGitHub]
  - [libimobiledevice][libimobiledeviceGitHub]
</details>

<details>
<summary>For Running Python</summary>

  - [pymobiledevice3][pymobiledevice3GitHub]
  - [PySide6][PySide6Doc] (PySide6-Essentials on non-Linux, selected automatically)
  - [ffmpeg-python](https://pypi.org/project/ffmpeg-python/) (video wallpapers)
  - [opencv-python](https://pypi.org/project/opencv-python/) (video wallpapers)
  - Python 3.15 or newer
</details>

> All pinned deps are in `requirements.txt` and `requirements-legacy.txt` for older systems (incl. PyInstaller for building).

## Documentation

- [Wiki](https://github.com/GoldensHQ/GoldenNugget/wiki): installation, tweaks, presets, wallpapers and troubleshooting.
- [Preset formats, portable presets and diagnostics](docs/PORTABLE_AND_DIAGNOSTICS.md): `.gnmpreset`/`.yaml`/`.json` presets, archive assets, diagnostic archives, JSON CLI output and offline wallpaper checks.
- [Architecture](docs/ARCHITECTURE.md): device connections, background operations and backup/restore internals.
- [Contributing](CONTRIBUTING.md): contribution guidelines and offline checks.

## Contributing and forking

See [CONTRIBUTING.md](CONTRIBUTING.md) for contributions and [FORKING.md](FORKING.md) for forks.

## Credits
- [awesomenull] Lead developer
- [Wind0ws11Aero] Co-developer
- [oma][EazvyGitHub] Co-developer
- [kik4311] Former Co-developer 
- [mekabrine][mekabrineDiscord] for icons artwork in new ui.
- [Lucide contributors][LucideGitHub] for the some interface icons.
- [Rasmus Andersson][rsmsGitHub] for the Inter font.
- Translations crowdsourced using [gNugget-i18n repository][i18n]
- [Prognosticate-X] for [Status Bar research][sbr] on iOS 27
- [LeminLimez] for creating Nugget.
- [0xjonhnnydev] for [AirLift]
- [LEGACY] Old translations were crowdsourced using [Nugget POEditor][POEditorJoin]. Thank you everyone who assisted in the translation effort!
- [PosterRestore][PosterRestoreDiscord] for their help with PosterBoard
  - Special thanks to [dootskyre][dootskyreX], [Middo][MiddoX], [dulark][dularkGitHub], forcequitOS, and pingubow for their work on nugget. It would not have been possible without them!
  - Thanks to [Snoolie][SnoolieGitHub] for aar handling!
- [SerStars][SerStarsGitHub] for the wallpaper website.
- [iTechExpert][iTechExpertTwitter] for various Springboard/Internal Options
- [Mikasa-san][Mikasa-sanGitHub] for [Quiet Daemon][QuietDaemonGitHub]
- [MiniVoidyy][MiniVoidyyGitHub] for the additional system and analytics daemon lists.
- [doronz88][doronz88GitHub] for pymobiledevice3's restoring and device algorithms.
- [Qt Company][QtGitHub] for the PySide6 GUI library.
- [FFmpeg contributors][FFmpegGitHub] and [Karl Kroening][kkroeningGitHub] for video processing and the ffmpeg-python bindings.
- [OpenCV contributors][OpenCVGitHub] for image and video decoding.
- [pillow-heif contributors][pillowHeifGitHub] for HEIF image decoding on Linux.
- [mattisklein][mattiskleinGitHub] for the Siri AI eligibility archives from Project Linwood.

[Prognosticate-X]: https://github.com/Prognosticate-X/
[sbr]: https://github.com/Prognosticate-X/ios27-carrier-lockscreen-research
[caplayground]: https://caplayground.vercel.app/wallpapers
[i18n]: https://github.com/awesomenull-dev/gNugget-i18n
[NuggetLogo]: https://github.com/GoldensHQ/GoldenNugget/blob/main/src/qt/credits/small_nugget.png
[LeminLimez]: https://github.com/leminlimez
[CowabungaLite]: https://github.com/leminlimez/CowabungaLite
[WallpapersWebsite]: https://cowabun.ga/wallpapers
[AppleDevices]: https://apps.microsoft.com/detail/9np83lwlpz9k
[iTunes]: https://support.apple.com/en-us/106372
[usbmuxdGitHub]: https://github.com/libimobiledevice/usbmuxd
[libimobiledeviceGitHub]: https://github.com/libimobiledevice/libimobiledevice
[ShortcutsApp]: https://apps.apple.com/us/app/shortcuts/id915249334
[MobilegestaltShortcut]: https://www.icloud.com/shortcuts/66bd3c822a0145b98d46cd1c9077e6e5
[ReadMoreGist]: https://gist.github.com/leminlimez/c602c067349140fe979410ef69d39c28
[Wind0ws11Aero]: https://github.com/Wind0ws11Aero
[POEditorJoin]: https://poeditor.com/join/project/UTqpVSE2UD
[PosterRestoreDiscord]: https://discord.gg/gWtzTVhMvh
[dootskyreX]: https://x.com/dootskyre
[MiddoX]: https://x.com/MWRevamped
[dularkGitHub]: https://github.com/dularkian
[SerStarsX]: https://x.com/SerStars_lol
[Mikasa-sanGitHub]: https://github.com/Mikasa-san
[QuietDaemonGitHub]: https://github.com/Mikasa-san/QuietDaemon
[MiniVoidyyGitHub]: https://github.com/MiniVoidyy
[doronz88GitHub]: https://github.com/doronz88
[QtGitHub]: https://github.com/qt
[mekabrineDiscord]: https://discord.com/users/1196529222617923660
[EazvyGitHub]: https://github.com/Eazvy
[LucideGitHub]: https://github.com/lucide-icons
[rsmsGitHub]: https://github.com/rsms
[SerStarsGitHub]: https://github.com/SerStars
[FFmpegGitHub]: https://github.com/FFmpeg
[kkroeningGitHub]: https://github.com/kkroening
[OpenCVGitHub]: https://github.com/opencv
[pillowHeifGitHub]: https://github.com/bigcat88
[SnoolieGitHub]: https://github.com/0xilis
[lrdsnowGitHub]: https://github.com/Lrdsnow
[EUEnablerGitHub]: https://github.com/Lrdsnow/EUEnabler
[pymobiledevice3GitHub]: https://github.com/doronz88/pymobiledevice3
[PySide6Doc]: https://doc.qt.io/qtforpython-6/
[python-aar-stuffGitHub]: https://github.com/0xilis/python-aar-stuff
[mattiskleinGitHub]: https://github.com/mattisklein
[bl_sbxGitHub]: https://github.com/khanhduytran0/bl_sbx/tree/main
[DuyGitHub]: https://github.com/khanhduytran0
[HuyTwitter]: https://x.com/Little_34306
[iTechExpertTwitter]: https://twitter.com/iTechExpert21
[server]: https://discord.gg/Rm6r4zeE3y
[0xjonhnnydev]: https://github.com/0xjohnnydev
[awesomenull]: https://github.com/awesomenull-dev
[kik4311]: https://github.com/kik4311
[AirLift]: https://github.com/0xjohnnydev/airlift
[mobile]: https://github.com/GoldensHQ/GoldenNugget-mobile
