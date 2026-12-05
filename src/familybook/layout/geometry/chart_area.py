"""
Family Book Layout Subsystem

Chart Area

Defines the usable rectangular area available for
chart placement after Theme-provided page and chart
spacing are applied.
"""

from dataclasses import dataclass

@dataclass(frozen=True)
class EffectivePageSize:
    """
    Effective physical page dimensions after the
    configured orientation has been applied.

    Dimensions are expressed in millimetres.
    """

    width: float
    height: float

@dataclass(frozen=True)
class ChartArea:
    """
    Physical chart area expressed in millimetres.
    """

    x: float
    y: float
    width: float
    height: float
    
@dataclass(frozen=True)
class MarginArea:
    """
    Physical page area remaining after the
    page margins have been applied.
    """

    x: float
    y: float
    width: float
    height: float
    
@dataclass(frozen=True)
class HeaderArea:
    """
    Physical page header area expressed in millimetres.
    """

    x: float
    y: float
    width: float
    height: float


@dataclass(frozen=True)
class FooterArea:
    """
    Physical page footer area expressed in millimetres.
    """

    x: float
    y: float
    width: float
    height: float