import wx
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# spambase.data has NO header row. Each row is one email:
# 57 numbers describing it, then a final label (1 = spam, 0 = not spam).
# We only name the features we use; the rest get generic names.
FEATURE_X = "char_freq_!"       # % of characters that are "!"
FEATURE_Y = "word_freq_free"    # % of words that are "free"
NUM_COLUMNS = 58                # 57 features + 1 label

# Column positions (0-based) in the file, taken from spambase.names
COLUMN_NAMES = [f"col_{i}" for i in range(NUM_COLUMNS)]
COLUMN_NAMES[15] = "word_freq_free"
COLUMN_NAMES[51] = "char_freq_!"
COLUMN_NAMES[57] = "is_spam"


class SpambaseVisualizerApp(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Spambase Dataset Visualizer", size=(820, 520))
        panel = wx.Panel(self)

        open_btn = wx.Button(panel, label="Open Spambase Dataset...")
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
        with wx.FileDialog(self, "Open Spambase data file",
                           wildcard="Spambase data (*.data;*.csv)|*.data;*.csv",
                           style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST) as dialog:
            if dialog.ShowModal() != wx.ID_OK:
                return  #user pressed Cancel
            path = dialog.GetPath()

        # 2.Load the data and plot it
        try:
            df = pd.read_csv(path, header=None)
            if df.shape[1] != NUM_COLUMNS:
                raise ValueError(f"Expected {NUM_COLUMNS} columns, found {df.shape[1]}.")
            df.columns = COLUMN_NAMES

            plt.figure(figsize=(7.5, 5))
            # Draw one group of dots for not-spam (0) and one for spam (1)
            for label, group in df.groupby("is_spam"):
                # NumPy counts how many emails are in this group (for the legend)
                count = np.sum(group["is_spam"].to_numpy() == label)
                name = "Spam" if label == 1 else "Not spam"
                plt.scatter(group[FEATURE_X], group[FEATURE_Y],
                            label=f"{name} ({count})", alpha=0.5, s=20)
            plt.title("Spambase: Exclamation Marks vs the Word 'free'")
            plt.xlabel("Exclamation mark frequency (%)")
            plt.ylabel("'free' frequency (%)")
            plt.grid(True, linestyle="--", alpha=0.3)
            plt.legend(title="Email type")
            plt.tight_layout()
            plt.savefig("HW5.png")
            plt.show()
        except Exception as e:
            wx.MessageBox(f"Could not load/plot file:\n{e}", "Error", wx.OK | wx.ICON_ERROR)


if __name__ == "__main__":
    app = wx.App(False)
    SpambaseVisualizerApp()
    app.MainLoop()