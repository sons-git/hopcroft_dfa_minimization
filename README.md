# Visualization of the Table-Filling Algorithm for DFA Minimization

Detailed step-by-step visualization implemented in Python using [Manim Community Edition](https://www.manim.community/).

## **Algorithm Implementation**

This project implements the **Table-Filling Algorithm** for DFA minimization, following a comprehensive tutorial approach with:

- **Step 1**: Initial marking of final vs non-final state pairs
- **Step 2**: Iterative marking based on transition dependencies  
- **Step 3**: Extraction of equivalence classes from unmarked pairs

### **DFA Example**
The visualization uses this specific DFA:
- **States**: {A, B, C, D, E, F}
- **Alphabet**: {0, 1}
- **Accepting States**: {C, D, E}  
- **Result**: 3 equivalence classes: {A,B}, {C,D,E}, {F}

## **Setup and Run**

### **Prerequisites**
1. **Python 3.10–3.12** (Python 3.13 has limited Manim wheel support)
2. **System Dependencies** (Ubuntu/Debian):
   ```bash
   sudo apt-get install libcairo2-dev libpango1.0-dev ffmpeg
   ```

### **Installation**
```bash
# Clone the repository
git clone <repository-url>
cd hopcroft_dfa_minimization

# Install dependencies
pip install -r requirements.txt
```

### **Running the Animation**
```bash
# Full Table-Filling Algorithm animation (720p30)
manim dfa_minimize_scenes.py TableFillingVisualization -pqm

# Text-only algorithm validation
python algo_text_min_output.py
```

### **Demo Without Manim**
For a quick demonstration without installing Manim:
```bash
# Visual text-based demonstration
python -c "
import urllib.request
exec(urllib.request.urlopen('https://raw.githubusercontent.com/sons-git/hopcroft_dfa_minimization/main/demo_table_filling.py').read())
"
```

## **Input Format**

Enter your DFA into `data.txt` in this format:
```text
[symbols of alphabet]
[amount of terminate states]  
[index numbers of terminate states]
[total amount of states]
[transition table for dfa]
```

**Example**:
```text
a b
3
6 7 9  
10
1 3
5 5
1 5
4 7
5 3
5 2
2 9
8 8
4 9
5 6
```
> Note: `-1` means no transition for this character from this state

## **Repository Content**

- **`dfa_minimize_scenes.py`** - Complete Table-Filling Algorithm animation
- **`data.txt`** - DFA input file (contains example)
- **`algo_manim.py`** - Original Hopcroft algorithm visualization
- **`algo_text_min_output.py`** - Minimal text output
- **`algo_text_max_output.py`** - Detailed text output with steps
- **`requirements.txt`** - Python dependencies

## **Algorithm Features**

### **Visual Elements**
- ✅ Triangular state pair table with clear labeling
- ✅ Step-by-step explanations and reasoning
- ✅ Color-coded marking with dependency highlighting
- ✅ Clean scene transitions with proper cleanup
- ✅ Final equivalence class display with classifications

### **Technical Details**
- ✅ Non-LaTeX implementation (no MiKTeX dependency)
- ✅ Comprehensive algorithm validation
- ✅ Expected results: 6 → 3 state reduction
- ✅ Union-Find based equivalence class computation

## **Examples**
![Table-Filling Algorithm Animation](examples/table_filling_demo.gif)

*The animation shows the complete table-filling process from initial marking through final equivalence classes.*
