import pytest
from pydantic import BaseModel, Field, ValidationError

from backend.core.types import SafeText


class Sample(BaseModel):
    code: SafeText = Field(min_length=2, max_length=5)
    note: SafeText | None = Field(default=None, max_length=10)


def test_accepts_allowed_characters():
    assert Sample(code="Ab1$%").code == "Ab1$%"


def test_rejects_disallowed_characters():
    with pytest.raises(ValidationError):
        Sample(code="a<b")


def test_length_is_configured_per_field():
    with pytest.raises(ValidationError):
        Sample(code="a")
    with pytest.raises(ValidationError):
        Sample(code="abcdef")
    assert Sample(code="ab", note="x" * 10).note == "x" * 10


def test_optional_field_defaults_to_none_and_required_is_enforced():
    assert Sample(code="ab").note is None
    with pytest.raises(ValidationError):
        Sample()
