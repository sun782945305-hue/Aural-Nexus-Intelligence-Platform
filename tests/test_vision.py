"""
Aural Nexus Intelligence Platform v4.1 - test suite.
"""

import io

import pytest
from PIL import Image


class TestImageService:
    """Tests for the image processing service."""

    @pytest.fixture
    def image_service(self):
        from app.services import ImageService

        return ImageService()

    @pytest.fixture
    def test_image(self):
        """Create a small sample image."""
        img = Image.new("RGB", (100, 100), color=(100, 150, 200))
        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        buffer.seek(0)
        return buffer.getvalue()

    def test_validate_valid_image(self, image_service, test_image):
        """Validate that a normal image is accepted."""
        is_valid, msg, img = image_service.validate_image(test_image)
        assert is_valid is True
        assert img is not None
        assert img.width == 100
        assert img.height == 100

    def test_validate_invalid_data(self, image_service):
        """Validate that invalid bytes are rejected."""
        is_valid, msg, img = image_service.validate_image(b"not an image")
        assert is_valid is False
        assert img is None

    def test_preprocess_resize(self, image_service, test_image):
        """Ensure preprocessing performs resize correctly."""
        img = Image.open(io.BytesIO(test_image))
        processed, metadata = image_service.preprocess(
            img,
            target_size=(50, 50),
            format="PNG",
        )
        assert len(processed) > 0
        assert metadata["resized_to"] == (50, 50)

    def test_create_waveform(self, image_service):
        """Ensure waveform rendering returns a valid image buffer."""
        audio_data = [0.5, 0.8, 0.3, 0.9, 0.2] * 100
        waveform = image_service.create_waveform_visualization(
            audio_data=audio_data,
            width=500,
            height=100,
        )
        assert len(waveform) > 0

        img = Image.open(io.BytesIO(waveform))
        assert img.width == 500
        assert img.height == 100

    def test_color_schemes(self, image_service):
        """Ensure supported color schemes are registered."""
        assert "default" in image_service.COLOR_SCHEMES
        assert "professional" in image_service.COLOR_SCHEMES
        assert "retro" in image_service.COLOR_SCHEMES
        assert "neon" in image_service.COLOR_SCHEMES


class TestVisionService:
    """Tests for the vision analysis service."""

    @pytest.fixture
    def vision_service(self):
        from app.services import VisionService

        return VisionService()
