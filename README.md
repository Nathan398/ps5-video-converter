# PS5 Video Converter

A lightweight Python tool that batch converts and standardizes video files to H.264/AAC MP4 format specifically optimized for playback via the **PlayStation 5 Media Gallery**.

Featuring native Windows File Explorer dialogs, user-friendly queue management, and automated metadata placement (`+faststart`) to ensure smooth compatibility with PS5 external storage indexing.

---

## Features

- **GUI File Picker:** Add individual video files or entire folders with native Windows Explorer popups.
- **Queue Management:** Inspect, build, or clear your list of files before starting conversion.
- **PS5 Format Standardization:** Converts videos to **H.264 (AVC) Main Profile 4.1**, Constant Frame Rate (23.976 FPS), and stereo AAC audio (160 kbps, 48 kHz).
- **Faststart Indexing:** Positions MP4 `moov` atom headers at the front of the file, preventing index errors in the PS5 Media Gallery.
- **Flexible Destination Routing:** Save batch conversions to a single directory or choose destination folders individually per file.

---

## Prerequisites

1. **Python 3.7+** (Includes standard libraries `tkinter`, `subprocess`, `os`, `shutil`, `sys`).
2. **FFmpeg**: Required for media encoding.
   - Download FFmpeg from [ffmpeg.org](https://ffmpeg.org/download.html).
   - Ensure `ffmpeg.exe` is added to your system's `PATH` environment variable (or specify its path when prompted by the app).

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Nathan398/ps5-video-converter.git](https://github.com/Nathan398/ps5-video-converter.git)
   cd ps5-video-converter

Run the converter:

Bash
python ps5_converter.py
How to View Converted Videos on PS5
To ensure your PlayStation 5 detects your converted files:

Format a USB drive as exFAT or FAT32.

Create a folder named VIDEO at the top level (root directory) of the USB drive:

Plaintext
E:\VIDEO\MyProject_PS5.mp4
Transfer your converted *_PS5.mp4 files into the VIDEO folder.

Plug the USB drive into your PS5 console.

On the PS5 home menu:

Navigate to Game Library > Installed > Media Gallery, OR

Press the Create (Share) button on your DualSense controller, select the recent capture thumbnail on the left, and choose Go to Media Gallery.

Select the USB tab to browse and preview your content.

Purpose & Legal Notice
Intended Use
This application helps independent video creators, filmmakers, educators, animators, and editors preview their original works, edits, and portfolio projects directly on PlayStation 5 hardware.

Copyright & Anti-Piracy Statement
This application is strictly not intended to support copyright infringement or piracy. Unauthorized reproduction, distribution, or encoding of copyrighted motion pictures, broadcasts, or third-party media without express permission from the copyright holder is illegal under federal and international laws.

In the United States, criminal copyright infringement (17 U.S.C. § 506 and 18 U.S.C. § 2319) carries severe criminal penalties, including fines of up to $250,000 per offense and up to 5 years in federal prison.

Please respect creators and copyright laws by only encoding media you own or have explicit rights to preview.

<!-- Dynamic GitHub Release Badge -->
[![Latest Release](https://img.shields.io/github/v/release/Nathan398/ps5-video-converter?style=flat-square&color=blue)](https://github.com/Nathan398/ps5-video-converter/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[📥 **Download Latest Windows Executable (.exe)**](https://github.com/Nathan398/ps5-video-converter/releases/latest)
[⬇️ **Download PS5VideoConverter.exe (v1.0.0)**](https://github.com/Nathan398/ps5-video-converter/releases/download/v1.0.0/PS5VideoConverter.exe)
