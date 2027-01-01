"""What The Lounge needs to start."""

import pytest
from pytest_homeassistant_app import AppDefaults


@pytest.fixture
def app_defaults() -> AppDefaults:
    """It doesn't start without a user."""
    return {"options": {"users": ["ada"]}}
