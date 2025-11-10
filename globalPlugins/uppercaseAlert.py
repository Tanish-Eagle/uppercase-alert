import re
import globalPluginHandler
import tones
import textInfos
import threading


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._upper_re = re.compile(r"[A-Z]")
        self._last_line_text = None
        self._beep_thread = None

    def _queue_beeps(self, count: int):
        """Queue multiple beeps asynchronously."""
        def _worker():
            for _ in range(count):
                tones.beep(1000, 50)
                # Add small gap so they sound distinct
                threading.Event().wait(0.05)
        t = threading.Thread(target=_worker, daemon=True)
        t.start()
        self._beep_thread = t

    def _check_line_and_beep(self, textInfo):
        """Check line and queue beeps for uppercase letters."""
        try:
            textInfo.expand(textInfos.UNIT_LINE)
            line = textInfo.text or ""
        except Exception:
            return

        normalized = " ".join(line.split()).strip()
        if not normalized or normalized == self._last_line_text:
            return
        self._last_line_text = normalized

        matches = list(self._upper_re.finditer(normalized))
        if matches:
            self._queue_beeps(len(matches))

    def event_caret(self, obj, nextHandler=None):
        try:
            ti = obj.makeTextInfo(textInfos.POSITION_CARET)
            self._check_line_and_beep(ti)
        except Exception:
            pass
        if nextHandler:
            nextHandler()
