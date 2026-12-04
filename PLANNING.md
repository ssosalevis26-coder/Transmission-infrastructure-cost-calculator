# Public Transmission Cost Calculator · CISC 106 planning record

## Earlier design

The original Grid Cost Planner screened solar and battery scenarios against a budget and stored comparisons. Its original plan and source code are available in the repository history. Public Transmission Cost Calculator preserves the form, results and saved-case interaction and applies them to different assumptions for the same documented transmission project.

## Current design

Start with a Pennsylvania case study and a short grid explainer. Explain how all six packages reconcile, then let visitors explore upkeep and optional future allowances. Keep the original construction estimate fixed while visitors change their model. Use one documented project so comparisons have a common evidence base.

| Route | Purpose and State effect |
| --- | --- |
| `index`, `grid`, `study` | Home, illustrated grid explainer, and six-package case |
| `lifetime`, `appendix` | Current modeled bill and its equations |
| `stages`, `equipment`, `sources`, `about` | Lifecycle, manufacturing, source catalog, and project info |
| `calculate` | Update years, upkeep, replacement, retirement, salvage and expanded checkbox after validation |
| `reset` | Restore those six inputs to defaults |
| `save_case` | Append a named Scenario to State.scenarios |
| `compare` | Loop over saved Scenario instances to compute and display their bills |
| `load_case` | Apply the selected Scenario's six settings |
| `remove_case` | Remove the selected Scenario from State.scenarios |

The app uses TextBox for rates, years and names, CheckBox for the optional expanded bill, and SelectBox for loading and removing saved scenarios. Conditions reject invalid model values, blank and duplicate names, and missing selections. The optional estimate appears only when the checkbox is applied.

## Feedback implementation

| Prior observation | Where to see the change |
| --- | --- |
| Visitor thought it calculated solar power costs | The homepage names transmission infrastructure. The grid page shows where solar enters the system with an original solar-panel illustration. |
| MW was unfamiliar | UGI study defines MW, kV and MVA beside the customer request. |
| Classroom assumptions and values were unclear | Lifetime bill identifies DOE and adjustable example values, explains each input and links to live substitutions. |
| Generation and storage acronyms confused the visitor | The cost model now covers the documented transmission case and routine upkeep. |
| Transmission and alternatives were hard to follow | How the grid works explains each step. Saved scenarios compares one case under different assumptions. |
| Some text was difficult to read | The redesigned theme uses off-white text on forest green and dark green ink on light panels. |
| Labeled navigation felt straightforward | Shared navigation uses direct, descriptive page names. |

These are implementation changes. After public release, verify the pages on a phone and use the actual deployed screens as before-and-after evidence for Part 4. No second user test or new rating has been recorded.
