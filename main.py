# main.py - entry point for the Spambase Dataset Visualizer
import wx
from SpambaseVisualizerApp import SpambaseVisualizerApp

if __name__ == "__main__":
    app = wx.App(False)
    SpambaseVisualizerApp()
    app.MainLoop()