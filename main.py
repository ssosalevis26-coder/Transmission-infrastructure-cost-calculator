"""Public Transmission Cost Calculator, a Python/Drafter explorer of transmission infrastructure costs."""

from collections.abc import Callable

from drafter import (
    Button, CheckBox, Div, Header, Image, Label, Link, Page, PageContent, Paragraph, RawHTML,
    SelectBox, Table, TextBox,
    add_website_css_file, add_website_file, hide_debug_information, route, set_site_information,
    set_website_framed, set_website_title, start_server,
)

from cost_math import bill, money, parse_percent, parse_years
from models import MAX_NAME_LENGTH, State
from research_data import CONSTRUCTION, CT, DOE, MISO, PACKAGES, PJM, REPOSITORY, SOURCES, TRANSFORMER


def page(state: State, title: str, content: list[PageContent], section: str = "") -> Page:
    """Wrap every view in the shared navigation, reading area, and footer."""
    destinations = (
        ("How the grid works", grid), ("UGI study", study), ("Lifetime bill", lifetime),
        ("Cost stages", stages), ("Equipment", equipment), ("Appendix A", appendix),
        ("Sources", sources), ("About", about), ("Saved scenarios", compare),
    )
    navigation = Div(
        Div(
            Link("Public Transmission Cost Calculator", index, classes="brand"),
            Div(*(Link(label, destination, classes="is-current" if section == destination.__name__ else "")
                  for label, destination in destinations), classes="nav-links", role="navigation"),
            classes="navigation-inner"),
        classes="navigation",
    )
    footer = Div(
        Div("Public Transmission Cost Calculator · University of Delaware CISC 106",
            Link("About", about), Link("GitHub repository", REPOSITORY), classes="footer-inner"),
        classes="footer",
    )
    body = [Paragraph(item) if isinstance(item, str) else item for item in content]
    if title:
        body.insert(0, Header(title))
    return Page(state, [
        navigation, Div(*body, classes=f"panel view-{section}", role="main"), footer,
    ])


def card(title: str, *content: PageContent) -> Div:
    """Group related explanations under a descriptive heading."""
    body = [Paragraph(item) if isinstance(item, str) else item for item in content]
    return Div(Header(title, level=2), *body, classes="card")


def next_link(label: str, destination: Callable[[State], Page]) -> Link:
    """Render a prominent link to the next step in the learning journey."""
    return Link(label, destination, classes="primary")


@route
def index(state: State) -> Page:
    """Introduce transmission costs and lead to the Pennsylvania case."""
    return page(state, "", [
        Div(
            Div(
                Div("PJM transmission infrastructure", classes="eyebrow"),
                Header("What does it cost to build the power grid?"),
                Paragraph("Explore what utilities spend to build the lines and substations that move electricity, "
                          "and how researchers estimate the cost of keeping them running.", classes="lead"),
                next_link("Explore the $94M Pennsylvania project", study),
                classes="hero-copy",
            ),
            Div(
                Image("transmission.webp", alt="Transmission line across public lands in Arizona."),
                Link("Photo by Michelle Ailport · BLM Arizona", "https://www.flickr.com/photos/blmaz/54580702749",
                     classes="photo-credit"),
                classes="hero-image",
            ),
            classes="hero",
        ),
        Div(
            card("Where electricity goes", "Follow power from solar panels and wind turbines to your home.",
                 Link("How the grid works", grid)),
            card("What the figures cover", "The case covers transmission infrastructure. Solar and wind explain "
                 "where electricity comes from. Their generation costs are outside this study."),
            classes="home-links",
        ),
    ], "index")


