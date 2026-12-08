import wx
from WineVisualizerApp import WineVisualizerApp

if __name__ == "__main__":
    app = wx.App(False)
    WineVisualizerApp()
    app.MainLoop()