"""Typed records for the lifetime calculator and saved scenarios."""

from dataclasses import dataclass, field
from decimal import Decimal

DEFAULT_YEARS = 40
DEFAULT_UPKEEP = Decimal("1.5")
DEFAULT_REPLACEMENT = Decimal("10")
DEFAULT_RETIREMENT = Decimal("3")
DEFAULT_SALVAGE = Decimal("0")
MIN_YEARS, MAX_YEARS = 1, 100
MAX_PERCENT = 100
MAX_NAME_LENGTH = 60


@dataclass(frozen=True)
class Scenario:
    """Snapshot of the inputs needed to reproduce a saved estimate."""

    name: str
    years: int
    upkeep: Decimal
    replacement: Decimal
    retirement: Decimal
    salvage: Decimal
    expanded: bool


@dataclass
class State:
    """The current inputs and comparison list for a visitor."""

    years: int = DEFAULT_YEARS
    upkeep: Decimal = DEFAULT_UPKEEP
    replacement: Decimal = DEFAULT_REPLACEMENT
    retirement: Decimal = DEFAULT_RETIREMENT
    salvage: Decimal = DEFAULT_SALVAGE
    expanded: bool = False
    scenarios: list[Scenario] = field(default_factory=list)

    def snapshot(self, name: str = "") -> Scenario:
        """Copy the current scalar inputs into an independent record."""
        return Scenario(name, self.years, self.upkeep, self.replacement, self.retirement, self.salvage, self.expanded)
