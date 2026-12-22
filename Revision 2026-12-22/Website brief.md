# Website brief for the OES examples · 网站更新说明 (22 December 2026)

The paper and the websites must use the same numbers. This folder is the source: `data for 3D figures/S01.csv` to `S14.csv` and `S21.csv` to `S24.csv` (AME2026, recomputed from the mass table, diagonal uncertainties) and `text/supplement.py` (English and Chinese titles and remarks).

## State found on 22 December 2026
| Site | State |
|---|---|
| gezhuang0717.github.io | main at 93e06d2 (17:44 UTC); `static/oes/atlas.html` unchanged by that commit |
| igisol.github.io | main at f8dd09a (compared at 5abaf96), all `static/oes` files identical to the main site; differs only in `css/chart-workspace.css` and `data/daily.json` |
| traps.github.io | main at 0aa09b9 (compared at 9363d6e), all `static/oes` files identical; differs in site-specific js/css (calibration, country-card, decimal-controls, games, independent-panels, lab-calculators, physics, topic-navigation, trap-motion, trap2d, trap3d, workbenches) and `data/daily.json` |
| users.jyu.fi/~zgexy | `oes/atlas.html` and `CoN_PT/` open. The chart offers all OES filters, delta2n, Delta3 and dVpn with CSV export |
| JYU updater 49.24 (website_manual/tools) | pinned to commit f9319764, five commits behind main: 6718740f, 7d609075, 8c7bf3c9, 7db0c46a, 93e06d2 |

80Zr: the site data already use the AME2026 mass excess, -54355.860(1.490) keV. Use only this value. The 2021 value may appear only in the AME input-data list, with its AME flag F.

## Work, in this order
1. Decide whether the css/js differences on the IGISOL and Traps sites are intended (site-specific) or lag. Report them; do not overwrite site-specific files.
2. Add the 18 supplemental examples to `static/oes/atlas.html` as examples 7 to 24, from the CSV files here. Keep examples 1 to 6, their numbers and their URLs unchanged, because the paper cites that page: `atlas.html?fig=1..6&lang=en|zh&Z=..&view=walls|mesh|scatter|chains|columns`.
3. New examples use the same URL form (`fig=7` = S1 ... `fig=20` = S14, `fig=21` = S21 ... `fig=24` = S24), the same English and Chinese titles, a CSV button and a PNG button. The K and A-bar abscissa is N+1/2. S11 also shows AME2020, S12 subtracts LD9, S13 has Z on the abscissa.
4. Test: number of points per example equals `data for 3D figures/summary.csv`; the CSV export equals the source to 0.001 keV; both languages; a 390 px wide screen; no console errors. Run the repository's own checks (`tools/check_nuclear_studio_sync.py` and the preflight).
5. Open one pull request per site from a new branch. Do not push to main and do not merge. Zhuang decides.
6. Prepare the next JYU incremental updater pinned to the merged commit, with preview, apply, verify and rollback, and a short manual in English and Chinese. Zhuang runs it himself over VPN.
7. After the JYU site shows the new examples, tell Zhuang, so that the paper can cite `atlas.html?fig=7..24` in captions S1 to S14 and S21 to S24.

Rules: atlas.html stays self-contained, the `oes-six` link in `figures.html` stays, and no private repository name, manual or link appears on a public page.
