# Visualization of the Hopcroft algorithm

Visualization implemented on Python and [Manim Community Edition](https://www.manim.community/)

## **Setup and run**

To run this project, follow next steps:

1. Download project

1. Install dependencies

  - Python 3.10–3.12 recommended. Python 3.13 currently has limited package wheels; Manim may fail to install.
  - Install Manim Community and CLI deps:

```bash
pip install -r requirements.txt
```

1. Enter your DFA into `data.txt` in the next format

```text
[symbols of alphabet]
[amount of terminate states]
[index numbers of terminate states]
[total amount of states]
[transition table for dfa]
```
Below is an example of DFA with:

- alphabet: `o a x`
- three terminate states: `1 2 5`

```text
o a x
3
1 2 5
6
1 3 4
5 -1 2
-1 -1 2
5 3 4
5 3 4
-1 -1 2
```

> Note: `-1` means no transition for this character from this state

1. Open terminal and go to the directory with project

1. Run visualization (720p30)

```bash
manim algo_manim.py AlgoScene -pqm
```

If Manim isn't installed or you just want a quick check, use text-only versions:

```bash
python algo_text_min_output.py
python algo_text_max_output.py
```

## **Repository content**

- data.txt - file from which information about DFA is taken (contains example)
- algo_manim.py - script for manim visualization
- algo_text_min_output.py - script for minimal text visualization (only input DFA and minimized DFA will be displayed)
- algo_text_max_output.py - script for detailed text visualization (each step will be displayed)

## **Examples**
![Alt Text](examples/all_terminal_except_4.gif)
