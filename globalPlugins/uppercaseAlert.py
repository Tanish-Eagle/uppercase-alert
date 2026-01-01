import re
import globalPluginHandler
import tones
import textInfos
import threading
import ui
import config
import logging

log = logging.getLogger(__name__)

class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self._upper_re = re.compile(r"[A-Z]")
        self._last_line_start = None
        self._typing = False
        self._typing_timer = None
        self._beep_thread = None

        # ------------------------------
        # Add config spec for both enabled + debugging
        # ------------------------------
        spec = {
            "enabled": "boolean(default=True)",
            "debug": "boolean(default=False)"
        }
        config.conf.spec["uppercaseAlert"] = spec

        try:
            self.enabled = config.conf["uppercaseAlert"]["enabled"]
        except Exception:
            self.enabled = True

        try:
            self.debug = config.conf["uppercaseAlert"]["debug"]
        except Exception:
            self.debug = False

        self._log("Plugin initialized, enabled=%s debug=%s" % (self.enabled, self.debug))

        self._last_line_start = object()
        self._log("Initial line reset complete")

    # ---------------------------------------
    # Debug helper
    # ---------------------------------------
    def _log(self, msg):
        if self.debug:
            log.debug("UppercaseAlert: " + str(msg))

    # ---------------------------------------
    # Save state for enabled + debug flags
    # ---------------------------------------
    def _save_state(self):
        try:
            config.conf["uppercaseAlert"]["enabled"] = self.enabled
            config.conf["uppercaseAlert"]["debug"] = self.debug
            config.conf.save()
        except Exception as e:
            log.error("UppercaseAlert: Error saving config: %s" % e)

    # --------------------------
    # Beeping
    # --------------------------
    def _queue_beeps(self, count: int):
        if not self.enabled:
            self._log("Beeping suppressed (disabled)")
            return

        self._log("Queuing %d beep(s)" % count)

        def _worker():
            for i in range(count):
                self._log("Beep %d/%d" % (i + 1, count))
                tones.beep(1000, 50)
                threading.Event().wait(0.05)

        t = threading.Thread(target=_worker, daemon=True)
        t.start()
        self._beep_thread = t

    # --------------------------
    # Line checking
    # --------------------------
    def _check_line_and_beep(self, textInfo):
        self._log("Checking line")

        try:
            textInfo.expand(textInfos.UNIT_LINE)
            line = textInfo.text or ""
        except Exception as e:
            self._log("Failed to expand line: %s" % e)
            return

        self._log("Current line = %r" % line)

        try:
            lineID = textInfo.bookmark
        except Exception:
            lineID = line

        if lineID == self._last_line_start:
            self._log("Same line, ignoring")
            return

        if self._typing:
            self._log("Typing detected — skip beep, do NOT record line")
            return

        self._last_line_start = lineID

        matches = self._upper_re.findall(line)
        self._log("Uppercase count = %d" % len(matches))

        if matches:
            self._queue_beeps(len(matches))

    # --------------------------
    # Typing suppression
    # --------------------------
    def _flag_typing(self):
        self._log("Typing detected, suppressing beeps")
        self._typing = True

        if self._typing_timer and self._typing_timer.is_alive():
            self._typing_timer.cancel()

        def _clear():
            self._log("Typing timeout cleared")
            self._typing = False

        timer = threading.Timer(0.20, _clear)
        timer.daemon = True
        timer.start()
        self._typing_timer = timer

    def event_keyboardInput(self, gesture):
        typed = getattr(gesture, "typedCharacter", None)

        if typed:
            self._log("Key typed: %r" % typed)
            self._flag_typing()
            return

        return super().event_keyboardInput(gesture)

    def event_typedCharacter(self, obj, nextHandler=None, **kwargs):
        ch = kwargs.get("ch")
        self._log("typedCharacter event: %r" % ch)

        self._flag_typing()

        if nextHandler:
            nextHandler()

    # --------------------------
    # Caret movement
    # --------------------------
    def event_caret(self, obj, nextHandler=None):
        self._log("Caret moved")

        try:
            ti = obj.makeTextInfo(textInfos.POSITION_CARET).copy()
            self._check_line_and_beep(ti)
        except Exception as e:
            self._log("Caret error: %s" % e)

        if nextHandler:
            nextHandler()

    # --------------------------
    # Keyboard commands
    # --------------------------
    __gestures = {
        "kb:NVDA+shift+u": "toggleUppercaseAlert",
        "kb:NVDA+shift+ctrl+u": "toggleDebugLogging",
    }

    def script_toggleUppercaseAlert(self, gesture):
        self.enabled = not self.enabled
        self._save_state()
        self._log("Toggled enabled=%s" % self.enabled)
        ui.message("Uppercase alert %s" % ("on" if self.enabled else "off"))

    def script_toggleDebugLogging(self, gesture):
        self.debug = not self.debug
        self._save_state()

        # Log *after* enabling
        if self.debug:
            self._log("Debug logging ENABLED")
            ui.message("Debug logging on")
        else:
            ui.message("Debug logging off")
