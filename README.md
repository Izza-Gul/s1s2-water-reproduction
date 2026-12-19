# S1S2-Water reproduction (CS877 Deliverable 3)
Small-scale reproduction of S1S2-Water (IEEE JSTARS 2024): EfficientNet-B0 U-Net, 6 Sentinel-2 bands.
Release tag: d3-final

## How to run
1. Open the notebook in Google Colab, choose a T4 GPU, run cells top to bottom.
2. The data is streamed from Zenodo (record 10.5281/zenodo.11278238) by the cells; no dataset is stored in this repo.
3. Cropped data and model files are saved to Google Drive (MyDrive/s1s2_crops, MyDrive/seed_runs).

## Which cell regenerates which table or figure
| Item | Source |
|---|---|
| Table I (setup differences) | written by hand from the paper and my code settings |
| Table II (main results) | cell "# CELL: SEEDS", final summary; log logs/05_seeds_summary.txt |
| Table III (cost) | same cell, "cost" lines |
| Table IV (scene 78 per seed) | raw files results/*.json (keys s78_prec, s78_rec, s78_iou) |
| Table V (OR-NDWI per seed) | results/*.json (s78_iou, s75_iou, s78_or_iou, s75_or_iou), averaged over the two scenes |
| Table VI and Fig. 3 (threshold) | logs/03_v3_test_thresholds.txt (earlier development model, diagnostic only) |
| Fig. 1, 2, 4 | cell "# CELL: FIGURES" |
| Numbers 0.836, 0.662, 0.738, 0.872, 0.926 in the text | logs/02, 03, 04 (early single runs, different settings) |

## Notes
- Seeds 4, 11, 23; 20 epochs max, early stopping patience 5.
- Test scenes: 78 and 75. Validation scene: 69. Training: 71, 76, 30, 49, 91, 67, 54, 84, 21.
- Not the authors' code: their repo only prepares data.
