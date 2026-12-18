
import json
from pathlib import Path

import pandas as pd

import os
#os.environ["MNP_BUNDLE"] = "../data/curated-2026-11-06"

#find bundle from environment variable
def bundle_dir():
    """The folder of the unpacked bundle, named by MNP_BUNDLE."""
    path = os.environ.get("MNP_BUNDLE")
    if not path:
        raise RuntimeError("set MNP_BUNDLE to the bundle folder")
    return Path(path)



BUNDLE = bundle_dir()     
assert (BUNDLE / "README.md").is_file()

TABLES_DIR = BUNDLE / "data" / "curated" / "tables"

TABLE_NAMES = ("sources", "samples", "measurements", "series", "series_members", "curves",
               "curve_points", "parameters", "issues", "issue_links", "alternatives", "changes")
STATUS_TABLES = ("measurements", "curves", "parameters")
### Readme functions:

#Loading
def load_tables(tables_dir):
    """All twelve tables as a dict of DataFrames. Only an empty cell is missing: flags stay the strings
    "yes", "no", "unknown", and strings such as "NA" or "None" stay as written."""
    tables_dir = Path(tables_dir)
    return {name: pd.read_csv(tables_dir / f"{name}.csv", keep_default_na=False, na_values=[""],
                              low_memory=False)
            for name in TABLE_NAMES}


t = load_tables(TABLES_DIR)
t["measurements"].shape

#check bundle
def check_manifest(t, tables_dir):
    """Rows per table and per review status, as loaded and as manifest.json records them."""
    manifest = json.loads((Path(tables_dir) / "manifest.json").read_text(encoding="utf-8"))
    rows = [(name, "all", len(t[name]), manifest["rows"][name]) for name in TABLE_NAMES]
    for name in STATUS_TABLES:
        loaded = t[name]["review_status"].value_counts()
        for status, n in manifest["review_status"][name].items():
            rows.append((name, status, int(loaded.get(status, 0)), n))
    out = pd.DataFrame(rows, columns=["table", "rows", "loaded", "manifest"])
    out["ok"] = out["loaded"] == out["manifest"]
    return out


check = check_manifest(t, TABLES_DIR)
assert check["ok"].all(), check[~check["ok"]]

#joining
def measurements_with_samples(t):
    """One row per measurement with the sample columns (core, sizes, Ms, K) joined in."""
    samples = t["samples"].drop(columns=["source_id"])
    return t["measurements"].merge(samples, on="sample_id", how="left", validate="many_to_one")


def curve_points_long(t, selected_only=True):
    """One row per digitized point, with its curve (quantity, units, normalization), its measurement
    and its sample. By default only the readings in use (curves.selected == "yes")."""
    curves = t["curves"]
    if selected_only:
        curves = curves[curves["selected"] == "yes"]
    curves = curves.drop(columns=["source_id", "review_status", "verified"])  # repeated in measurements
    points = t["curve_points"].rename(columns={"location": "point_location"})
    points = points.merge(curves, on="curve_id", how="inner", validate="many_to_one")
    return points.merge(measurements_with_samples(t), on="measurement_id", how="left",
                        validate="many_to_one")


meas = measurements_with_samples(t)          # 814 rows
points = curve_points_long(t)                # the points of the selected curves

#the ACS spectra in long form: frequency, quantity (chi_real or chi_imag), value, state
acs = points[(points["method"] == "ACS") & points["quantity"].isin(["chi_real", "chi_imag"])]
acs[["measurement_id", "quantity", "x_value", "y_value", "y_unc", "y_unit", "normalization", "state_label"]]

#flags
def split_list(cell):
    """A semicolon-separated list cell as a Python list; an empty cell gives []."""
    return [] if pd.isna(cell) or cell == "" else str(cell).split(";")

#Issues
def issues_of(t, table, row_ids):
    """The issues linked to the given rows of measurements, curves or parameters."""
    links = t["issue_links"]
    links = links[(links["table"] == table) & links["row_id"].isin(list(row_ids))]
    return links.merge(t["issues"], on="issue_id", how="left", validate="many_to_one")


issues_of(t, "measurements", meas["measurement_id"].head(1))[["issue_id", "issue_type", "confidence", "description"]]


#State_class mapping function of step 1
def get_state_class(meas):
    """
    Add the state_class column to meas. Determind by remapping State_label.
        free, viscous               -> mobile
        gel, immobilized, tethered  -> restricted
        in_cells, tissue            -> cellular
    Raises a value error for non-assignable state labels
    """
    mapping = {
        "free": "mobile",
        "viscous": "mobile",
        "gel": "restricted",
        "immobilized": "restricted",
        "tethered": "restricted",
        "in_cells": "cellular",
        "tissue": "cellular",
    }
    bad = meas.loc[~meas["state_label"].isin(mapping), "state_label"]
    if len(bad):
        missing = int(bad.isna().sum())
        found = sorted(bad.dropna().unique())
        raise ValueError(f"state_label outside the seven: {found}"
                     + (f" (plus {missing} missing)" if missing else ""))

    out = meas.copy()
    out["state_class"] = out["state_label"].map(mapping)
    return out