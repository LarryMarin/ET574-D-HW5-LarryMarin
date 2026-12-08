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

class WineVisualizerApp(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Wine Dataset Visualizer", size=(820, 520))
        panel = wx.Panel(self)

        open_btn = wx.Button(panel, label="Open Wine Dataset...")
        open_btn.Bind(wx.EVT_BUTTON, self.on_open)

        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.AddStretchSpacer(1)
        sizer.Add(open_btn, 0, wx.ALIGN_CENTER | wx.ALL, 10)
        sizer.AddStretchSpacer(2)
        panel.SetSizer(sizer)

        self.Centre()
        self.Show()