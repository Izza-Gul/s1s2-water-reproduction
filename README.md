# S1S2-Water reproduction (CS877, Deliverable 2)
Small-scale reproduction of "S1S2-Water" (IEEE JSTARS, 2024) on free Google Colab.

- Model: U-Net with EfficientNet-B0 encoder, 6 Sentinel-2 bands, loss 0.5*BCE + 0.5*Lovasz
- Data: 9 training scenes, validation scene 69, test scenes 78 and 75, streamed from Zenodo (10.5281/zenodo.11278238). Data is not included here.
- Results (average IoU on scenes 78 and 75): NDWI 0.911, my U-Net (6 bands) 0.872, U-Net + NDWI/MNDWI inputs 0.907, model OR NDWI 0.926. Paper: 0.965.
- Note: this is not the authors' code. Their repo only prepares data; training code was written from the paper.
- Notebook: s1s2_water_reproduction.ipynb. Logs: Evaluation Logs.pdf
