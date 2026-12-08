# Spambase Dataset Visualizer (ET574 HW5)

## 1. Project Title and Description
A desktop application that loads the UCI **Spambase** dataset from a file and displays Matplotlib visualizations in pop-up windows. It helps explore which email features (certain words, exclamation marks, capital letters) separate spam from legitimate email, a common cybersecurity problem.

**Dataset:** Spambase (UCI Machine Learning Repository)

## 2. Features
- Click **Open Spambase Dataset...** to choose `spambase.data` in a file dialog (wxPython).
- The app loads the data with Pandas and shows a scatter plot in a pop-up window: exclamation mark frequency vs the word "free", colored by spam / not spam. The legend shows how many emails are in each group.
- The plot is also saved as `HW5.png`.
- Error handling: a wrong file format or wrong column count shows an error dialog instead of crashing.

## 3. Technologies Used
Python 3, wxPython (GUI), Pandas (loading the file), NumPy (counting emails per group), Matplotlib (plots).

## 4. Installation Instructions
```bash
git clone <your-repo-url>
cd <your-repo-folder>
python -m venv venv
venv\Scripts\activate        # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
```
wxPython must be run locally (not in GitHub Codespaces).

## 5. How to Run the Application
```bash
python main.py
```
1. Click **Open Spambase Dataset...** and select `spambase.data`.
2. A scatter plot pops up and is saved as `HW5.png`.

## 6. Dataset Information
- Link: https://archive.ics.uci.edu/dataset/94/spambase
- 4,601 emails, 57 numeric features, plus a label (1 = spam, 0 = not spam). About 39% of the emails are spam.
- Features include word frequencies (e.g. "free", "money"), character frequencies (e.g. "!" and "$"), and statistics about runs of capital letters.
- The file has no header row; the label is the last column. See `spambase.names` for the full feature list.

## Project Structure
```
HW5/
├── main.py
├── SpambaseVisualizerApp.py
├── spambase.data
├── spambase.names
├── spambase.DOCUMENTATION
├── requirements.txt
├── HW5.png
└── README.md
```
