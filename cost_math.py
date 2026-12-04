"""Validation and undiscounted, constant-dollar transmission cost equations."""

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation

from models import MAX_PERCENT, MAX_YEARS, MIN_YEARS, Scenario
from research_data import CONSTRUCTION

PERCENT = Decimal(100)
MILLION = Decimal(1_000_000)


@dataclass(frozen=True)
class Bill:
    """Computed totals in dollars, with annual upkeep in dollars per year."""

    annual: Decimal
    upkeep: Decimal
    partial: Decimal
    replacement: Decimal
    retirement: Decimal
    salvage: Decimal
    expanded: Decimal


def parse_years(text: str) -> int:
    """Validate an integer number of study years."""
    message = f"Enter a whole number of years from {MIN_YEARS} to {MAX_YEARS}."
    try:
        years = int(text)
    except ValueError:
        raise ValueError(message) from None
    if not MIN_YEARS <= years <= MAX_YEARS:
        raise ValueError(message)
    return years


def parse_percent(text: str, label: str) -> Decimal:
    """Validate a finite percentage with at most two decimal places."""
    message = f"{label} must be between 0 and {MAX_PERCENT}, with up to two decimal places."
    try:
        value = Decimal(text.strip())
    except InvalidOperation:
        raise ValueError(message) from None
    if not value.is_finite() or not 0 <= value <= MAX_PERCENT or value.as_tuple().exponent < -2:
        raise ValueError(message)
    return value.quantize(Decimal("0.01"))


def bill(scenario: Scenario) -> Bill:
    """Apply each rate once to initial construction, using the same dollar base."""
    annual = CONSTRUCTION * scenario.upkeep / PERCENT
    upkeep = annual * scenario.years
    partial = CONSTRUCTION + upkeep
    replacement = CONSTRUCTION * scenario.replacement / PERCENT
    retirement = CONSTRUCTION * scenario.retirement / PERCENT
    salvage = CONSTRUCTION * scenario.salvage / PERCENT
    expanded = partial + replacement + retirement - salvage
    return Bill(annual, upkeep, partial, replacement, retirement, salvage, expanded)


def money(dollars: Decimal | int) -> str:
    """Format dollars as millions for the project and lifetime bills."""
    return f"${Decimal(dollars) / MILLION:,.2f}M"
