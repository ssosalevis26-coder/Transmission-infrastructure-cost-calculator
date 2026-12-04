# Public Transmission Cost Calculator

An educational Python and Drafter website by Salvador Sosa for University of Delaware CISC 106. Explore the cost of building and maintaining the transmission infrastructure that moves electricity.

- [GitHub source repository](https://github.com/ssosalevis26-coder/Transmission-infrastructure-cost-calculator)
- [Public website](https://ssosalevis26-coder.github.io/Transmission-infrastructure-cost-calculator/)

## Zoom demo recording

[Watch the Zoom demo (5:00)](https://udel.zoom.us/rec/share/phPkoTE04AEnL_9-GqcJ1KueaHkbNdiNK5YD1g80JO7p6UPQ7OQ-9B4OUsCecSMB.3AIqWG9I0MDI-CUj) · [Recording section](zoom-recording/README.md)

## Run locally

Use Python 3.12 or later. Run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python main.py
```

Open the address printed by Drafter. Start at **UGI study**, then open **Lifetime bill**. Use **Update the bill** to apply inputs. Save the current bill by name and open **Saved scenarios** to compare, reload, or remove a scenario.

## Project files

| File | Purpose |
| --- | --- |
| [main.py](main.py) | Native Drafter routes, calculator controls, navigation and site metadata |
| [models.py](models.py) | Typed State and saved scenario dataclasses |
| [cost_math.py](cost_math.py) | Dollar calculations and validation |
| [research_data.py](research_data.py) | Six published work packages and primary source records |
| [grid.svg](grid.svg), [style.css](style.css) | Original diagram and responsive theme |
| [test_main.py](test_main.py) | Route, calculation, validation and State tests |
| [PLANNING.md](PLANNING.md) | Prior design, route inventory and feedback implementation |
| [AI-DISCLOSURE.md](AI-DISCLOSURE.md), [VIDEO.md](VIDEO.md) | AI-use record and student demo guide |

## Research and methods

Homepage photograph by Michelle Ailport, Bureau of Land Management Arizona.
[Original and public-domain credit](https://commons.wikimedia.org/wiki/File:Transmission_line_on_Arizona_public_lands_(54580702749).jpg)

UGI Utilities' six work packages sum to **$94.00M** in its March 2026 construction planning estimate. The default **$150.40M** partial model applies DOE's 1.5% annual upkeep assumption over 40 years. The optional **$162.62M** example adds adjustable replacement and retirement allowances and subtracts a salvage credit. Appendix A shows the inputs, equations and updated results. Sources and Methods gives the scope and page references for each document. [PJM slide 6](https://www.pjm.com/-/media/DotCom/committees-groups/committees/teac/2026/20260310/20260310-item-04---ugi-supplemental-projects.pdf#page=6), [DOE chapter 2, p. 32](https://www.energy.gov/sites/default/files/2024-10/NationalTransmissionPlanningStudy-Chapter2.pdf#page=50)

## Verify and deploy

```sh
python -m unittest -v
python -m drafter main.py --compile --output-directory _site --production
python -m http.server 8000 --directory _site
```

The Pages workflow tests and compiles the app before uploading the Pages artifact. To publish after review, merge the approved code to the existing repo's main branch, choose **GitHub Actions** under **Settings → Pages**, then run **Test and deploy Drafter** from the Actions tab on main. Open the URL from the deployment summary and verify navigation, the original diagram, all form actions, responsive layout, and native `--about`. Add the verified public URL here. [Official Drafter Pages guide](https://drafter-edu.github.io/drafter/your-project/deploy/github-pages/)

The handoff worksheets and prototype remain in the private assignment materials. Review which records your instructor requires and what you authorize for public sharing before adding them to this repository.
