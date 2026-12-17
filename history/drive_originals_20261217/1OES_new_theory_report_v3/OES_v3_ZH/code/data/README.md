# Input data and SHA-256 hashes (v3)

| File | Content | Source | SHA-256 |
|---|---|---|---|
| `data/ame2026/mass_1.mas26` | AME2026 atomic masses, unrounded (primary edition) | AMDC; supplied by the author | `475e2b8e092ccb12855a2e0f56e51bbc72af797aaa385f173ad5afb4ec0ebe45` |
| `data/ame2026/nubase_1.mas26` | NUBASE2026 (rounded); rounding test | AMDC; supplied by the author | `ba2a259fac030247542495f1c76b5c69f78e998e9a8ada517d66afb5f6a0ece5` |
| `data/ame2026/rct1_1.mas26` | AME2026 reaction and separation energies (1) | AMDC; supplied by the author | `666c5cb193a06f30b1de4af74daeaa4a9788b66245326f46d4355b9db54d5ea3` |
| `data/ame2026/rct2_1.mas26` | AME2026 reaction and separation energies (2) | AMDC; supplied by the author | `8cccee9f7a92b4f5755fc7b702188de3d0932d1015f9e5429748762d40da9c18` |
| `data/ame2026/massround.mas26` | AME2026 masses, rounded | AMDC; supplied by the author | `27b82af432350148a1c55361955f66c55c18cbdd5c67b5c47f7aea1f185a3651` |
| `data/raw/2020_nubase_4.mas20.txt` | NUBASE2020 = AME2020 ground states (rounded) | nucleardatapy 1.0.2 (PyPI) | `a05ad6e7a441233c1b60f9492a89710803cb99af2ebbc6828da252dc0a9ba2c3` |
| `data/raw/2016_nubase2016.txt` | NUBASE2016 = AME2016 ground states (rounded) | nucleardatapy 1.0.2 (PyPI) | `d810e646bc24c76e15e25c7a8c4f173a1927bb34aef4818edec261d2657c21f7` |
| `data/raw/2014-WS4-RIPL4.dat` | WS4 (Wang et al. 2014), without RBF correction | RIPL-4, github.com/IAEA-NDS/RIPL-4, commit 9fab0be, masses/mass-ws4.dat | `95f122e08bbe58244397404ed3796cd2630356146b4f5b03e1155b38be46f0d2` |
| `data/raw/2013-HFB27-RIPL4.dat` | HFB-27 (Goriely et al. 2013) | RIPL-4, masses/mass-hfb27.dat | `a263384708c67e00c696fc1c0ab68633903b61dfb81a65766be8ce179b9beebf` |
| `data/raw/2012-FRDM-RIPL4.dat` | FRDM-2012 (Moller et al. 2016) | RIPL-4, masses/mass-frdm12.dat | `585e4875bebad3d70babe11d441756c54985c1e4f498bfe726b0c44197a9594f` |
| `data/raw/2025-BSkG4.txt` | BSkG4 (Grams et al. 2025) | nucleardatapy 1.0.2, data/nuclei/masses/Theory/2025-BSkG4.txt | `0fbda69eb0887f337bfce41f866eae3df40f3c299d7468d8cbdfdf346b7c3b28` |

Older model tables used in v2 (WS3, HFB-26, FRDM-1995, BSkG3) remain in `data/raw/` for reproducing v2 but are no longer used; v3 uses the newest table of each family (`oes.data.THEORY_FILES`). The RIPL-4 readme files are in `data/raw/readme_ripl4/`.
