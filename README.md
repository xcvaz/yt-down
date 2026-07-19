# ░▒▓ YT-DOWN ▓▒░

An interactive, retro-styled command-line interface (CLI) tool for downloading and converting YouTube videos and playlists into high-quality MP3s or MP4s. Built on top of the powerful `yt-dlp` library, this tool features multithreaded parallel downloading, smart playlist scraping, and zero-dependency ANSI terminal styling.

---

```text
 ██╗   ██╗████████╗       ██████╗  ██████╗ ██╗    ██╗███╗   ██╗
 ╚██╗ ██╔╝╚══██╔══╝       ██╔══██╗██╔═══██╗██║    ██║████╗  ██║
  ╚████╔╝    ██║   ██████╗██║  ██║██║   ██║██║ █╗ ██║██╔██╗ ██║
   ╚██╔╝     ██║   ╚═════╝██║  ██║██║   ██║██║███╗██║██║╚██╗██║
    ██║      ██║          ██████╔╝╚██████╔╝╚███╔███╔╝██║ ╚████║
    ╚═╝      ╚═╝          ╚═════╝  ╚═════╝  ╚══╝╚══╝ ╚═╝  ╚═══╝
  ::: YT-DOWN // TERMINAL MEDIA EXTRACTOR V2.0 :::

An interactive, retro-styled command-line interface (CLI) tool for downloading and converting YouTube videos and playlists into high-quality MP3s or MP4s. Built on top of the powerful `yt-dlp` library, this tool features multithreaded parallel downloading, smart playlist scraping, and zero-dependency ANSI terminal styling.

---

## ⚡ Features

* **Retro ASCII Terminal UI:** Clean, color-coded terminal output using native ANSI escape sequences (no heavy GUI or formatting libraries required).
* **Interactive Selection Menu:** Guided prompts to select target URLs, media formats (MP3/MP4), and specific quality tiers without needing to memorize complex command-line flags.
* **Smart Routing Engine:** Automatically detects whether the provided link is a single video or a full playlist and routes it to the appropriate extraction pipeline.
* **Blazing-Fast Parallel Downloads:** Uses Python's `ThreadPoolExecutor` to download multiple playlist tracks simultaneously, saturating your internet connection for maximum speed.
* **Two-Stage Playlist Scraper:** Performs a lightning-fast metadata "flat extraction" to grab playlist items before initiating background downloads, preventing long startup freezes.
* **Fault-Tolerant Execution:** Automatically ignores private, deleted, or region-blocked videos in a playlist without crashing the application.

---

## 🛠️ Prerequisites

Before running the tool, ensure you have the following installed on your system:

1. **Python 3.7 or higher**
2. **yt-dlp:** The core media extraction library.
3. **FFmpeg:** **CRITICAL REQUIREMENT.** `yt-dlp` requires FFmpeg to extract audio into MP3 format and to merge high-resolution video and audio streams together into MP4s.

### Installing FFmpeg
* **Windows (via Winget):** `winget install Gyan.FFmpeg`
* **macOS (via Homebrew):** `brew install ffmpeg`
* **Linux (Ubuntu/Debian):** `sudo apt update && sudo apt install ffmpeg`

---

