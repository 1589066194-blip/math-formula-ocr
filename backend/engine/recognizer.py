"""Pix2Text wrapper for math formula recognition."""

import io
import logging
from PIL import Image
from engine.latex2unicode import latex_to_unicode

logger = logging.getLogger(__name__)

_recognizer = None


def _get_recognizer():
    """Lazily initialize the Pix2Text recognizer."""
    global _recognizer
    if _recognizer is None:
        try:
            from pix2text import Pix2Text
            _recognizer = Pix2Text()
            logger.info("Pix2Text recognizer initialized")
        except ImportError:
            logger.error(
                "pix2text not installed. Install with: pip install pix2text"
            )
            raise
    return _recognizer


def recognize_formulas(image: Image.Image) -> list[dict]:
    """Recognize math formulas in an image.

    Args:
        image: PIL Image to process. Can be RGB or grayscale.

    Returns:
        List of dicts with keys: latex, unicode, confidence, box.
    """
    recognizer = _get_recognizer()

    buf = io.BytesIO()
    image.save(buf, format="PNG")
    image_bytes = buf.getvalue()

    results = recognizer.recognize(image_bytes)

    output = []
    for r in results:
        latex = r.get("text", "")
        if not latex:
            continue

        unicode_text = latex_to_unicode(latex)
        confidence = r.get("score", 0.0)

        box = None
        if "position" in r:
            pos = r["position"]
            box = [pos[0][0], pos[0][1], pos[2][0], pos[2][1]]

        output.append({
            "latex": latex,
            "unicode": unicode_text,
            "confidence": round(float(confidence), 4),
            "box": box,
        })

    return output
