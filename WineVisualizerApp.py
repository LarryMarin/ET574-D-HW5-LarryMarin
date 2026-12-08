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

    def on_open(self, event):
        # 1. Ask the user to pick a file
        with wx.FileDialog(self, "Open Wine data file",
                           wildcard="Wine data (*.data;*.csv)|*.data;*.csv",
                           style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST) as dialog:
            if dialog.ShowModal() != wx.ID_OK:
                return  # user pressed Cancel
            path = dialog.GetPath()

        # 2. Load the data and plot it
        try:
            df = pd.read_csv(path, header=None)
            if df.shape[1] != 14:
                raise ValueError("Expected 14 columns (class + 13 features).")
            df.columns = COLUMNS

            plt.figure(figsize=(7.5, 5))
            # Draw one group of dots per cultivar (1, 2, 3)
            for cultivar, group in df.groupby("cultivar"):
                plt.scatter(group[FEATURE_X], group[FEATURE_Y],
                            label=f"Cultivar {cultivar}", alpha=0.85)
            plt.title("Wine: Alcohol vs Flavanoids")
            plt.xlabel("Alcohol")
            plt.ylabel("Flavanoids")
            plt.grid(True, linestyle="--", alpha=0.3)
            plt.legend(title="Cultivar")
            plt.tight_layout()
            plt.savefig("HW5.png")  # save before show() or the image can be blank
            plt.show()
        except Exception as e:
            wx.MessageBox(f"Could not load/plot file:\n{e}", "Error", wx.OK | wx.ICON_ERROR)


if __name__ == "__main__":
    app = wx.App(False)
    WineVisualizerApp()
    app.MainLoop()