@route
def grid(state: State) -> Page:
    """Explain how renewable electricity reaches a home."""
    steps = (
        ("Make electricity", "Solar panels turn sunlight into electricity. Wind turbines use moving air."),
        ("Raise voltage", "A transformer raises voltage so power can travel at lower current with less heat loss."),
        ("Move power far away", "Transmission lines carry power between regions like highways carry traffic."),
        ("Lower voltage", "A substation routes electricity and lowers its voltage for local delivery."),
        ("Deliver through neighborhoods", "Distribution lines are the local streets of the power grid."),
        ("Power a home", "A nearby transformer lowers voltage again to a level household equipment can use."),
    )
    return page(state, "How electricity gets to your house", [
        "Follow the path from renewable generation through transmission and local delivery.",
        Div(
            Header("From generation to your home", level=2),
            Div(Image("grid.svg", alt="Solar panels and wind, step-up transformer, transmission tower, substation, "
                                      "local wires, then a home. The six steps are explained below.",
                      classes="diagram"), classes="diagram-scroll",
                tabindex=0, role="region", aria_label="Electricity path diagram"),
            Paragraph("Scroll the diagram to follow all six steps.", classes="diagram-hint"),
            Div(*(card(heading, detail) for heading, detail in steps), classes="grid-steps"),
            classes="diagram-panel",
        ),
        next_link("Explore the UGI study", study),
    ], "grid")


@route
def study(state: State) -> Page:
    """Reconcile six published work packages without splitting bundled costs."""
    rows = [[name, f"${amount:,}", f"{amount / CONSTRUCTION:.1%}", detail] for name, amount, detail in PACKAGES]
    rows.append(["Total published estimate", f"${CONSTRUCTION:,}", "100%", "Six planned construction packages"])
    return page(state, "A $94 million grid expansion in Pennsylvania", [
        Div("UGI-2026-0001 · PJM TEAC · MARCH 10, 2026", classes="eyebrow"),
        "UGI Utilities, a Pennsylvania electric and gas utility, proposed new lines and station upgrades "
        "to serve a customer near Hunlock Creek. PJM coordinates the regional power grid.",
        "The customer requested 100 MW initially and 200 MW in total. MW (megawatt) measures electric power. "
        "kV (kilovolt) measures voltage. MVA (megavolt-ampere) describes apparent power used to rate equipment.",
        Header("Where the $94 million goes", level=2),
        Div(Table(rows, ["Construction work", "Published estimate", "Share", "What it covers"]),
            classes="scroll cost-table", tabindex=0, role="region", aria_label="Construction cost table"),
        "These were planning figures at the engineering stage. The $65M Newport package covers the station "
        "with two transformers and its associated connection. Individual equipment invoices are unavailable.",
        Link("Original UGI presentation, slides 5–6", PJM),
        next_link("Explore the lifetime bill", lifetime),
    ], "study")


def input_field(label: str, key: str, value: str, help_text: str) -> Div:
    """Pair each numeric input with its label and guidance."""
    hint_id = f"{key}-help"
    return Div(Label(label, key), TextBox(key, value, aria_describedby=hint_id, **{"aria-label": label}),
               Div(help_text, id=hint_id, classes="hint"))


def lifetime_view(state: State, values: tuple[str, ...], expanded: bool, error: str = "") -> Page:
    """Show last valid results and preserve attempted inputs after a validation error."""
    current = bill(state.snapshot())
    rows = [
        ["Published UGI construction estimate", money(CONSTRUCTION)],
        ["Modeled annual routine upkeep (per year)", money(current.annual)],
        [f"Modeled routine upkeep over {state.years} years", money(current.upkeep)],
        ["Partial model · construction plus routine upkeep", money(current.partial)],
    ]
    results = [
        Div(Table(rows, ["Partial lifetime bill", "Amount"]), classes="scroll cost-table"),
        Link("DOE national planning factor, Chapter 2 p. 32", DOE),
    ]
    if state.expanded:
        results.append(card("Expanded what-if · example allowances",
                            Table([["Major replacement", money(current.replacement)],
                                   ["Retirement and removal", money(current.retirement)],
                                   ["Salvage credit (subtracted)", money(current.salvage)],
                                   ["Expanded what-if total", money(current.expanded)]], ["Modeled line", "Amount"])))
    controls = [
        Header("Adjust the model", level=2),
        Paragraph("All percentages use the original $94M as their base. Enter 0–100%, with up to two decimal places."),
        Div(
            input_field("Study years", "years", values[0], "1–100 whole years. Default 40 adds 40 years of upkeep."),
            input_field("Annual routine upkeep (%)", "upkeep", values[1], "DOE default 1.5%. Applied each year."),
            input_field("Major replacement (%)", "replacement", values[2],
                        "Example default 10%. Adds a one-time cost."),
            input_field("Retirement and removal (%)", "retirement", values[3],
                        "Example default 3%. Adds a one-time cost."),
            input_field("Salvage credit (%)", "salvage", values[4], "Example default 0%. Reduces the bill once."),
            classes="fields",
        ),
        Div(CheckBox("expanded", expanded, **{"aria-label": "Show the expanded what-if bill"}),
            Label("Show the expanded what-if bill", "expanded"), classes="choice"),
        Div(Button("Update the bill", calculate, classes="primary"), Button("Restore defaults", reset),
            classes="actions"),
        Link("See the equations for the current inputs", appendix),
    ]
    if error:
        controls.insert(1, Div(error + " The bill still shows your last valid inputs.", classes="error", role="alert"))
    return page(state, "What could the grid cost over its lifetime?", [
        "The partial model adds estimated routine care to UGI's original construction estimate. "
        "Amounts use constant dollars and are added without discounting.",
        Div(Div(*results, classes="bill-results"), Div(*controls, classes="model-controls"), classes="bill-layout"),
        card("Save the current bill for comparison",
             Label("Scenario name (up to 60 characters)", "name"),
             TextBox("name", "", **{"aria-label": "Scenario name"}),
             Button("Save scenario", save_case), Link("View saved scenarios", compare)),
    ], "lifetime")


