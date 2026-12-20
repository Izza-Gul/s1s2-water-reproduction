import os, json, glob, numpy as np
RES = "results" if os.path.isdir("results") else "/content/drive/MyDrive/seed_runs"
files = sorted(glob.glob(f"{RES}/*_seed*.json"))
print("folder:", RES, "| seed files found:", len(files))
assert len(files) == 6, "Expected 6 files (6band and idx, seeds 4, 11, 23). Mount Drive first, or copy the JSON files into results/."

runs = [json.load(open(f)) for f in files]
by = {(r["model"], r["seed"]): r for r in runs}
ms = lambda v: f"{np.mean(v):.3f} ± {np.std(v, ddof=1):.3f}"
for m in ["6band", "idx"]:
    R = [r for r in runs if r["model"] == m]
    avg = [(r["s78_iou"] + r["s75_iou"]) / 2 for r in R]
    avo = [(r["s78_or_iou"] + r["s75_or_iou"]) / 2 for r in R]
    print(m, "| s78", ms([r["s78_iou"] for r in R]), "| s75", ms([r["s75_iou"] for r in R]), "| average", ms(avg), "| +OR NDWI", ms(avo))
    print("  cost:", R[0]["params"], "params |", round(np.mean([r["s_per_epoch"] for r in R]), 1), "s/epoch |",
          round(np.mean([r["peak_gpu_gb"] for r in R]), 2), "GB |", round(np.mean([r["latency_ms_per_tile"] for r in R]), 1), "ms/tile")
    for r in sorted(R, key=lambda r: r["seed"]):
        gain = ((r["s78_or_iou"] + r["s75_or_iou"]) - (r["s78_iou"] + r["s75_iou"])) / 2
        print("  seed", r["seed"], "| s78 P/R/IoU", round(r["s78_prec"], 3), round(r["s78_rec"], 3), round(r["s78_iou"], 3), "| OR gain", round(gain, 3))

ex = json.load(open(f"{RES}/extra_scenes_results.json"))["iou"]
for S, d in ex.items():
    a = [d[str(("6band", s))] for s in (4, 11, 23)]; b = [d[str(("idx", s))] for s in (4, 11, 23)]
    print("scene", S, "| NDWI", round(d["ndwi"], 3), "| 6band", ms(a), "| idx", ms(b))
for m in ["6band", "idx"]:
    v = [(by[m, s]["s78_iou"] + by[m, s]["s75_iou"] + sum(ex[S][str((m, s))] for S in ex)) / 5 for s in (4, 11, 23)]
    print("five-scene average", m, ms(v))
print("five-scene NDWI", round((0.873 + 0.949 + sum(ex[S]["ndwi"] for S in ex)) / 5, 3), "(NDWI on scenes 78 and 75 is taken from logs/05)")
