import wx
from WineVisualizerApp_scatter_bar import WineScatterBarApp

if __name__ == "__main__":
    app = wx.App(False)
    WineScatterBarApp()
    app.MainLoop()