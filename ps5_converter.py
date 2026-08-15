import os
import shutil
import subprocess
import sys
import tkinter as tk
from tkinter import filedialog


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def check_ffmpeg():
    ffmpeg_cmd = shutil.which("ffmpeg")
    if not ffmpeg_cmd:
        print("\n==================================================")
        print(" [!] FFmpeg Requirement Missing")
        print("==================================================")
        print("FFmpeg is required to process video files for PS5.")
        print("Please download FFmpeg from: https://ffmpeg.org/download.html\n")

        user_path = input(
            "Enter full path to ffmpeg.exe (or press Enter to exit): "
        ).strip('"')
        if user_path and os.path.isfile(user_path):
            return user_path
        else:
            print("\nFFmpeg not found. Exiting application.")
            sys.exit(1)
    return ffmpeg_cmd


def select_files_via_dialog():
    """Opens a native Windows file selection dialog."""
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    files = filedialog.askopenfilenames(
        title="Select Video Files to Convert",
        filetypes=[
            (
                "Video Files",
                "*.mp4 *.mkv *.avi *.mov *.wmv *.m4v *.ts *.flv *.webm",
            ),
            ("All Files", "*.*"),
        ],
    )
    root.destroy()
    return list(files)


def select_folder_via_dialog():
    """Opens a native Windows folder selection dialog and recursively finds video files."""
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    folder_path = filedialog.askdirectory(
        title="Select Folder Containing Video Files"
    )
    root.destroy()

    if not folder_path:
        return []

    found_files = []
    valid_exts = (".mp4", ".mkv", ".avi", ".mov", ".wmv", ".m4v", ".ts", ".flv", ".webm")
    for dirpath, _, filenames in os.walk(folder_path):
        for f in sorted(filenames):
            if f.lower().endswith(valid_exts):
                found_files.append(os.path.join(dirpath, f))

    return found_files


def select_destination_dialog():
    """Opens a native Windows directory picker dialog for the output folder."""
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    folder_path = filedialog.askdirectory(
        title="Select Destination Folder for Converted Files"
    )
    root.destroy()
    return folder_path


def build_file_queue():
    queue = []

    while True:
        clear_screen()
        print("==================================================")
        print("                FILE QUEUE BUILDER                ")
        print("==================================================")
        print(f" Current Queue Count: {len(queue)} file(s)\n")

        if queue:
            print(" Files currently in Queue:")
            for idx, f in enumerate(queue, 1):
                print(f"   {idx}. {os.path.basename(f)}")
            print("\n--------------------------------------------------")

        print(" Options:")
        print("  [1] Add Individual File(s) (via File Explorer)")
        print("  [2] Add Entire Folder of Videos (via Folder Explorer)")
        print("  [3] Clear Queue")
        print("  [4] Done (Proceed to Conversion)")
        print("  [5] Cancel (Return to Main Menu)")
        print("--------------------------------------------------")

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            selected = select_files_via_dialog()
            for f in selected:
                if f not in queue:
                    queue.append(f)
        elif choice == "2":
            selected = select_folder_via_dialog()
            added = 0
            for f in selected:
                if f not in queue:
                    queue.append(f)
                    added += 1
            if not selected:
                print("\n[!] No folder was selected or no video files found inside.")
                input("Press Enter to continue...")
        elif choice == "3":
            queue.clear()
        elif choice == "4":
            if not queue:
                print("\n[!] Queue is empty! Please add files or folders first.")
                input("Press Enter to continue...")
                continue
            break
        elif choice == "5":
            return []

    return queue


def convert_queue(ffmpeg_bin, queue):
    if not queue:
        return

    clear_screen()
    print("==================================================")
    print(f"        Ready to Process {len(queue)} File(s)")
    print("==================================================")

    mode = "single"
    if len(queue) > 1:
        print("\nHow would you like to save the output files?")
        print(" [1] Save ALL converted files to ONE folder")
        print(" [2] Choose a destination folder for EACH file individually")
        choice = input("\nSelect option (1 or 2, default 1): ").strip()
        if choice == "2":
            mode = "individual"

    single_dir = ""
    if mode == "single":
        print("\nOpening folder dialog to choose destination directory...")
        single_dir = select_destination_dialog()
        if not single_dir:
            print("[!] No destination folder selected. Aborting batch.")
            input("Press Enter to return to main menu...")
            return

    successful = 0
    failed = 0

    clear_screen()
    print("==================================================")
    print("           Starting Batch Conversion              ")
    print("==================================================")

    for idx, input_file in enumerate(queue, 1):
        if mode == "individual":
            print(f"\n--- File {idx} of {len(queue)}: {os.path.basename(input_file)} ---")
            print("Select output folder for this file...")
            out_dir = select_destination_dialog()
            if not out_dir:
                print(f"[Skipped] No directory selected for {os.path.basename(input_file)}")
                failed += 1
                continue
        else:
            out_dir = single_dir

        base_name = os.path.splitext(os.path.basename(input_file))[0]
        output_file = os.path.join(out_dir, f"{base_name}_PS5.mp4")

        cmd = [
            ffmpeg_bin,
            "-y",
            "-i",
            input_file,
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-profile:v",
            "main",
            "-level",
            "4.1",
            "-pix_fmt",
            "yuv420p",
            "-r",
            "23.976",
            "-c:a",
            "aac",
            "-b:a",
            "160k",
            "-ar",
            "48000",
            "-movflags",
            "+faststart",
            output_file,
        ]

        print(f"\n[Processing {idx}/{len(queue)}] {os.path.basename(input_file)}")
        try:
            subprocess.run(cmd, check=True)
            print(f"[Success] Saved: {output_file}")
            successful += 1
        except subprocess.CalledProcessError:
            print(f"[Error] Failed to convert: {input_file}")
            failed += 1

    print("\n==================================================")
    print(f"       Batch Complete: {successful} Passed, {failed} Failed")
    print("==================================================")
    print("To view your media on your PlayStation 5:")
    print("  1. Transfer converted files onto an exFAT or FAT32 USB drive.")
    print("  2. Place them inside a folder named 'VIDEO' on the drive.")
    print("  3. Insert the USB drive into your PS5.")
    print("  4. Go to your home screen, scroll all the way right to 'Game Library',")
    print("     and look under the 'Installed' tab to open Media Gallery.")
    print("  5. Alternatively, press the Create (Share) button on your controller,")
    print("     select your recent capture preview on the left, and choose 'Go to Media Gallery'.")
    print("==================================================\n")
    input("Press Enter to return to main menu...")


