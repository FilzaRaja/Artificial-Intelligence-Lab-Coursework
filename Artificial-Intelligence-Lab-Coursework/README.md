# Artificial Intelligence Lab Coursework

A collection of eight practical reports from the **327110 – Artificial Intelligence Lab** course at the Institute of Space Technology (IST), Islamabad. The repository organizes the submitted lab work by practical number and topic.

## Labs included

| Lab | Topic | Main concepts |
|---|---|---|
| 01 | Python Programming | Functions, control flow, calculator operations, mathematical functions |
| 02 | Search Algorithms in AI | Introductory search-algorithm concepts (see report) |
| 03 | Agents in AI | Simple reflex, model-based, goal-based, utility-based and learning agents |
| 04 | A* Search Algorithm | Heuristic pathfinding on grid environments |
| 05 | Alpha-Beta Pruning | Minimax search optimization and pruning |
| 06 | Exploratory Data Analysis (EDA) | Iris dataset summary, distributions, correlation, species-wise statistics and multivariate visualization |
| 07 | Naive Bayes Algorithm | Gaussian Naive Bayes classification on the Iris dataset, pair plots, confusion matrix, noise robustness and split-ratio analysis |
| 11 | Introduction to Natural Language Processing | Text preprocessing, sentiment analysis, text analysis and visualization, POS tagging, named entity recognition and text classification |

## Repository structure

```text
Artificial-Intelligence-Lab-Coursework/
├── reports/
│   ├── Lab-01-Python-Programming.docx
│   ├── Lab-02-Search-Algorithms.docx
│   ├── Lab-03-Intelligent-Agents.docx
│   ├── Lab-04-A-Star-Search.docx
│   ├── Lab-05-Alpha-Beta-Pruning.docx
│   ├── Lab-06-Exploratory-Data-Analysis.docx
│   ├── Lab-07-Naive-Bayes-Algorithm.docx
│   └── Lab-11-Introduction-to-NLP.docx
├── Lab-01-Python-Programming/
├── Lab-02-Search-Algorithms/
├── Lab-03-Intelligent-Agents/
├── Lab-04-A-Star-Search/
├── Lab-05-Alpha-Beta-Pruning/
└── Lab-06-Exploratory-Data-Analysis/
```

## Source-code availability

Standalone Python files are included where matching source files were supplied: the calculator practical (Lab 01), A* grid pathfinding (Lab 04), alpha-beta pruning (Lab 05), all five EDA tasks (Lab 06), and the supplied calculator script (Lab 01). The Lab 02 and Lab 03 reports are included, but no corresponding standalone Python source files were supplied for those labs. Code examples and explanations present inside the reports remain in the reports.

## Technologies

- Python
- pandas
- NumPy
- Matplotlib
- Seaborn
- Python standard library modules (including `heapq`)

The EDA and Naive Bayes scripts retrieve the Iris dataset from the UCI Machine Learning Repository at runtime, so an internet connection is required to run them as currently written.

## Running the scripts

Use Python 3. Install the libraries required for the EDA tasks:

```bash
pip install pandas numpy matplotlib seaborn
```

Then run a script from its respective lab directory, for example:

```bash
python Lab-06-Exploratory-Data-Analysis/01_basic_dataset_summary.py
```

Some scripts prompt for user input. The EDA scripts download the Iris dataset from the URL embedded in the source.

## Notes

- These are academic laboratory exercises, not production-ready software.
- The eight original Word reports have been included with the student registration number redacted.
- The reports otherwise retain their original academic content and formatting as much as possible.
- No claim is made that every script has been independently tested or corrected.

### Additional Lab 07 and Lab 11 dependencies

Lab 07 uses scikit-learn for Gaussian Naive Bayes classification. Lab 11 uses NLP libraries including NLTK, TextBlob, VADER Sentiment, tabulate, spaCy, Matplotlib, and WordCloud. Install additional packages as needed for the specific code examples in the reports.
