# Awesome Steam Frame

A curated list of steam frame compatible software, hardware and more.

## Table of contents

- [Tags](#tags)
- [Emulation Layers](#emulation-layers)
- [Tools](#tools)
    - [Calibration](#calibration)
    - [Companion Apps](#companion-apps)
    - [Controls](#controls)
    - [Eye Tracking](#eye-tracking)
    - [General](#general)
    - [Keyboard/Mouse](#keyboardmouse)
    - [Management](#management)
    - [Performance](#performance)
    - [Resource Trackers](#resource-trackers)
    - [Screen Mirroring](#screen-mirroring)
    - [Visual](#visual)
    - [Video Playing / Streaming / Recording](#video-playing--streaming--recording)
    - [Voice Control](#voice-control)
- [Guides & Scripts](#guides--scripts)
- [Accessories](#accessories)
    - [Prescription Lenses](#prescription-lenses)
    - [Cases](#cases)
    - [Printables](#printables)
        - [Headset](#headset)
        - [Controllers](#controllers)
- [Gaming](#gaming)

--------------------

## Tags

These are tags to tell you extra information about each project in this list.

- ![valve official](https://img.shields.io/badge/Official-Valve-green) A project that is officially made by Valve.
- ![arcturus official](https://img.shields.io/badge/Official-Arcturus-blue) A project that is officially made by Arcturus.
- ![official licensed](https://img.shields.io/badge/Official-3rd__Party-blue) Other licensed 3rd party projects and products.
- ![closed source](https://img.shields.io/badge/Source-Closed-red) A project that has no source code publicly available.
- ![stale](https://img.shields.io/badge/Status-Stale-orange) For when a project has not been updated in at least 2 months. Will be added automatically by github action.
- ![stale](https://img.shields.io/badge/Status-Stale-red) For when a project has not been updated in at least 4 months. Will be added automatically by github action.
- ![ai usage](https://img.shields.io/badge/AI-Tag_Reason-yellow) Indicates use of AI in the project. This tag must be used regardless of what capacity AI was used in, whether the project in question is vibe-coded or AI-assisted. In most cases where it's not immediately obvious, a reason for the tag's inclusion is mentioned.

### Valid AI tag reasons

- ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - Disclosed in README.
- ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Disclosed in contributors.
- ![ai commit](https://img.shields.io/badge/AI-Commit-yellow) - Disclosed in commits.
- ![ai md](https://img.shields.io/badge/AI-Markdown-yellow) - AGENT.md or similar markdown file(s) present.
- ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - In cases where none of the above reasons apply, a project document (such as a Readme) may be scanned for AI usage. We recommend scanners such as GPTZero or Pangram. If you are not confident in the accuracy of the results, use multiple scanners.
- ![ai other](https://img.shields.io/badge/AI-Other-yellow) - Other reasons

--------------------

## Emulation Layers

- [FEX](https://github.com/FEX-Emu/FEX) ![valve official](https://img.shields.io/badge/Official-Valve-green) - A fast usermode x86 and x86-64 emulator for Arm64 Linux.
- [Lepton](https://gitlab.steamos.cloud/frame-public/lepton/) ![valve official](https://img.shields.io/badge/Official-Valve-green) - A tool for use with the Steam client which allows games which are exclusive to Android to run on the Linux operating system.

--------------------

## Tools

### Calibration

- [Space Calibrator](https://store.steampowered.com/app/3368750/Space_Calibrator/) - Use tracked VR devices from one company with any other. [Source](https://github.com/hyblocker/OpenVR-SpaceCalibrator)
- [UTMTFTM](https://github.com/RxVreality/UTMTFTM) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Easy hand offsets for SteamVR: grab your in-game hand with your other hand and put it where it belongs, live in the game. Runs on the Frame itself, or on Windows for PC VR.
- [Frame-EyeCal](https://github.com/Shark1nat0r/frame-eyecal) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Eye tracking calibration and accuracy test for the Steam Frame.
- [QuestLHSync](https://github.com/CreoleVR/QuestLHSync) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - Lighthouse trackers and controllers aligned to a rooted Quest's or Steam Frame's own tracking, from its cameras seeing SteamVR base stations.

### Companion Apps

- [FrameMate](https://github.com/nailuj05/framemate) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - A companion app for the Steam Frame: mirror the headset to your phone, keep an eye on battery, controllers, downloads and what's playing.
- [Frame Control](https://github.com/saphid/frame-control) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Frame Control: a free, open-source app for Valve Steam Frame on macOS, Windows, Linux and iPhone. View the headset, install games and apps, transfer files, and manage your Frame.

### Controls

- [FrameTop](https://github.com/Frametop/frametop) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Multi-screen KDE Plasma desktop and universal 3D mouse for the Valve Steam Frame (SteamVR).
- [FrameTop (tovakai)](https://github.com/tovakai/frametop) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Fork of Frametop with with spatial profiles, additional anchoring and follow modes, Steam Frame eye-gaze-driven screen attention, desktop recovery, pointer-scaling fixes, and other experiments around using the Steam Frame as a spatial desktop.
- [FrameHands](https://github.com/AlistairBishop06/frametop-hands-only) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - A Fork of Frametop to allow full hand presence interaction within the Valve Steam Frame (SteamVR).
- [UmeFrame](https://github.com/Minty245/UmeFrame) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - Camera hand tracking as SteamVR hands, on the headset and in PC games over Steam Link.
- [Steam Frame Hand Tracking](https://github.com/spyjacob/steam-frame-hand-tracking) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Optical hand tracking for PC streaming: set a controller down and that hand takes over in any SteamVR game.
- [Frame Finger Correction](https://github.com/wassan0330/frame-finger-correction) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - Per-finger dead zones for the controllers' finger-curl tracking.
- [Frame Passthrough Shortcuts](https://github.com/KominoVR/frame-passthrough-shortcuts) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - Change Steam Frame passthrough modes from your controllers.
- [frame-aux-shortcuts](https://github.com/sasaken1102r/frame-aux-shortcuts) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Shortcuts on the Steam Frame aux button: mute, brightness, passthrough, screenshot and your own commands.
- [WayVR](https://github.com/wayvr-org/wayvr) - A lightweight OpenXR/OpenVR overlay for Wayland and X11 desktops.
- [KnockThru](https://github.com/VioletTides/KnockThru) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - Knock twice to turn Steam Frame passthrough on or off, and three times to switch between translucent and opaque, with no button presses. Knock the controllers together, on a table, or on the headset.
- [Frame Monado](https://github.com/konsti219/frame-monado) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - [Monado](https://monado.freedesktop.org/), the open source OpenXR runtime, running natively on the Valve Steam Frame in place of SteamVR.
- [Frame shell](https://github.com/konsti219/frame-shell) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - A standalone shell for the Valve Steam Frame, running on Frame Monado instead of SteamVR, built from [WayVR](https://github.com/wayvr-org/wayvr) and [WiVRn](https://github.com/WiVRn/WiVRn).
- [Frame Dock](https://github.com/guix8/framedock) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - Performance HUD, colour correction, in-game dock, browser panel and device controls for the Steam Frame (SteamVR overlay).
- [SquintThru](https://github.com/huntergcook/SquintThru) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - SquintThru turns on Steam Frame passthrough (Room View) the moment you squint one eye, and turns it back off when you open it again.
- [Controller Utils](https://github.com/kallupx/controller-utils) ![ai md](https://img.shields.io/badge/AI-Markdown-yellow) - Tracks the 2026 Steam Controller on Steam Frame, with laser-pointer navigation and touchpad typing in VR.
- [FrameGyroSteer](https://github.com/ALXGtech/FrameGyroSteer) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - Maps Steam Frame controller tilt to stick input for gyro steering and flight controls in local Standalone and PC-streamed games, both flat & VR titles.

### Eye Tracking

- [frameeyeosc](https://github.com/konsti219/frameeyeosc) - Transmitting Steam Frame Eye Tracking Data via OSC. Archived; the fork below carries it on.
- [frameeyeosc (sasaken1102r)](https://github.com/sasaken1102r/frameeyeosc) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - The maintained fork of frameeyeosc: gaze, eyelids with widen and squint, pupils and optional brows, over OSC, LiveLink or its own VRCFaceTracking module.
- [vrcft-steam-frame](https://github.com/hakumaguro/vrcft-steam-frame) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Eye tracking for the Steam Frame in VRChat, through VRCFaceTracking (VRCFT): per-eye gaze, real blinks and winks.
- [FrameEye Helper](https://github.com/miyu0-bit/frameeye-helper) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Installs frameeyeosc on your Steam Frame for you, so you get eye tracking in VRChat without the terminal stuff.
- [Babble Frame Runtime](https://github.com/Project-Babble/Babble-Frame-Runtime) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - Eye and mouth expression tracking that runs on the Steam Frame itself, sends data straight to VRCFaceTracking (VRCFT): Eye expressions: openness, widen and pupil dilation per eye, Mouth tracking with Babble face tracker, Gaze from the headset's eye service, or SteamVR's combined gaze, Presence: tracking pauses while the headset is off the head (proximity sensor), and the cameras turn off, SteamVR Settings: Turn mouth and eye tracking on and off and set the eye tracking rate.

### General

- [Frame Developer Tools](https://gitlab.steamos.cloud/frame-public/frame-developer-tools) ![valve official](https://img.shields.io/badge/Official-Valve-green) - Various developer-related tools and test programs. Official from Valve team.
- [petplay](https://github.com/goodpuppies/petplay) ![ai md](https://img.shields.io/badge/AI-Markdown-yellow) - PErsonal Terminal Project overLAY.
- [ovrplugin-openxr-shim](https://github.com/daniel-lynch/ovrplugin-openxr-shim) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - An independent OpenXR reimplementation of Meta's OVRPlugin ABI, so VrApi-era Quest VR titles can run on non-Meta OpenXR runtimes (Monado, Steam Frame). Interoperability — original code only.
- [openxr-dispatcher-open](https://github.com/Molier/openxr-dispatcher-open) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - An open-source, drop-in replacement for the closed OpenXR dispatcher that OVRPort bundles into every converted Quest APK as lib/<abi>/libopenxr_loader.so.
- [steam-frame-fixes](https://github.com/jareqpl/steam-frame-fixes) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Unofficial Proton and Turnip (Mesa) fixes for Steam Frame that let some games run that don't work out of the box.
- [Moonlight XR for Frame](https://github.com/simplysanatori/moonlight-xr-steam-frame) ![ai md](https://img.shields.io/badge/AI-Markdown-yellow) - Native Arm64 port of Gilleece's Moonlight XR for the Steam Frame. Streams games from Sunshine/Apollo with hardware decoding, curved screens, passthrough, rooms and 2D-to-3D.
- [SleepFrame](https://github.com/isaac-ranger/sleepframe) ![ai other](https://img.shields.io/badge/AI-Other-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - A sleep-sound program for the Steam Frame.
- [Rift S Linux](https://github.com/lbgos/rift-s-linux) ![ai other](https://img.shields.io/badge/AI-Other-yellow) - Rift S, liberated. No Oculus software, no Windows, no Meta account.
- [FramePicoTracker](https://github.com/Rulez777/FramePicoTracker) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - An open research handoff for affordable PICO Swift body tracking on Steam Frame.
- [Steam Frame Dictation](https://github.com/khvn26/steam-frame-dictation) ![ai other](https://img.shields.io/badge/AI-Other-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Offline dictation on the Steam Frame.
- [FrameStudio](https://github.com/Toastconcern/FrameStudio) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - A custom way to create and run custom environments on the Steam Frame
- [wiz3D](https://github.com/effcol/wiz3D) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - A universal stereoscopic 3D wrapper for DirectX, OpenGL, AMD HD3D and Nvidia 3D Vision. Based on iZ3D.
- [FrameComfort](https://github.com/alexandresanchograca/steam-frame-comfort) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Standalone dynamic FOV vignette with rest-frame snapshots for locomotion comfort. Works in local and streamed games.
- [frame-webapps](https://github.com/breferrari/frame-webapps) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - Websites as Steam Frame apps with controller support.
- [lhctl](https://github.com/PhoenixSheppy/lhctl) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - Control your base stations within SteamVR on your Steam Frame! Great for people who have mixed setups!
- [Steam Frame Android](https://github.com/tpmullan/steam-frame-android) ![ai md](https://img.shields.io/badge/AI-Markdown-yellow) - Android apps with Google Play on the Steam Frame, through a rootless Waydroid runtime with controller support. Ships no Google apps.
- [Cuff](https://github.com/Brobert-in-aus/cuff) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - A wrist panel: time, batteries, charging alert, quick actions and plugin tabs, as a SteamVR overlay.
- [Fratio](https://github.com/RxVreality/fratio) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Shapes the Steam Frame's theater screen to 16:10, 21:9 or 32:9 for flat games running on the headset, picked per game in a dashboard tab. It adds an ultrawide mod for some games that need one, and picking 16:9 puts everything back.

### Keyboard/Mouse

- [frame-unboundedMouse-vibed](https://github.com/Andalu30/frame-unboundedMouse-vibed) ![ai other](https://img.shields.io/badge/AI-Other-yellow) - An experimental steamvr driver to control the laser pointer of Steam Frame with a mouse.
- [frame-jp-keyboard](https://github.com/sasaken1102r/frame-jp-keyboard) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Japanese flick keyboard for Steam Frame.
- [Steam Frame Full Keyboard](https://github.com/TaiKeid/steam-frame-full-keyboard) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - A full-size alternative to Steam Frame's built-in virtual keyboard, made for everyday use on the headset.

### Management

- [FrameLaunchManager](https://gitlab.com/jamesjadler/frame-launch-manager) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - A convient way to manage the Launch Program list for installed apps and custom scripts
- [steam-frame-nix](https://github.com/lhns/steam-frame-nix) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Home Manager modules with fixes and tweaks for the Valve Steam Frame (SteamOS).
- [Frameloader](https://github.com/travelerdev/frameloader) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Drag-and-drop implementation of the Valve APK and Linux sideloader written in Electron for multi-platform support.
- [Framey](https://github.com/chaosfox26/framey) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - An unofficial lightweight plugin loader for the Steam Frame. Install it with the Framey App. AI-made by ChaosFox, inspired by Decky Loader.
- [Framey App](https://github.com/chaosfox26/framey-app) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Framey App: native Windows, Linux and macOS installer that sets up Framey and Fan Control on a Steam Frame over SSH. AI-made, unofficial.
- [Frametanium](https://github.com/Cogential/frametanium) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Installs and updates Steam Frame apps and ports from GitHub releases, like Obtainium.
- [framely](https://github.com/SteamFramelyHomebrew/framely) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - A unified spatial launcher for Steam Frame and a management panel available both inside the headset and in a PC browser.
- [VR Mod Vibecoding Wizard](https://github.com/bigbossafman/VR-Mod-Vibecoding-Wizard) ![ai md](https://img.shields.io/badge/AI-Markdown-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Turn a flat PC game into a full VR mod: 6DoF, motion controls, physics hands, holsters, reloads, IK body, in-VR settings menu. A Claude skill that interviews you, plans the build, and tracks bugs.

### Performance

- [Frame Fan Control](https://github.com/chaosfox26/frame-fan) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Fan Control for Framey: live readings, presets, custom curves and a graph editor for the Steam Frame, with a stock-cooling fallback. AI-made, unofficial.
- [Frame Perf Overlay](https://github.com/sasaken1102r/frame-perf-overlay) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Performance overlay for Steam Frame: fps, CPU/GPU, temperatures, power, battery and Steam Link link in SteamVR (unofficial) / Steam Frame.
- [HEV Power Level SFX](https://github.com/royal32/Frame-HEV-Power-Level-SFX) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Double-tap your Steam Frame's power button to hear “Power level is … percent” in the original Half-Life HEV suit voice.
- [FoveaXR](https://github.com/EncidXVII/FoveaXR) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - Foveated rendering for SteamVR and OpenXR games on PC: less GPU work per frame.
- [OpenVR Metrics](https://github.com/Nyabsi/openvr-metrics) - Real-time VR performance monitoring: frame timing, device metrics and performance insight.
- [SteamFrame Advanced Options](https://github.com/elliotttate/SteamFrame-Advanced-Options) ![ai other](https://img.shields.io/badge/AI-Other-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Windows app: streaming bitrate and foveation controls, live encoder and link diagnostics, and a reversible bitrate-ceiling patch.
- [Wi-Fi Congestion VR](https://github.com/owca6666/wifi-congestion-vr) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - See the Wi-Fi networks around you in VR, map signal and latency across your room, and find the likely cause of PC streaming stutters. Runs on the headset itself.
- [SteamFrame Advanced Options](https://github.com/elliotttate/SteamFrame-Advanced-Options) ![ai other](https://img.shields.io/badge/AI-Other-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Windows app: streaming bitrate and foveation controls, live encoder and link diagnostics, and a reversible bitrate-ceiling patch.

### Resource Trackers

- [Steam Frame Hub](https://verified.steamframehub.com/) - An independent publication and community dedicated to Valve’s Steam Frame.
- [VRDEVNET](https://vrdev.net/) - An independent publication and community dedicated to VR related projects.
- [Steam Hardware Watch](https://github.com/seanbetts/steam-hardware-watch) ![ai other](https://img.shields.io/badge/AI-Other-yellow) ![stale](https://img.shields.io/badge/Status-Stale-red) - Agent-first watcher for Steam Controller, Steam Machine, and Steam Frame launch signals across Komodo, SteamDB, SteamTracking, and Valve endpoints.
- [SteamFrame-Tools](https://github.com/joshmanpro79-create/SteamFrame-Tools) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - A collection of open source tools for the Steam Frame.
- [frameDB](https://framedb.io/) - Player reports for the compatibility of the games on Steam Frame.

### Screen Mirroring

- [scrcpy4Frame](https://github.com/xhuytox/scrcpy4Frame) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - A VR wrapper around [scrcpy](https://github.com/Genymobile/scrcpy). Wirelessly mirror your Android device into VR.
- [PhoneCast VR](https://github.com/bangfireball/Phonecast_VR) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Mirror your phone into VR, check notifications, watch videos with optional phone audio, and interact using your controllers—all while a standalone game runs underneath.
- [MacFrames](https://github.com/J5892/MacFrames) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - Stream individual Mac windows to the Steam Frame as separate panels you pick from a visual grid and place anywhere. Your Mac's own cursor moves between panels in 3D, or jumps to the one you're looking at.

### Visual

- [LiquidAss-Frame](https://github.com/MichaelScottsman/LiquidAss-Frame) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Liquid glass theme and virtual music player for Steam Frame.
- [Frame Color](https://github.com/beko-kerbecotton/framecolor) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - FrameColor lets you adjust the Steam Frame's display colors from the SteamVR dashboard inside the headset.

### Video Playing / Streaming / Recording

- [Frame Mic Tuner](https://github.com/sasaken1102r/frame-mic-tuner) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - SteamVR dashboard panel to switch the Steam Frame mic's echo cancellation and noise suppression (unofficial).
- [Frame-Audio-Mixer](https://frame-audio-mixer.marcus-universe.com/) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Lets you create multiple audio channels and mixes on the Steam Frame or over the wireless stream to your PC.
- [Stream Frame](https://streamframe.app/) ![closed source](https://img.shields.io/badge/Source-Closed-red) - The missing streaming and recording utility for Steam Frame.
- [MatineeVR](https://embedding-shapes.itch.io/matineevr) ![ai md](https://img.shields.io/badge/AI-Markdown-yellow) - An experimental, open-source VR video player built specifically to run standalone on Steam Frame.
- [framecorder](https://framecorder.coah80.com/) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - A recorder for the steam frame that runs on the headset itself. record, clip, sync.
- [video2webxr](https://github.com/phit/video2webxr) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Watch YouTube 360°/VR180 videos and videos on other sites in your PC VR headset via WebXR (Chromium extension).
- [Gantry](https://0x5311f56b.itch.io/gantry) ![closed source](https://img.shields.io/badge/Source-Closed-red) - An OpenXR VR video player for Linux. x64 / arm64. Steam Frame native as well as desktop.
- [Frame Cinema](https://sframelab.itch.io/frame-cinema) ![closed source](https://img.shields.io/badge/Source-Closed-red) ![stale](https://img.shields.io/badge/Status-Stale-orange) - A cinema app for Steam Frame. It plays Netflix, HBO Max and Disney+ on a big screen, with a few different places to watch in.
- [Pixel VR Player](https://github.com/Pixelplanet/Pixel-VR-Player) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - A native VR video player for the Valve Steam Frame, playing flat 2D, 180°, and 360° video (mono and stereoscopic 3D) from local storage and the local network.
- [StreamXR](https://github.com/FauxxYT/StreamXR) ![ai md](https://img.shields.io/badge/AI-Markdown-yellow) - A browser Extension that allows you to stream video to your VR/AR device.
- [FramePlayerX](https://github.com/remotesojourner/frameplayerx) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - A VR video player for the Valve Steam Frame. It plays flat, 180°, 360° and fisheye videos, in 2D or 3D, from the headset, a microSD card, a USB drive or a media server. It runs natively on the headset.
- [VideoFrameVR](https://github.com/seaweeduk/VideoFrameVR) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - A native, high-performance VR video player for the Steam Frame: 8K 180° and 360° hardware-decoded video at 120 Hz, with eye-tracked foveated rendering.
- [FrameGrab](https://github.com/RxVreality/FrameGrab) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Play a Switch 2 or other HDMI source through a USB capture card on a big screen in the Steam Frame, with sound and optional smooth motion. Runs natively on the headset with its own USB video driver, no root or kernel module needed.
- [framedepth](https://github.com/guix8/framedepth) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - Real-time 2D-to-3D for video and images in Chrome on the Steam Frame.
- [JellyXR](https://github.com/Cuteminded/JellyXR) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - Watch your Jellyfin movies and shows on a virtual screen in VR.

### Voice Control

- [FrameYap](https://github.com/baketnk/frame-yap) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - On-device voice typing for Steam Frame: hold a button, speak, review, type. Local speech recognition, no cloud.
- [frame-voice](https://github.com/techieyann/frame-voice) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Voice dictation for Steam Frame. Speak into a text field using your controllers, without a keyboard or an always-on microphone.
- [fuelCell](https://github.com/juanramosjr1/frame-voice) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Speak into any text box on your Steam Frame: the Steam store search, a browser, Discord. It also gives you easy Copy, Paste and Select all using your controllers.
- [whisper-frame](https://github.com/groffta/whisper-frame) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - On-device push-to-talk voice typing for the Steam Frame.


--------------------

## Guides & Scripts

- [Post About Initial Problems](https://www.reddit.com/r/SteamFrame/comments/1wsgihj/how_i_solved_all_my_problems_with_my_frame/) - A liked post on reddit describing on most common problems after the initial release.
- [Valve TroubleShooting Script](https://github.com/ValveSoftware/SteamVR-for-Linux/blob/master/frame-dongle-troubleshoot.sh) ![valve official](https://img.shields.io/badge/Official-Valve-green) - A very quickly-written script to try to track down and spot the most-commonly-seen problems with using the Steam Frame wireless dongle on Linux.
- [Arch Linux Streaming Setup Guide](https://www.reddit.com/r/SteamFrame/s/WJzYvCwetQ) - A detailed guide on how to stream from an Arch Linux remote machine.
- [frame-commons catalog](https://github.com/frame-commons/catalog) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - Every open-source Steam Frame project we could find on GitHub, rebuilt weekly, with licences, what each one changes on the headset (for many so far) and which headset updates it was tested on. Also as JSON for tools to read.

------------------

## Accessories

- [Official Steam Frame CAD Files](https://gitlab.steamos.cloud/SteamHardware/SteamFrame) ![valve official](https://img.shields.io/badge/Official-Valve-green) - Public Steam Frame CAD and electrical references.
- [Official Arcturus Vision CAD Files](https://arcturus.vision/developers) ![arcturus official](https://img.shields.io/badge/Official-Arcturus-blue) - Official guides, samples, and resources for developers building with the Arcturus Vision Camera.
- [Arcturus Vision Camera](https://arcturus.vision/) ![arcturus official](https://img.shields.io/badge/Official-Arcturus-blue) - 5K HDR color passthrough and more for Steam Frame.
- [Spigen Controller Grips](https://www.amazon.com/dp/B0GV1LQT9N) - Padded Comfort Strap, Adjustable Size, Non-Slip Dotted Grip, Silicone Fit for Steam Frame. (NOTE: These are known to cover some of the tracking IR thus degrading the tracking, especially the finger tracking.)
- [Fossmon VR Headset Stand](https://www.amazon.com/dp/B0HFQLHDDY) - Universal headset stand compatible with Meta Quest 3 3S 2, Vision Pro, Valve Index and Steam Frame.
- [Frame Workshop](https://github.com/Nieko27/Frame-Workshop) - A repo for all things steam frame hardware.
- [Babble Mouth Tracker Pro](https://babble.diy/store/babble-tracker-pro/) ![stale](https://img.shields.io/badge/Status-Stale-red) - Face/mouth tracker by Project Babble. Also available as DIY [source](https://github.com/Project-Babble/ProjectBabble).
- [SolidSlime Table Tennis Adapter](https://solidslime.net/product/solidslime-adapter-for-eleven-table-tennis-on-steam-frame/) - An adapter for table tennis games like Eleven Table Tennis VR.
- [VR Headset Stand Desk or Wall Mount](https://www.etsy.com/listing/4593486035/steam-frame-magnetic-charging-stand-for)- Stand for Steam Frame, controllers, lens protection and optional magnetic charging. Mountable to a desk or wall.

### Prescription Lenses

- [Zenni Prescription Lenses](https://www.zennioptical.com/p/steamframe-vr-prescription-insert/VR80004) ![official licensed](https://img.shields.io/badge/Official-3rd__Party-blue)
- [VR Optician Prescription Lenses](https://vroptician.com/prescription-lens-inserts/valve-steam-frame)
- [WIDMOvr Prescription Lenses](https://widmovr.com/product/steam-frame-prescription-lens-adapters/)
- [AMVR Prescription Lenses](https://www.amvrshop.com/products/amvr-nl2-prescription-lenses-steam-frame)
- [VR-Rock Prescription Lenses](https://www.vr-rock.com/products/steam-frame-prescription-lenses)
- [HONSVR Prescription Lenses](https://honsvr.com/product/custom-steam-frame-prescription-lenses-by-honsvr/)

### Cases

- [Harbor Freight Apache 3800 (US)](https://www.harborfreight.com/3800-weatherproof-protective-case-large-black-63927.html) - This is not a case officially designed for Steam Frame but there is [a reddit post](https://www.reddit.com/r/SteamFrame/s/HkRnAJCRWS) saying it fits perfectly.
- [Txtcu Quest 3 Case (EU)](https://www.amazon.de/-/en/Txtcu-Quest-Bag-Accessories-Controllers/dp/B0D9S2K8H6?th=1) - (NOTE: It has been suggested that Steam Frame doesn't fit into this case properly with the ergo kit and hand straps) Mini Case with hard shell for Quest 3/3S but Steam Frame fits as well.
- [HMF ODK100 Outdoor Case (EU)](https://www.amazon.com.be/dp/B08K3K5NHY) - Strong outdoor case with pre-cut foam for cameras. [hagglezon link](https://www.hagglezon.com/en/l/B08K3K5NHY/hmf)
- [Shall Universal Camera Case (EU)](https://amzn.eu/d/0bpvnmbM) - Water, dust and shock proof hard shell case. There is a 3D printable ventilation mod at [makerworld](https://makerworld.com/en/models/3435155-vented-steam-frame-case-badge-with-a-drill-guide#profileId-3916796).
- [JYS-SDM016 Quest 3 Case (AliExpress)](https://www.aliexpress.com/item/1005013181166491.html) - Hard Shell Case for Steam Frame/Meta Quest 3.
- [Storage Bag (AliExpress)](https://www.aliexpress.com/item/1005013193216681.html) - Storage bag suitable for Steam Frame VR Dustproof protective storage bag.
- [Venom Carry Headset (UK)](https://amzn.eu/d/0hHUysj0) - A compact case that can fit Steam Frame Headset and controllers.
- [Dakine Goggle Stash (EU)](https://amzn.eu/d/0f7eJhhR) - A small case that can fit Steam Frame and all accesories.

### Printables

#### Cases
- [Soft Foam Case](https://makerworld.com/en/models/3664332-steam-frame-case-soft-foam) - A form fitted protective case for the Steam Frame VR headset and controllers. It has accommodation for the ergonomic accessories kit as well as the Arcturus Vision camera. It is designed to be printed with foaming TPU.

#### Headset

- [PD100 Mount](https://github.com/DeeJanuz/steam-frame-pd100-mount) ![stale](https://img.shields.io/badge/Status-Stale-orange) - 3D-printable mounts that carry a BoboVR PD100 battery above or below the Valve Steam Frame's rear battery pod.
- [DIY Top Strap](https://www.printables.com/model/1861609-steam-frame-diy-top-strap-2-clips-webbing) - 3D printable top strap for the Steam Frame.
- [Steam Frame Modular Back Clip](https://www.patreon.com/SpanishPotato/posts/steam-frame-back-171534740) - A modular clip for the back of the Steam Frame, which can attach multiple mods onto it like external batteries.
- [Steam Frame Battery Add On v2](https://makerworld.com/en/models/3430937-steam-frame-battery-add-on-v2#profileId-3911577) - A 3D printable add on for extra battery.
- [Steam Frame Cross Strap Mod](https://www.printables.com/model/1870209-steam-frame-cross-strap-mod) - A 3D printable head strap that lifts the Steam Frame from the sides.
- [Steam Frame Head Strap Accessories](https://www.printables.com/model/1877371-steam-frame-head-strap-accessories) - 3 mods in one: Webbing Clip FrontBack, Webbing Clip Sides, Steam Frame Cross Clip.
- [Deeper Face Spacer for Steam Frame (8 mm)](https://www.printables.com/model/1903322-deeper-face-spacer-for-steam-frame-8-mm) - A 3D printable deper face spacer for Steam Frame. Includes magnets.
- [Steam Frame Audio Enhancer Mod](https://www.printables.com/model/1888952-speaker-waveguide-audio-enhancer-for-steam-frame) - A 3D printable mod for fixing the direction of Steam Frame speakers.
- [Parametric Ugreen Dongle Holder](https://www.printables.com/model/1882170-parametric-ugreen-dongle-holder-for-steam-frame) - A small adapter allowing you to use a Ugreen dock on a frame, the dock easily clips in and still allows for a headstrap.
- [Framekenstein S3 Mod](https://www.printables.com/model/1925222-framekenstein-bobovr-s3-s3-pro-m3-and-m3-pro-adapt) - A set of adapters made to allow Steam Frame to be mounted onto BoboVR S3, S3 Pro, M3, and M3 Pro straps.
- [Zenni Lens Adapter](https://makerworld.com/en/models/3661372-steam-frame-lens-adapter-for-index-zenni-lenses) - A modified lens adapter for the Steam Frame based on a popular Valve Index adapter.

#### Controllers

- [Steam Frame Controllers Gamepad Coupler](https://makerworld.com/en/models/3404888-steam-frame-controllers-gamepad-coupler#profileId-3877306) - 3D printable Steam Frame controller adapter that merges two controller into one.
- [Steam Frame Controller Battery Door with Loop](https://www.printables.com/model/1875832-steam-frame-controller-battery-door-with-loop) - A 3D printable version of the Steam Frame controller battery door with the ability to loop a strap with it.
- [Spigen Straps Ergonomics Kit Key](https://www.printables.com/model/1875894-13mm-narrow-steam-frame-ergonomics-kit-controller) - A narrower version of the controller key. 13mm wide loop, to fit the Spigen hand strap kit.
- [Ancillary Steam Frame Strap Mod](https://www.printables.com/model/1871400-ancillary-steam-frame-controller-strap-mod-50-offi) - A strap mod with official cad data + reinforced injection molding design to improve 3d printability.

------------------

## Gaming

- [FramePort](https://github.com/spoopyghosty0/frameport) ![ai md](https://img.shields.io/badge/AI-Markdown-yellow) - Port games to work with the Steam Frame.
- [Quest2Frame](https://github.com/vesper8/Quest2Frame) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Transfer Quest games to Steam Frame (Original repository was taken down. This is a fork).
- [Wiicompiled VR Frame](https://github.com/mitch030504/Wiicompiled_VR_Frame) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - Wiicompiled OpenXR for steam frame.
- [dolphinXR](https://github.com/iChris4/dolphinXR) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - A GameCube / Wii emulator, allowing you to play games for these two platforms on PC with improvements and in VR.
- [Baiji](https://github.com/thejerf/baijiSteamVR) ![ai md](https://img.shields.io/badge/AI-Markdown-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Steam Frame-specific fork of DolphinXR for Wii and Gamecube games; integrated 3D and Steam Frame controller support.
- [CitraVR-steam-frame](https://github.com/SPD13/CitraVR-steam-frame) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) ![stale](https://img.shields.io/badge/Status-Stale-orange) - Port of the leading 3DS emulator, Citra — designed for playing 3DS homebrew and personal game backups in 3D on the go with your Steam Frame.
- [Azahar for Frame](https://github.com/simplysanatori/AzaharVR) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - Native Arm64 Azahar (3DS) with CitraVR's VR modes for the Steam Frame, no Lepton needed. Quality-of-life improvements and lower CPU and GPU load for better battery life.
- [SpeedBreaker](https://github.com/SpeedBreakerProject/speedbreaker) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - Native port of Need for Speed: Most Wanted (2005) from a static recompilation of the Xbox 360 version; runs on the Steam Frame. Bring your own disc.
- [SpeedBreaker Carbon](https://github.com/SpeedBreakerProject/speedbreaker-carbon) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - The same for Need for Speed: Carbon (2006). Bring your own disc.
- [OpenXWA](https://github.com/neitey/OpenXWA-Quest) ![ai readme](https://img.shields.io/badge/AI-Readme-yellow) - X-Wing Alliance with OpenXR VR support, with a Steam Frame port.
- [Ringfall: Mjolnir VR](https://github.com/Cesarus85/mjolnir-vr) ![ai md](https://img.shields.io/badge/AI-Markdown-yellow) - An unofficial VR mod for Halo: Combat Evolved on Quest 3/3S and Steam Frame. Bring your own disc image.
- [Before Your Frames](https://github.com/davidciglesias/before-your-frames) ![ai scan](https://img.shields.io/badge/AI-Text_Scan-yellow) - Before Your Eyes VR mod using the Steam Frame's eye tracking.
- [Venture](https://github.com/Villagers654/Venture) ![ai contributor](https://img.shields.io/badge/AI-Contributor-yellow) - A Meta Quest emulator for PC VR. Play the Quest games you own on Windows and Linux.
