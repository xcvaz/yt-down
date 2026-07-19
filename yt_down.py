import concurrent.futures
import os
import sys
import yt_dlp

# --- ASCII THEME & STYLING ---
class Style:
    CYAN = '\033[96m'
    MAGENTA = '\033[95m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    RESET = '\033[0m'

BANNER = f"""{Style.CYAN}{Style.BOLD}
 ██╗   ██╗████████╗       ██████╗  ██████╗ ██╗    ██╗███╗   ██╗
 ╚██╗ ██╔╝╚══██╔══╝       ██╔══██╗██╔═══██╗██║    ██║████╗  ██║
  ╚████╔╝    ██║   ██████╗██║  ██║██║   ██║██║ █╗ ██║██╔██╗ ██║
   ╚██╔╝     ██║   ╚═════╝██║  ██║██║   ██║██║███╗██║██║╚██╗██║
    ██║      ██║          ██████╔╝╚██████╔╝╚███╔███╔╝██║ ╚████║
    ╚═╝      ╚═╝          ╚═════╝  ╚═════╝  ╚══╝╚══╝ ╚═╝  ╚═══╝
{Style.MAGENTA}  ::: YT-DOWN // TERMINAL MEDIA EXTRACTOR V2.0 :::{Style.RESET}
"""

def print_step(msg):
    print(f"{Style.BOLD}{Style.GREEN}[+] {msg}{Style.RESET}")

def print_warn(msg):
    print(f"{Style.BOLD}{Style.YELLOW}[!] {msg}{Style.RESET}")

def print_err(msg):
    print(f"{Style.BOLD}{Style.RED}[x] {msg}{Style.RESET}")

def get_ydl_opts(format_type, quality, output_dir="downloads"):
    """Returns dynamic yt-dlp configuration based on format and quality choices."""
    os.makedirs(output_dir, exist_ok=True)

    opts = {
        "outtmpl": f"{output_dir}/%(title)s.%(ext)s",
        "ignoreerrors": True,
        "concurrent_fragment_downloads": 5,
        "quiet": True,
        "no_warnings": True,
    }

    if format_type == "mp3":
        opts["format"] = "bestaudio/best"
        opts["postprocessors"] = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": str(quality),
            }
        ]
    elif format_type == "mp4":
        if quality == "best":
            opts["format"] = "bestvideo+bestaudio/best"
        else:
            # Targets video height <= requested quality and merges best audio
            opts["format"] = f"bestvideo[height<={quality}]+bestaudio/best[height<={quality}]/best"
        opts["merge_output_format"] = "mp4"

    return opts


def download_single_video(url, format_type, quality, output_dir="downloads"):
    """Downloads a single video/audio file."""
    print_step(f"Initiating single stream extraction: {Style.DIM}{url}{Style.RESET}")
    opts = get_ydl_opts(format_type, quality, output_dir)
    opts["quiet"] = False  # Show yt-dlp native progress bar for singles

    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            ydl.download([url])
        print_step("Download and conversion sequence complete!\n")
    except Exception as e:
        print_err(f"Stream extraction failed: {e}")


def download_playlist_fast(url, format_type, quality, max_workers=4, output_dir="downloads"):
    """Extracts playlist items and downloads multiple tracks simultaneously."""
    print_step("Scraping playlist metadata...")

    extract_opts = {
        "extract_flat": "in_playlist",
        "quiet": True,
        "ignoreerrors": True,
    }
    with yt_dlp.YoutubeDL(extract_opts) as ydl:
        info = ydl.extract_info(url, download=False)

    if "entries" not in info or not info["entries"]:
        print_err("No accessible media found. Playlist might be empty or private.")
        return

    video_urls = [entry["url"] for entry in info["entries"] if entry and "url" in entry]
    total_videos = len(video_urls)
    playlist_title = info.get("title", "Unknown Playlist")

    print_step(f"Locked onto '{Style.CYAN}{playlist_title}{Style.GREEN}' ({total_videos} items).")
    print_step(f"Spinning up thread pool ({max_workers} concurrent workers)...")

    opts = get_ydl_opts(format_type, quality, output_dir)

    def download_task(video_url, index):
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                ydl.download([video_url])
            print(f"  {Style.GREEN}✓{Style.RESET} [{index}/{total_videos}] Successfully processed: {Style.DIM}{video_url}{Style.RESET}")
        except Exception as e:
            print(f"  {Style.RED}✗{Style.RESET} [{index}/{total_videos}] Failed: {video_url} | {e}")

    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [
            executor.submit(download_task, v_url, idx + 1)
            for idx, v_url in enumerate(video_urls)
        ]
        concurrent.futures.wait(futures)

    print_step("Playlist extraction cycle finished!\n")


def prompt_menu():
    """Renders the interactive CLI menu."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print(BANNER)

    url = input(f"{Style.BOLD}>>> Enter Target URL: {Style.RESET}").strip()
    if not url:
        print_err("No URL detected. Aborting sequence.")
        sys.exit(1)

    print(f"\n{Style.BOLD}>>> Select Target Format:{Style.RESET}")
    print(f"  [{Style.CYAN}1{Style.RESET}] Audio Only (MP3)")
    print(f"  [{Style.CYAN}2{Style.RESET}] Video + Audio (MP4)")
    fmt_choice = input(f"{Style.BOLD}Selection [1/2]: {Style.RESET}").strip()

    format_type = "mp3" if fmt_choice == "1" else "mp4"
    quality = "256"  # Safe default

    print(f"\n{Style.BOLD}>>> Select Quality Target:{Style.RESET}")
    if format_type == "mp3":
        print(f"  [{Style.CYAN}1{Style.RESET}] 128k (Standard / Compact)")
        print(f"  [{Style.CYAN}2{Style.RESET}] 192k (High)")
        print(f"  [{Style.CYAN}3{Style.RESET}] 256k (Ultra - Recommended)")
        print(f"  [{Style.CYAN}4{Style.RESET}] 320k (Maximum)")
        q_choice = input(f"{Style.BOLD}Selection [1-4]: {Style.RESET}").strip()
        q_map = {"1": "128", "2": "192", "3": "256", "4": "320"}
        quality = q_map.get(q_choice, "256")
    else:
        print(f"  [{Style.CYAN}1{Style.RESET}] 480p (Standard Definition)")
        print(f"  [{Style.CYAN}2{Style.RESET}] 720p (HD)")
        print(f"  [{Style.CYAN}3{Style.RESET}] 1080p (Full HD)")
        print(f"  [{Style.CYAN}4{Style.RESET}] Best Available (4K/8K Uncapped)")
        q_choice = input(f"{Style.BOLD}Selection [1-4]: {Style.RESET}").strip()
        q_map = {"1": "480", "2": "720", "3": "1080", "4": "best"}
        quality = q_map.get(q_choice, "1080")

    print("\n" + "─" * 50 + "\n")
    return url, format_type, quality


def main():
    url, format_type, quality = prompt_menu()

    if "playlist" in url or "list=" in url:
        print_warn("Playlist structure recognized. Routing to concurrent extractor...")
        download_playlist_fast(url, format_type, quality, max_workers=4)
    else:
        print_warn("Single target recognized. Routing to standard extractor...")
        download_single_video(url, format_type, quality)


if __name__ == "__main__":
    main()
