import sys
import threading
from pathlib import Path
from typing import Callable, Optional
import shutil
import subprocess
sys.modules.setdefault("kivy_deps", None) # Getting this video player to work was... a struggle. I had to try to get kvui to load from base AP, while getting PySide6 to import from PATH.
try:
    import kvui
except ImportError:
    pass
try:
    import PySide6
except ImportError:
    py_exe = shutil.which("python") or shutil.which("python3")
    if py_exe:
        site_pkgs = subprocess.check_output(
            [py_exe, "-c", "import site; print(site.getsitepackages()[-1])"],
            text=True,
        ).strip()
        if site_pkgs not in sys.path:
            sys.path.append(site_pkgs)
from PySide6.QtCore import Qt, QUrl, QObject, Signal
from PySide6.QtGui import QPixmap, QImage
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow
from PySide6.QtMultimedia import (
    QMediaPlayer,
    QAudioOutput,
    QVideoSink,
    QVideoFrame,
)
import pkgutil
import tempfile

def get_video_path() -> str:
    filename = "【東方】Bad Apple ＰＶ【影絵】.mp4"
    local_file = Path(__file__).resolve().parent / filename
    if local_file.is_file():
        return str(local_file)
    out_path = Path(tempfile.gettempdir()) / filename
    if not out_path.exists():
        data = pkgutil.get_data(__package__ or "badapple", filename)
        if data is None:
            raise FileNotFoundError(f"Could not find {filename} inside .apworld")
        out_path.write_bytes(data)
    return str(out_path)

TOTAL_FRAMES = 6572

class StdinBridge(QObject):
    unlocked = Signal(int)

class BadPlayer(QMainWindow):
    def __init__(
        self,
        video_path: str,
        on_frame_played: Callable[[int], None],
    ):
        super().__init__()
        self.setWindowTitle("Bad Archipelago")
        self.resize(720, 540)
        self.video_label = QLabel()
        self.video_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.video_label.setStyleSheet("background-color: black;")
        self.setCentralWidget(self.video_label)
        self.max_unlocked_frame = 0
        self.current_frame = 0
        self.pending_frame: Optional[tuple[int, QImage]] = None
        self.on_frame_played = on_frame_played
        self.player = QMediaPlayer(self)
        self.audio = QAudioOutput(self)
        self.player.setAudioOutput(self.audio)
        self.video_sink = QVideoSink(self)
        self.player.setVideoSink(self.video_sink)
        self.video_sink.videoFrameChanged.connect(
            self.handle_video_frame
        )
        self.player.setSource(
            QUrl.fromLocalFile(str(Path(video_path).resolve()))
        )
    def handle_video_frame(self, frame: QVideoFrame):
        if self.pending_frame is not None:
            return
        if not frame.isValid():
            return
        self.current_frame += 1
        frame_number = self.current_frame
        image = frame.toImage()
        if image.isNull():
            print(f"Could not decode frame {frame_number}", file=sys.stderr, flush=True)
            return
        if frame_number > self.max_unlocked_frame:
            self.pending_frame = (frame_number, image)
            self.player.pause()
            print(f"Waiting for unlock: Frame {frame_number}", file=sys.stderr, flush=True)
            return
        self.display_frame(frame_number, image)
    def display_frame(self, number: int, image: QImage):
        pixmap = QPixmap.fromImage(image)
        self.video_label.setPixmap(
            pixmap.scaled(
                self.video_label.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )
        self.on_frame_played(number)
    def set_max_unlocked_frame(self, frame: int):
        self.max_unlocked_frame = max(
            0, min(frame, TOTAL_FRAMES)
        )
        print(f"Unlocked through Frame {self.max_unlocked_frame}", file=sys.stderr, flush=True)
        if self.pending_frame is not None:
            number, image = self.pending_frame
            if number <= self.max_unlocked_frame: # TO BE IMPLEMENTED.
                self.pending_frame = None
                self.display_frame(number, image)
                self.player.play()
    def start(self):
        self.player.play()
    def resizeEvent(self, event):
        super().resizeEvent(event)
        pixmap = self.video_label.pixmap()
        if pixmap is not None:
            self.video_label.setPixmap(
                pixmap.scaled(
                    self.video_label.size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )

if __name__ == "__main__":
    app = QApplication(sys.argv)
    video_file = sys.argv[1] if len(sys.argv) > 1 else get_video_path()
    def frame_played(number: int):
        print(number, flush=True)
    player = BadPlayer(
        video_file,
        frame_played,
    )
    bridge = StdinBridge()
    bridge.unlocked.connect(player.set_max_unlocked_frame)
    player.show()
    player.start()
    def listen_stdin():
        for line in sys.stdin:
            line = line.strip()
            if line.isdigit():
                bridge.unlocked.emit(int(line))
    threading.Thread(target=listen_stdin, daemon=True).start()
    sys.exit(app.exec())
