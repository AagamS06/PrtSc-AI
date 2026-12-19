"""`--snip` client helper against a real QLocalServer (offscreen Qt).
Run: QT_QPA_PLATFORM=offscreen python tests/test_snip_flag.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PyQt6.QtCore import QEventLoop, QTimer  # noqa: E402
from PyQt6.QtNetwork import QLocalServer  # noqa: E402
from PyQt6.QtWidgets import QApplication  # noqa: E402

import main as app_main  # noqa: E402

NAME = "PrtSc-AI-test-snip"


def main() -> int:
    qapp = QApplication.instance() or QApplication(sys.argv)

    # nothing listening -> False (so `--snip` can say "not running" and exit 1)
    QLocalServer.removeServer(NAME)
    assert app_main.request_snip(100, NAME) is False

    # a stand-in for the running copy: replies "ok" and records the snip request
    snips = []
    server = QLocalServer()
    assert server.listen(NAME)

    def on_conn():
        c = server.nextPendingConnection()

        def on_read():
            msg = bytes(c.readAll()).decode()
            if not msg.startswith("hello:"):  # same branch main.py uses for a snip
                snips.append(msg)
            c.write(b"ok")
            c.flush()

        c.readyRead.connect(on_read)

    server.newConnection.connect(on_conn)

    # request_snip blocks on the socket, so let the server answer from a timer-driven loop
    result = []
    loop = QEventLoop()

    def run():
        # server-side handling needs the event loop; call from a worker thread
        import threading
        t = threading.Thread(target=lambda: result.append(app_main.request_snip(2000, NAME)))
        t.start()
        poll = QTimer()
        poll.setInterval(10)

        def check():
            if not t.is_alive():
                poll.stop()
                loop.quit()

        poll.timeout.connect(check)
        poll.start()
        run.poll = poll

    QTimer.singleShot(0, run)
    loop.exec()
    assert result == [True], result
    assert snips == ["snip"], snips
    server.close()
    print("snip flag tests passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
