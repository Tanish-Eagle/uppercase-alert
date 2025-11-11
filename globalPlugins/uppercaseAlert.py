import re
import globalPluginHandler
import tones
import textInfos
import threading
import ui
import config


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._upper_re = re.compile(r"[A-Z]")
        self._last_line_text = None
        self._beep_thread = None

        # --- Register config section (required for persistence) ---
        spec = {
            "enabled": "boolean(default=True)"
        }
        config.conf.spec["uppercaseAlert"] = spec

        # Load persisted value safely
        try:
            self.enabled = config.conf["uppercaseAlert"]["enabled"]
        except Exception:
            self.enabled = True  # fallback if config not ready

    def _save_state(self):
        """Save current enabled/disabled state to NVDA config."""
        try:
            config.conf["uppercaseAlert"]["enabled"] = self.enabled
            config.conf.save()
        except Exception:
            pass

    def _queue_beeps(self, count: int):
        """Queue multiple beeps asynchronously."""
        if not self.enabled:
            return

        def _worker():
            for _ in range(count):
                tones.beep(1000, 50)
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

    # --- Keyboard command section ---
    __gestures = {
        "kb:NVDA+shift+u": "toggleUppercaseAlert",
    }

    def script_toggleUppercaseAlert(self, gesture):
        """Toggle uppercase alert beeping on or off."""
        self.enabled = not self.enabled
        self._save_state()
        status = "on" if self.enabled else "off"
        ui.message(f"Uppercase alert {status}")