@route
def lifetime(state: State) -> Page:
    """Open the calculator with the most recent valid settings."""
    values = (state.years, state.upkeep, state.replacement, state.retirement, state.salvage)
    return lifetime_view(state, tuple(map(str, values)), state.expanded)


@route
def calculate(
    state: State, years: str, upkeep: str, replacement: str, retirement: str, salvage: str, expanded: bool = False,
) -> Page:
    """Validate the whole form before changing any stored field."""
    values = (years, upkeep, replacement, retirement, salvage)
    try:
        valid_years = parse_years(years)
        valid_upkeep = parse_percent(upkeep, "Routine upkeep")
        valid_replacement = parse_percent(replacement, "Replacement")
        valid_retirement = parse_percent(retirement, "Retirement")
        valid_salvage = parse_percent(salvage, "Salvage credit")
    except ValueError as error:
        return lifetime_view(state, values, expanded, str(error))
    state.years, state.upkeep = valid_years, valid_upkeep
    state.replacement, state.retirement, state.salvage = valid_replacement, valid_retirement, valid_salvage
    state.expanded = expanded
    return lifetime(state)


@route
def reset(state: State) -> Page:
    """Restore the calculator defaults and retain saved scenarios."""
    defaults = State()
    return calculate(state, str(defaults.years), str(defaults.upkeep), str(defaults.replacement),
                     str(defaults.retirement), str(defaults.salvage))


@route
def save_case(state: State, name: str) -> Page:
    """Save a named snapshot with a unique case-insensitive name."""
    name = name.strip()
    if not name or len(name) > MAX_NAME_LENGTH:
        return comparison_view(state, "Enter a scenario name from 1 to 60 characters on the lifetime page.")
    if any(scenario.name.casefold() == name.casefold() for scenario in state.scenarios):
        return comparison_view(state, "That name is already in use. Choose another name on the lifetime page.")
    state.scenarios.append(state.snapshot(name))
    return compare(state)


def comparison_view(state: State, error: str = "") -> Page:
    """Read each saved scenario and compute comparable values on the same project."""
    content = [
        "Compare assumptions for the same UGI construction estimate. Scenarios are kept in the current session.",
        Link("Open the lifetime bill", lifetime),
    ]
    if error:
        content.append(Div(error, classes="error", role="alert"))
    if not state.scenarios:
        content.append("Update and save a bill to start comparing scenarios.")
        return page(state, "Saved scenarios", content, "compare")
    rows = []
    names = []
    for scenario in state.scenarios:
        result = bill(scenario)
        names.append(scenario.name)
        rows.append([scenario.name, str(scenario.years), f"{scenario.upkeep}%", money(result.partial),
                     money(result.expanded) if scenario.expanded else "Off"])
    content.extend([
        Div(Table(rows, ["Scenario", "Years", "Upkeep", "Partial", "Expanded what-if"]), classes="scroll"),
        Label("Choose a saved scenario", "selection"),
        SelectBox("selection", names, names[0], **{"aria-label": "Choose a saved scenario"}),
        Div(Button("Load selected scenario", load_case), Button("Remove selected scenario", remove_case),
            classes="actions"),
    ])
    return page(state, "Saved scenarios", content, "compare")


