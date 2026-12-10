import pytest

from triage.schemas import KBChunk


@pytest.fixture
def chunks():
    return [
        KBChunk(
            source="account.md",
            title="Reset your password",
            text="Click Forgot password on the login page to get a reset link.",
        ),
        KBChunk(
            source="billing.md",
            title="Refund policy",
            text="Duplicate charges are refunded within 5 business days.",
        ),
        KBChunk(
            source="technical.md",
            title="Supported browsers",
            text="We support Chrome, Firefox, Safari and Edge.",
        ),
    ]
