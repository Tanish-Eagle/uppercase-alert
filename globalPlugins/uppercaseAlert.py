"""
Uppercase Alert — global plugin
Beeps when the current line contains any uppercase letters.
"""

import re
import globalPluginHandler
import tones
import textInfos


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._last_line_text = None
        self._upper_re = re.compile(r"[A-Z]")

    def _check_line_and_beep(self, textInfo):
        """Check text of the current line and beep if it contains uppercase letters."""
        try:
            textInfo.expand(textInfos.UNIT_LINE)
            line = textInfo.text or ""
        except Exception:
            return

        # Normalize for comparison
        normalized = " ".join(line.split()).strip()
        if not normalized or normalized == self._last_line_text:
            return
        self._last_line_text = normalized

        if self._upper_re.search(normalized):
            try:
                tones.beep(1000, 60)
            except Exception:
                pass

    def event_caret(self, obj, nextHandler=None):
        """Triggered when caret moves while typing/editing."""
        try:
            ti = obj.makeTextInfo(textInfos.POSITION_CARET)
            self._check_line_and_beep(ti)
        except Exception:
            pass
        if nextHandler:
            nextHandler()

    def event_reviewPositionChanged(self, obj, nextHandler=None):
        """Triggered when review cursor moves."""
        try:
            ti = obj.makeTextInfo(textInfos.POSITION_CARET)
            self._check_line_and_beep(ti)
        except Exception:
            pass
        if nextHandler:
            nextHandler()

    def event_gainFocus(self, obj, nextHandler=None):
        """Triggered when focus moves to another control."""
        try:
            ti = obj.makeTextInfo(textInfos.POSITION_CARET)
            self._check_line_and_beep(ti)
        except Exception:
            pass
        if nextHandler:
            nextHandler()
