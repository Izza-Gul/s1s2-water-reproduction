# S1S2-Water reproduction (CS877 Deliverable 3)

Small-scale reproduction of the U-Net baseline of **S1S2-Water** (Wieland et al., IEEE JSTARS, vol. 17, 2024) on free Google Colab, with an NDWI baseline, three random seeds, and a test on five unseen scenes.
Release: **d3-final**. This is **not** the authors' code: their repository only prepares data, so the training code was written from the paper's description.

## Main findings
- With nine training scenes, a six-band U-Net does not beat an NDWI threshold: it ties on two scenes and is worse on the five-scene average.
- NDWI/MNDWI as extra input channels raise the five-scene average by 0.059 and reduce the seed spread, but one seed drives the gain (not significant).
- An output rule "model OR NDWI" gave +0.054 in one run and no gain over three seeds.

| Average IoU (threshold 0.5, mean ± std over seeds 4, 11, 23) | Scenes 78 and 75 | Five scenes |
|---|---|---|
| NDWI rule | 0.911 | 0.945 |
| U-Net, 6 bands | 0.910 ± 0.018 | 0.866 ± 0.097 |
| U-Net + NDWI/MNDWI inputs | 0.940 ± 0.007 | 0.925 ± 0.026 |
| Paper (best Sentinel-2) | 0.965 | |

## Repository contents
| Path | Contents |
|---|---|
| `s1s2_water_reproduction.ipynb` | all Colab cells that were run (data access, tiling, training, evaluation, figures) |
| `results/` | raw results: `6band_seed{4,11,23}.json`, `idx_seed{4,11,23}.json`, `extra_scenes_results.json` |
| `logs/` | text copies of the cell outputs behind every number (see below) |
| `figures/` | `fig_bars.png`, `fig_pr78.png`, `fig_threshold.png`, `fig_tiles.png` |
| `make_tables.py` | recomputes the report's tables from `results/` without a GPU |

## How to reproduce
: python make_tables.py prints the main, cost, per-seed and extra-scene tables.
1. Open the notebook in Google Colab and select a **T4 GPU**. Run the cells in order.
2. **The data is streamed from Zenodo** (record 10.5281/zenodo.11278238, v1.0.1) with the `remotezip` library, so the 165 GB dataset is not downloaded and not stored here. Cropped tiles and model files are saved to your Google Drive (`s1s2_crops`, `seed_runs`).
3. Zenodo returns HTTP 403 to requests without a browser-style `User-Agent` header, so the cells that download scenes send one.
4. To recompute the tables from the raw files:
```
pip install numpy
python make_tables.py
```

## Which cell or file regenerates which table and figure
| Item in the report | Source |
|---|---|
| Setup-differences table | written by hand from the paper and the notebook settings |
| Main results table (two scenes), cost table, per-seed tables for scene 78 and the OR rule | cell `# CELL: SEEDS`, log `logs/05_seeds_summary.txt`; recomputed by `make_tables.py` from `results/*_seed*.json` |
| Extra-scenes table (scenes 77, 80, 82; five-scene average) | cell `# CELL: EXTRA SCENES`, `results/extra_scenes_results.json`, `logs/06_extra_scenes.txt`; `make_tables.py` |
| Bar chart, precision-recall plot, tile figure | cell `# CELL: FIGURES` (saves `figures/*.png`) |
| Threshold table and figure | `logs/03_v3_test_thresholds.txt`: an earlier development model on full scenes, diagnostic only |
| Early single-run numbers quoted in the text (0.836, 0.662, 0.738, 0.872, 0.926) | `logs/02_*`, `logs/03_*`, `logs/04_*`: development runs with a different schedule |

## Setup used for the reported runs
- Data: 9 training scenes (71, 76, 30, 49, 91, 67, 54, 84, 21), validation scene 69, test scenes 78, 75, 77, 80, 82. Tiles are 256×256; test tiles are every third tile.
- Model: U-Net, EfficientNet-B0 encoder (6.25 M parameters), 6 Sentinel-2 bands (8 with NDWI/MNDWI), trained from scratch.
- Loss: 0.5 × BCE (water weighted 3×, my choice) + 0.5 × Lovász. AdamW, learning rate 3e-4, weight decay 1e-2, batch size 16, flips and rotations, maximum 20 epochs, early stopping after 5 epochs without improvement.
- Seeds 4, 11, 23. Hardware: free Colab T4.

## Limitations
Only 9 of 65 scenes are used for training and 5 scenes for testing, tiles are sampled, the slope input of the paper is not used, and three seeds give a rough spread. Early development runs used different settings, so they are not comparable with the seed runs.

## Credits
Dataset and paper: M. Wieland et al., "S1S2-Water: A global dataset for semantic segmentation of water bodies from Sentinel-1 and Sentinel-2 satellite images," IEEE JSTARS, vol. 17, pp. 1084-1099, 2024, doi: 10.1109/JSTARS.2023.3333969. Dataset: Zenodo, doi: 10.5281/zenodo.11278238.
