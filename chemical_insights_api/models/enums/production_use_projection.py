from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProductionUseProjection(str, Enum):
    DETAIL = "detail"
    CIPHER_EMISSION_SUMMARY = "cipher-emission-summary"
    CIPHER_PROD_VOL = "cipher-prod-vol"

    __str__ = str.__str__


ProductionUseProjectionOrStr: TypeAlias = Annotated[
    ProductionUseProjection | str, open_enum_validator(ProductionUseProjection)
]
