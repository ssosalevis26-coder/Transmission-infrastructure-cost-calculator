"""Exercise each Drafter route and the published and modeled cost boundaries."""

import unittest
from decimal import Decimal

from drafter import Page

import main
from cost_math import bill, parse_percent, parse_years
from models import Scenario, State
from research_data import CONSTRUCTION, PACKAGES, REPOSITORY


class CostsTest(unittest.TestCase):
    """Check the numerical model and input validation."""

    def test_construction_reconciles_without_overlap(self) -> None:
        self.assertEqual([row[1] for row in PACKAGES], [2_000_000, 6_000_000, 65_000_000, 12_000_000,
                                                       5_000_000, 4_000_000])
        self.assertEqual(len({row[0] for row in PACKAGES}), 6)
        self.assertEqual(CONSTRUCTION, 94_000_000)
        self.assertEqual(bill(Scenario("", 1, Decimal(0), Decimal(0), Decimal(0), Decimal(0), True)).expanded,
                         CONSTRUCTION)

    def test_default_costs(self) -> None:
        result = bill(State().snapshot())
        self.assertEqual(result.annual, 1_410_000)
        self.assertEqual(result.upkeep, 56_400_000)
        self.assertEqual(result.partial, 150_400_000)
        self.assertEqual(result.expanded, 162_620_000)

    def test_invalid_years(self) -> None:
        for value in ("0", "101", "3.5", "nan", "", "-1"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_years(value)
        self.assertEqual(parse_years("100"), 100)

    def test_invalid_rates(self) -> None:
        for value in ("-1", "101", "NaN", "sNaN", "inf", "", "1.005", "1e9999"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_percent(value, "Upkeep")
        self.assertEqual(parse_percent("0", "Upkeep"), 0)
        self.assertEqual(parse_percent("100", "Upkeep"), 100)

    def test_salvage_is_subtracted_once(self) -> None:
        values = State(salvage=Decimal(2)).snapshot()
        self.assertEqual(bill(values).expanded, 160_740_000)


class RoutesTest(unittest.TestCase):
    """Invoke the exact registered route functions with visitor state."""

    def test_read_routes(self) -> None:
        routes = (
            (main.index, "build the power grid"),
            (main.grid, "grid.svg"),
            (main.study, "$94,000,000"),
            (main.lifetime, "$150.40M"),
            (main.stages, "Retirement and recycling"),
            (main.equipment, "57–67%"),
            (main.appendix, "$162.62M"),
            (main.sources, "PDF p. 50"),
            (main.about, REPOSITORY),
            (main.compare, "start comparing scenarios"),
        )
        state = State()
        for handler, expected in routes:
            with self.subTest(route=handler.__name__):
                result = handler(state)
                self.assertIsInstance(result, Page)
                self.assertIn(expected, str(result.content))
                self.assertIs(result.state, state)

    def test_report_and_model_are_separate(self) -> None:
        state = State()
        published = str(main.study(state).content)
        self.assertIn("planning figures", published)
        self.assertNotIn("$150.40M", published)
        default = str(main.lifetime(state).content)
        self.assertIn("Partial model", default)
        self.assertNotIn("$162.62M", default)
        expanded = str(main.calculate(state, "40", "1.5", "10", "3", "0", True).content)
        self.assertIn("Expanded what-if", expanded)
        self.assertIn("$162.62M", expanded)

    def test_update_and_reset_all_settings(self) -> None:
        state = State()
        result = main.calculate(state, "50", "2", "11", "4", "1", True)
        self.assertEqual(state.snapshot(), Scenario("", 50, Decimal(2), Decimal(11), Decimal(4), Decimal(1), True))
        self.assertIn("$188.00M", str(result.content))
        self.assertIn("$201.16M", str(main.appendix(state).content))
        main.reset(state)
        self.assertEqual(state, State())

    def test_rejected_form_preserves_inputs_and_state(self) -> None:
        state = State()
        result = main.calculate(state, "50", "2", "11", "4", "NaN", True)
        self.assertIn("Salvage credit must", str(result.content))
        self.assertIn("NaN", str(result.content))
        self.assertEqual(state, State())

    def test_save_load_remove_and_compare(self) -> None:
        state = State()
        main.calculate(state, "50", "2", "11", "4", "1", True)
        main.save_case(state, " Higher upkeep ")
        self.assertIsInstance(state.scenarios[0], Scenario)
        self.assertIn("$201.16M", str(main.compare(state).content))
        self.assertIn("already in use", str(main.save_case(state, "higher upkeep").content))
        self.assertIn("Enter a scenario name", str(main.save_case(state, " ").content))
        self.assertEqual(len(state.scenarios), 1)
        main.reset(state)
        self.assertEqual(state.scenarios[0].years, 50)
        self.assertIn("Choose an existing scenario", str(main.load_case(state, "missing").content))
        main.load_case(state, "Higher upkeep")
        self.assertEqual(state.years, 50)
        self.assertTrue(state.expanded)
        self.assertIn("Choose an existing scenario", str(main.remove_case(state, "missing").content))
        main.remove_case(state, "Higher upkeep")
        self.assertEqual(state.scenarios, [])
        self.assertEqual(state.years, 50)
        self.assertEqual(State().scenarios, [])


if __name__ == "__main__":
    unittest.main()
