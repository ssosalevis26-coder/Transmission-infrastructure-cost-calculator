"""Published inputs and primary-source links for Public Transmission Cost Calculator."""

REPOSITORY = "https://github.com/ssosalevis26-coder/Transmission-infrastructure-cost-calculator"
PJM = (
    "https://www.pjm.com/-/media/DotCom/committees-groups/committees/teac/2026/20260310/"
    "20260310-item-04---ugi-supplemental-projects.pdf#page=6"
)
DOE = "https://www.energy.gov/sites/default/files/2024-10/NationalTransmissionPlanningStudy-Chapter2.pdf#page=50"
TRANSFORMER = "https://www.energy.gov/sites/prod/files/2014/04/f15/LPTStudyUpdate-040914.pdf#page=18"
MISO = (
    "https://cdn.misoenergy.org/20240501%20PSC%20Item%2004%20MISO%20Transmission%20Cost%20"
    "Estimation%20Guide%20for%20MTEP24632680.pdf#page=12"
)
CT = (
    "https://portal.ct.gov/-/media/csc/1_dockets-medialibrary/life_cycles-media/lifecycle/"
    "2022lifecycle/lifecycle2022finalmemoandreport_s.pdf"
)

# Each source row is one complete work package, in US dollars.
PACKAGES = (
    ("Mountain bus upgrade", 2_000_000, "Upgrade the equipment that joins circuits at Mountain."),
    ("Mountain–Hunlock line connection", 6_000_000, "Connect the line between Mountain and Hunlock."),
    ("Newport substation and associated connection", 65_000_000, "Build Newport and its bundled connection."),
    ("Newport–Hunlock line", 12_000_000, "Build a line linking Newport and Hunlock."),
    ("Susquehanna connection", 5_000_000, "Connect the project to the Susquehanna line."),
    ("Utility-owned ring bus", 4_000_000, "Arrange switches in a ring so a section can be isolated."),
)
CONSTRUCTION = sum(amount for _, amount, _ in PACKAGES)
SOURCES = (
    ("UGI Utilities · PJM TEAC, March 10, 2026", PJM,
     "Slides 5–6. Pennsylvania customer request and six planned construction packages."),
    ("US DOE · National Transmission Planning Study, 2024", DOE,
     "Chapter 2, printed p. 32 (PDF p. 50). National model assumption for annual fixed transmission upkeep."),
    ("US DOE · Large Power Transformers and the U.S. Electric Grid, 2014", TRANSFORMER,
     "Section 3.2, printed p. 11. Historical estimates from manufacturers on large transformer raw materials."),
    ("MISO · Transmission Cost Estimation Guide for MTEP24, 2024", MISO,
     "Table 2.2-2. Illustrative steel-tower material and installation categories in another grid region."),
    ("Connecticut Siting Council · Lifecycle study, 2022", CT,
     "Transmission lifecycle comparison. The 40-year study period is a modeling choice here."),
)
