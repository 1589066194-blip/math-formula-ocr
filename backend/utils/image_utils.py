"""Image preprocessing utilities for formula OCR."""

from __future__ import annotations

from typing import Optional

from PIL import Image, ImageEnhance, ImageFilter
import io


def preprocess_image(image_bytes: bytes) -> Image.Image:
    """Enhance image for better OCR recognition.

    Args:
        image_bytes: Raw image bytes.

    Returns:
        Preprocessed PIL Image in grayscale mode.
    """
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")

    # Enhance contrast
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(1.5)

    # Enhance sharpness
    enhancer = ImageEnhance.Sharpness(img)
    img = enhancer.enhance(1.3)

    # Convert to grayscale and denoise
    gray = img.convert("L")
    gray = gray.filter(ImageFilter.MedianFilter(size=3))

    return gray


def validate_image(image_bytes: bytes, max_size_mb: int = 10) -> Optional[str]:
    """Validate uploaded image.

    Args:
        image_bytes: Raw image bytes.
        max_size_mb: Maximum file size in megabytes.

    Returns:
        Error message string if invalid, None if valid.
    """
    if len(image_bytes) > max_size_mb * 1024 * 1024:
        return f"Image exceeds {max_size_mb}MB limit"

    try:
        img = Image.open(io.BytesIO(image_bytes))
        if img.format.lower() not in ("png", "jpeg", "jpg", "webp"):
            return f"Unsupported format: {img.format}. Use PNG, JPG, or WEBP"
    except Exception as e:
        return f"Invalid image file: {str(e)}"

    return None


def image_to_bytes(img: Image.Image, fmt: str = "PNG") -> bytes:
    """Convert PIL Image to bytes for API response preview."""
    buf = io.BytesIO()
    img.save(buf, format=fmt)
    return buf.getvalue()