def show_info():
    clear_screen()
    print("==================================================")
    print("                  APPLICATION INFO                ")
    print("==================================================")
    print("Purpose & Intent:")
    print("  This application is designed specifically to assist independent video")
    print("  creators, filmmakers, educators, and animators in previewing their original")
    print("  works, edits, and projects on PlayStation 5 hardware.")
    print("\n  [!] LEGAL NOTICE REGARDING COPYRIGHT & PIRACY:")
    print("  This tool is strictly NOT intended to support copyright infringement or piracy.")
    print("  Unauthorized reproduction, distribution, or encoding of copyrighted motion")
    print("  pictures and media without express permission from the copyright holder is illegal")
    print("  under federal and international law.")
    print("\n  In the United States, criminal copyright infringement (17 U.S.C. § 506 and")
    print("  18 U.S.C. § 2319) is investigated by federal authorities and carries severe penalties,")
    print("  including criminal fines of up to $250,000 per offense and up to 5 years in federal prison.")
    print("  Please respect creators and copyright laws by only encoding media you own or have")
    print("  explicit rights to preview.")
    print("\nTechnical Overview:")
    print("  - Encodes video to H.264 (AVC) Main Profile 4.1 with Constant Frame Rate (23.976 FPS).")
    print("  - Encodes audio to stereo AAC-LC at 160 kbps, 48 kHz.")
    print("  - Applies '+faststart' to position MP4 moov metadata headers at the front of the file,")
    print("    preventing PS5 Media Gallery indexing failure.")
    print("\nUSB Drive Layout Requirement:")
    print("  - Ensure your USB drive is formatted as exFAT or FAT32.")
    print("  - Converted files MUST be inside a top-level folder named 'VIDEO'.")
    print("    Example: E:\\VIDEO\\MyProject_PS5.mp4")
    print("==================================================")
    input("\nPress Enter to return to main menu...")


def show_about():
    clear_screen()
    print("==================================================")
    print("                       ABOUT                      ")
    print("==================================================")
    print("I have found that fostering these qualities can inspire others to explore")
    print("their own creative and educational journeys. Creating something you are proud")
    print("of can be challenging and time-consuming. Whenever I feel overwhelmed, stressed,")
    print("or unhappy with what I am working on, I remember what I am doing and what I am")
    print("a part of. We are here to have fun and learn as educators and filmmakers, but")
    print("also as students learning through the process of interacting with others. I strive")
    print("to share the feeling of connection through the lens of a camera, the lead in our")
    print("pencils, and our bodies in the classroom -- to help foster a strong sense")
    print("of community.\n")

    print("I am passionate about helping people engage with learning in very meaningful ways.")
    print("As an educator, filmmaker, writer, and artist, my goal is to create work that")
    print("encourages curiosity, collaboration, and a genuine love for learning and")
    print("storytelling. By openly sharing my values and experiences, I aim to inspire")
    print("others to find passion in what they love and to use it not only to better understand")
    print("their role as professionals but also to inspire others to bring a similar level of")
    print("passion to their careers, to stay passionate, and to find what they really love.")
    print("Connecting through shared values can foster community and motivate others to pursue")
    print("their creative and educational passions.\n")

    print("Portfolio: https://nathanvarner.wixsite.com/nvport")
    print("==================================================")
    input("\nPress Enter to return to main menu...")


def main():
    ffmpeg_bin = check_ffmpeg()

    while True:
        clear_screen()
        print("==================================================")
        print("          Welcome to PS5 Video Converter          ")
        print("==================================================")
        print(" [1] Start (Queue & Convert Files)")
        print(" [2] Info (How it works, Legal Notice & PS5 Requirements)")
        print(" [3] About")
        print(" [4] Close")
        print("==================================================")

        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            queue = build_file_queue()
            if queue:
                convert_queue(ffmpeg_bin, queue)
        elif choice == "2":
            show_info()
        elif choice == "3":
            show_about()
        elif choice == "4":
            confirm = input("\nAre you sure you want to exit? (y/N): ").strip().lower()
            if confirm in ["y", "yes"]:
                print("\nGoodbye!")
                sys.exit(0)


if __name__ == "__main__":
    main()