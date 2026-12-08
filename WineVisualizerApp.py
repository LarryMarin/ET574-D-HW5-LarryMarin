import wx
import pandas as pd
import matplotlib.pyplot as plt

# The wine.data file has no header row, so I give the columns names myself.
COLUMNS = [
    "cultivar", "alcohol", "malic_acid", "ash", "alcalinity_of_ash", "magnesium",
    "total_phenols", "flavanoids", "nonflavanoid_phenols", "proanthocyanins",
    "color_intensity", "hue", "od280_od315", "proline",
]

FEATURE_X = "alcohol"
FEATURE_Y = "flavanoids"