@route
def compare(state: State) -> Page:
    """Open the comparison of saved model configurations."""
    return comparison_view(state)


@route
def load_case(state: State, selection: str) -> Page:
    """Apply the chosen saved assumptions to the calculator."""
    for scenario in state.scenarios:
        if scenario.name == selection:
            return calculate(state, str(scenario.years), str(scenario.upkeep), str(scenario.replacement),
                             str(scenario.retirement), str(scenario.salvage), scenario.expanded)
    return comparison_view(state, "Choose an existing scenario to load.")


@route
def remove_case(state: State, selection: str) -> Page:
    """Remove the chosen saved record, leaving current calculator settings intact."""
    for scenario in state.scenarios:
        if scenario.name == selection:
            state.scenarios.remove(scenario)
            return compare(state)
    return comparison_view(state, "Choose an existing scenario to remove.")


@route
def stages(state: State) -> Page:
    """Explain all seven lifecycle stages and how their costs enter the model."""
    return page(state, "Seven stages of grid infrastructure", [
        "Follow the owners and suppliers from sourcing materials through removal and recycling.",
        Div(
            card("Raw materials", "Copper conducts electricity and steel supports heavy equipment. "
                 "Mining and processing costs flow into finished equipment prices.",
                 Link("DOE material study", TRANSFORMER)),
            card("Manufacturing", "Factories shape, assemble, and test materials so equipment can safely "
                 "handle high voltages. Factory labor is part of the purchase price.",
                 Link("Equipment examples", equipment)),
            card("Planning and permits", "Surveys, engineering, permits and land rights make a route feasible. "
                 "UGI reports work packages without individual prices for these tasks.", Link("UGI proposal", PJM)),
            card("Transportation and construction", "Trucks and cranes deliver equipment. Crews lay foundations, "
                 "set structures, string wires and test the system.", Link("Six construction packages", study)),
            card("Operations and maintenance", "Inspections, testing, and vegetation control help prevent faults. "
                 "The model uses DOE's national annual planning factor.", Link("DOE planning study", DOE)),
            card("Major repair and replacement", "A worn transformer or storm-damaged line can need major work. "
                 "The expanded bill uses an adjustable example allowance.", Link("Appendix A.4", appendix)),
            card("Retirement and recycling", "Crews remove equipment and restore land. Recoverable material can "
                 "offset some costs. Both amounts are adjustable examples.", Link("Appendix A.4", appendix)),
            classes="card-grid stage-grid",
        ),
    ], "stages")


@route
def equipment(state: State) -> Page:
    """Explain historical transformer and tower pricing in its source context."""
    return page(state, "How grid equipment is made", [
        card("Large power transformers", "Factories stack electrical steel for the core, wind coils, "
             "fit the assembly into a tank, and test it. DOE's 2014 report cites manufacturers' estimates "
             "of 57–67% raw material cost for large transformers sold in the US in 2008–2010. "
             "Neighborhood distribution transformers are a different equipment class.",
             Link("DOE transformer report, section 3.2", TRANSFORMER)),
        card("Steel transmission towers", "Factories cut and drill steel sections before coating them "
             "to resist corrosion. Field crews bolt sections together and place the tower on a foundation. "
             "MISO's 2024 guide separates material, installation and foundation estimates by structure type. "
             "Its table illustrates regional estimating practice, outside PJM.",
             Link("MISO 2024 guide, Table 2.2-2", MISO)),
        "Factory labor and materials are embedded in the utility's purchase price. Adding them again "
        "would count the same expense twice.",
        next_link("See the cost stages", stages),
    ], "equipment")


