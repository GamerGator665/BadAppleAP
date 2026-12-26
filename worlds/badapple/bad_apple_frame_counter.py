import cv2
from tkinter import Tk, filedialog

def main():
    root = Tk()
    root.withdraw()

    video_path = filedialog.askopenfilename(
        title="Select a video",
        filetypes=[
            ("Video files", "*.mp4 *.mkv *.avi *.mov *.webm *.wmv *.flv"),
            ("All files", "*.*"),
        ],
    )
    root.destroy()

    if not video_path:
        print("No video selected.")
        return

    video = cv2.VideoCapture(video_path)

    if not video.isOpened():
        print("Could not open the video.")
        return

    reported_count = int(video.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = video.get(cv2.CAP_PROP_FPS)
    duration = video.get(cv2.CAP_PROP_FRAME_COUNT) / fps if fps else None

    print(f"\nVideo: {video_path}")
    print(f"Reported frame count: {reported_count:,}")
    if fps:
        print(f"Reported frame rate: {fps:.6g} FPS")
    if duration is not None:
        print(f"Approximate duration: {duration:.2f} seconds")

    video.release()

    print("\nNote: this is the frame count reported by OpenCV's video backend.")

if __name__ == "__main__":
    main()
