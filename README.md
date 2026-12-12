# Typing Trainer

A typing trainer for the command line, written in Python. You type sentences from a text file, and the program measures your speed and accuracy and shows which letters you get wrong most often.

Final project in the course **Programming and Problem Solving with Python (DV1670)** at Blekinge Institute of Technology (BTH), autumn 2025.

![A training session on the easy level: the first sentence with one typo, and the summary at the end](docs/session.png)

## Features

- Three levels, easy, medium and hard, each with its own text file
- Feedback after every sentence: misspelled words, word accuracy and letter accuracy
- A summary after each session: total time, word and letter accuracy, and gross and net words per minute
- A speed category based on net words per minute, from Sloth to Peregrine falcon
- A count of how often each letter was typed wrong, with the most common first
- Results are saved with your name in `score.txt`, and the high score list is sorted by level and accuracy

## Run it

Python 3.10 or newer. No packages to install.

```bash
cd typing-trainer
python main.py
```

Start it from the project folder, because the program reads the text files from the folder it runs in.

## Files

| File | What it holds |
| --- | --- |
| `main.py` | The menu |
| `typing1.py` | Comparing your input with the text, accuracy, words per minute, categories and high scores |
| `easy.txt`, `medium.txt`, `hard.txt` | The sentences for each level |
| `score.txt` | Saved results |
| `docs/session.png` | Screenshot of a real session (typed input in green) |
