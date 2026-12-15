from typing import Annotated

from pydantic import StringConstraints

TEXT_PATTERN = r"^[A-Za-z0-9$%&#.:_ -]*$"

# Only the allowed characters are shared. Length and requiredness are set per field.
SafeText = Annotated[str, StringConstraints(strip_whitespace=True, pattern=TEXT_PATTERN)]
