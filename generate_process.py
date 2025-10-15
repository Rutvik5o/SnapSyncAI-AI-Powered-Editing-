import os
import time
import subprocess

from text_to_audio import text_to_speech_file
# This gives the folder where generatee_process.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

doneFile= os.path.join(BASE_DIR, "done.txt")
userUploadDir = os.path.join(BASE_DIR, "user_upload")



def text_to_audio(folder):
    print("Audio for:", folder)
    # build the full, correct path
    desc_path = os.path.join(userUploadDir, folder, "dec.txt")
    # now open the file from VidSnapAI/user_upload/…
    with open(desc_path, "r", encoding="utf-8", errors="replace") as f:
     text = f.read()

    print(text, folder)
    text_to_speech_file(text, folder)


def create_reel(folder):
    command = f'''ffmpeg -f concat -safe 0 -i user_upload/{folder}/input.txt -i  user_upload/{folder}/audio.mp3 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black" -c:v libx264 -r 30 -pix_fmt yuv420p -c:a aac -shortest static/reels/{folder}.mp4'''

    subprocess.run(command,shell=True,check=True)
    print("Reel for:", folder)


if __name__ == "__main__":
    while True:
        print("Processing Queue...")

        # Make sure 'done.txt' exists before reading
        if not os.path.exists("done.txt"):
            open("done.txt", "w").close()

        with open("done.txt", "r") as f:
            done_folders = [line.strip() for line in f if line.strip()]

        # Make sure 'user_uploads' directory exists
        if not os.path.exists("user_upload"):
            os.makedirs("user_upload")

        folders = os.listdir("user_upload")

        for folder in folders:
            if folder not in done_folders:
                try:
                    print(f"▶️ Processing folder: {folder}")
                    text_to_audio(folder)
                    create_reel(folder)
                    with open("done.txt", "a") as f:
                        f.write(folder + "\n")
                    print(f"✅ Done: {folder}")
                except Exception as e:
                    print(f"❌ Error processing folder {folder}: {e}")

        time.sleep(4)




        