@route
def appendix(state: State) -> Page:
    """Display live equations plus methods for sensitivity and observed rates."""
    current = bill(state.snapshot())
    cap = money(CONSTRUCTION)
    return page(state, "Appendix A · How the estimates were calculated", [
        "C is construction in USD. n is the study period in years. p, m, d and s are percentage inputs "
        "for annual upkeep, major replacement, retirement and salvage. Current calculator inputs are used below.",
        card("A.1 · Published construction", f"C = (2 + 6 + 65 + 12 + 5 + 4) million USD = {cap}.",
             Link("UGI package estimates, slide 6", PJM)),
        card("A.2 · Annual routine upkeep",
             f"A = C × p / 100 = {cap} × {state.upkeep}% = {money(current.annual)} per year.",
             Link("DOE 2024 assumed annual factor, p. 32", DOE)),
        card("A.3 · Partial model",
             f"U = A × n = {money(current.annual)}/year × {state.years} years = {money(current.upkeep)}.",
             f"Partial = C + U = {cap} + {money(current.upkeep)} = {money(current.partial)}.",
             "This adds construction and routine upkeep in constant dollars without discounting."),
        card("A.4 · Optional one-time allowances",
             f"Replacement = C × m / 100 = {cap} × {state.replacement}% = {money(current.replacement)}.",
             f"Retirement = C × d / 100 = {cap} × {state.retirement}% = {money(current.retirement)}.",
             f"Salvage credit = C × s / 100 = {cap} × {state.salvage}% = {money(current.salvage)}.",
             f"Expanded = {money(current.partial)} + {money(current.replacement)} + {money(current.retirement)} "
             f"− {money(current.salvage)} = {money(current.expanded)}.",
             "These allowances illustrate the effect of chosen inputs. "
             "Timing and UGI-specific records are unavailable."),
        card("A.5 · Sensitivity",
             f"One extra year adds {money(current.annual)}. A one-percentage-point increase in annual upkeep adds "
             f"{money(CONSTRUCTION * state.years // 100)} over {state.years} years. A one-point increase in "
             f"replacement or retirement adds {money(CONSTRUCTION // 100)} once. "
             "Salvage reduces it by the same amount."),
        card("A.6 · Measuring an observed rate",
             "Match actual eligible annual transmission O&M to corresponding plant values for the same utilities "
             "and years. Define accounts, normalize dollars, and report sample size and selection criteria. "
             "Pooled rate = sum of eligible O&M / sum of matched plant values. "
             "This site uses DOE's planning assumption."),
        card("A.7 · Separate present-value method",
             "With real discount rate r and year t, each end-of-year expense Xₜ contributes Xₜ / (1 + r)ᵗ. "
             "PV = C + Σ Xₜ / (1 + r)ᵗ. Include upkeep and scheduled events once. Subtract salvage. "
             "A present-value result requires an explicit schedule and justified rate."),
        Link("Full sources and scope", sources),
        next_link("Return to the lifetime bill", lifetime),
    ], "appendix")


@route
def sources(state: State) -> Page:
    """List the original records and the scope of each claim."""
    return page(state, "Sources and methods", [
        "Project figures, national modeling assumptions and historical manufacturing evidence "
        "answer different questions.",
        *(card(title, scope, Link("Open original document", url)) for title, url, scope in SOURCES),
        "Missing project details remain unknown. The model adds six distinct work packages once, "
        "then applies only the declared upkeep and what-if inputs.",
        Link("Reproduce the math in Appendix A", appendix),
    ], "sources")


@route
def about(state: State) -> Page:
    """Show the author, project scope, and exact repository link."""
    return page(state, "About Public Transmission Cost Calculator", [
        "Salvador Sosa · University of Delaware · CISC 106",
        "Public Transmission Cost Calculator explains what PJM transmission infrastructure costs "
        "using a Pennsylvania case study.",
        Link("View source code on GitHub", REPOSITORY, target="_blank", rel="noopener noreferrer"),
        RawHTML('<a href="PLANNING.md">Read the project planning record</a>'),
        Div(Link("Sources and methods", sources), Link("Appendix A", appendix), classes="actions"),
    ], "about")


def run() -> None:
    """Configure assets and launch the native Drafter site."""
    set_website_title("Public Transmission Cost Calculator")
    set_site_information(
        author="Salvador Sosa",
        description="University of Delaware CISC 106 explorer of PJM transmission infrastructure costs.",
        sources=[PJM, DOE, TRANSFORMER, MISO, CT],
        planning=["PLANNING.md"],
        links=[REPOSITORY],
    )
    set_website_framed(False)
    hide_debug_information()
    add_website_css_file("style.css")
    add_website_file("grid.svg", "mark.svg", "transmission.webp", "models.py", "cost_math.py", "research_data.py")
    add_website_file("PLANNING.md")
    start_server(State())


if __name__ == "__main__":
    run()
