"""API routes for math formula recognition."""

import logging
from fastapi import APIRouter, UploadFile, File, HTTPException
from engine.recognizer import recognize_formulas
from utils.image_utils import preprocess_image, validate_image

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok"}


@router.post("/api/recognize")
async def recognize(file: UploadFile = File(...)):
    """Recognize math formulas in uploaded image.

    Args:
        file: Image file (PNG, JPG, or WEBP, max 10MB).

    Returns:
        JSON with recognition results.
    """
    image_bytes = await file.read()

    error = validate_image(image_bytes)
    if error:
        raise HTTPException(status_code=400, detail=error)

    try:
        image = preprocess_image(image_bytes)
    except Exception as e:
        raise HTTPException(
            status_code=400, detail=f"Image processing failed: {str(e)}"
        )

    try:
        results = recognize_formulas(image)
    except ImportError:
        raise HTTPException(
            status_code=500,
            detail="Pix2Text engine not available. Ensure pix2text is installed.",
        )
    except Exception as e:
        logger.exception("Recognition failed")
        raise HTTPException(
            status_code=500, detail=f"Recognition failed: {str(e)}"
        )

    return {
        "success": True,
        "count": len(results),
        "results": results,
    }
