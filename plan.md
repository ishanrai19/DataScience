# 35-Day Python for Data Science & ML Roadmap

**Built for:** a C++/DSA-strong engineer who knows ML/DL concepts but lacks Python implementation fluency.
**Daily budget:** 6 hours. **Format per day:** Concept Study → Coding Exercises → Mini-Challenge → Review & Notes.
**Core philosophy:** you build everything at least once before you import it. Library functions are checked *against* your own implementation, not used as a shortcut around it.

---

## Day 0 — Setup (45–60 min, not part of the 6-hour days)

- Install Python 3.11+, set up a virtual environment (`venv` or `conda`), install `numpy pandas matplotlib seaborn scikit-learn jupyter torch scipy statsmodels xgboost fastapi`.
- Set up VS Code or JupyterLab. Create a single GitHub repo called `ds-ml-35-day` with subfolders `day01`…`day35`, `projects/`, `notes/`.
- Create `notes/cheatsheet.md` — you will append to this every single day. This file is your real deliverable across all 35 days; the code is the practice, the cheat sheet is the proof you internalized it.
- Decide your **capstone domain** now so Day 34–35 isn't a scramble (suggested: a TNBC/gene-expression style classification problem, since it overlaps your thesis work, but any Kaggle tabular/text dataset works fine).

---

## How "No-LLM Mode" works

Every day below tags specific exercises **No-LLM**. For those: no ChatGPT, Claude, Copilot, Gemini, or any AI autocomplete. You may use official docs, Stack Overflow, or your notes — the goal isn't memorization, it's forcing your brain (not an LLM) to do the translation from "I know the algorithm" to "I wrote the code." A consolidated list is in the **No-LLM Mode Index** near the end of this document.

---

## WEEK 1 — Python Fundamentals & Pythonic Programming

### Day 1 — Python Syntax Speed-Run for a C++ Brain
*No-LLM: entire day — this needs to become muscle memory, not autocomplete memory.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Indentation-based blocks, dynamic typing, mutability vs. C++ value/reference semantics, `int/float/str/bool/None`, f-strings, type casting |
| 1:00–4:00 | Coding Exercises | (1) Port 5 small C++ programs to Python: FizzBuzz, prime check, factorial, Fibonacci, palindrome check. (2) Prove mutable vs. immutable behavior with `list` vs `tuple` vs `str` via printed `id()` checks. (3) String drills: reverse a string, count vowels, check anagram — **without** built-in helpers first, then rewrite using Python string methods and compare line count |
| 4:00–5:00 | Mini-Challenge | CLI temperature converter that loops until the user types `exit`, with `try/except` for bad input |
| 5:00–6:00 | Review & Notes | Build a "C++ thing → Python equivalent" table in your cheat sheet (≥15 entries: `vector`→`list`, `&` reference semantics→object refs, etc.) |

**Deliverable:** `day01_basics.py` + cheat sheet section 1.

### Day 2 — Core Data Structures & Comprehensions
*No-LLM: sorting-from-scratch + comprehension conversion drills.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | List methods/slicing, tuple unpacking, dict methods, set ops, list/dict/set comprehensions, nested structures |
| 1:00–4:00 | Coding Exercises | (1) Implement your own `min`, `max`, `reverse`, bubble sort, insertion sort using only loops — no built-ins. (2) Redo with built-ins/slicing, compare line count. (3) Convert 10 given for-loops into one-line comprehensions. (4) Build a word-frequency counter with a plain dict (no `Counter` yet) |
| 4:00–5:00 | Mini-Challenge | Given a list of dicts representing patient records (`id, age, mutation`), write comprehensions to filter age>50, count mutations, get sorted unique mutations |
| 5:00–6:00 | Review & Notes | Cheat sheet: comprehension syntax patterns, common slicing tricks |

**Deliverable:** `day02_datastructures.py`.

### Day 3 — Functions & OOP
*No-LLM: Stack/Queue implementation + BankAccount exercise.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | `*args/**kwargs`, scope, classes, `__init__`, instance vs. class vars, inheritance, dunder methods (`__str__`, `__repr__`, `__eq__`, `__len__`), `@property`, `@staticmethod`/`@classmethod` |
| 1:00–4:00 | Coding Exercises | (1) Flexible logger function using `*args/**kwargs`. (2) `Vector2D` class with operator overloading (`__add__`, `__sub__`, `__eq__`, `__repr__`) — same idea as C++ operator overloading. (3) `Shape → Circle, Rectangle` hierarchy with polymorphic `area()`/`perimeter()`. (4) Stack and Queue classes from scratch with `__len__`/`__repr__` and type hints |
| 4:00–5:00 | Mini-Challenge | `BankAccount` class: private attributes (name-mangling), `deposit`/`withdraw`, custom `InsufficientFundsError` exception |
| 5:00–6:00 | Review & Notes | Cheat sheet: dunder method reference table, Python OOP vs C++ OOP differences |

**Deliverable:** `day03_oop.py`.

### Day 4 — Functional Programming, Iterators & Generators
*No-LLM: decorator + generator/iterator implementations.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | `lambda`, `map/filter/reduce`, generators (`yield`), iterator protocol (`__iter__`/`__next__`), closures, basic decorators |
| 1:00–4:00 | Coding Exercises | (1) Rewrite 5 of Day 2's comprehensions using `map/filter/lambda`. (2) Write `custom_range()` generator function with `yield`. (3) Build a custom iterable `FibonacciIterator` class. (4) Write a `@timer` decorator and a `@memoize` decorator from scratch (no `functools`) |
| 4:00–5:00 | Mini-Challenge | Lazy pipeline: a generator "producing" 10 million numbers → filter evens → square → sum, without ever materializing the full list |
| 5:00–6:00 | Review & Notes | Cheat sheet: decorator anatomy diagram, generator vs list-comprehension memory tradeoffs |

**Deliverable:** `day04_functional.py`.

### Day 5 — File I/O, Exceptions, Context Managers, Modules
*No-LLM: custom context manager implementation.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | File modes, `with` statement, exception hierarchy, custom exceptions, `try/except/else/finally`, packages, `__name__ == "__main__"` |
| 1:00–4:00 | Coding Exercises | (1) Hand-write a `name,score` log parser computing average score per name — no `csv` module first. (2) Redo with the `csv` module. (3) Custom context manager class (`__enter__`/`__exit__`) timing a code block and logging duration. (4) Split your Day 1–4 utilities into a `mytools/` package (`string_utils.py`, `struct_utils.py`, `__init__.py`) and import them |
| 4:00–5:00 | Mini-Challenge | "Experiment logger" context manager: wraps any code block, catches exceptions, logs them with a timestamp to `experiment_log.txt`, re-raises |
| 5:00–6:00 | Review & Notes | Cheat sheet: exception hierarchy diagram, context-manager pattern |

**Deliverable:** `day05_fileio.py` + `mytools/` package + `experiment_log.txt`.

### Day 6 — Pythonic Idioms & Standard Library
*No-LLM: BFS-on-graph implementation (test your DSA strength in Python idiom).*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | `collections` (`Counter`, `defaultdict`, `namedtuple`, `deque`), `itertools` (`chain`, `product`, `combinations`, `groupby`), `enumerate`/`zip`, unpacking, `typing` basics, EAFP vs LBYL |
| 1:00–4:00 | Coding Exercises | (1) Reimplement Day 2's word counter with `Counter` — one line. (2) Build a graph adjacency list with `defaultdict(list)` and run BFS. (3) Use `itertools.groupby` on sorted patient records grouped by mutation type. (4) Add type hints + docstrings to everything written this week |
| 4:00–5:00 | Mini-Challenge | Refactor one earlier messy script into "Pythonic" style: comprehensions/itertools instead of manual loops, type hints, docstrings |
| 5:00–6:00 | Review & Notes | Cheat sheet: "Pythonic idioms" page — `collections` cookbook |

**Deliverable:** `day06_pythonic.py` + one refactored earlier file.

### Day 7 — Weekly Project 1 + Checkpoint 1

| Time | Block | What to do |
|---|---|---|
| 0:00–4:00 | Weekly Project | Build a CLI **Lab Sample Tracker** (or library/inventory system): OOP classes, custom exceptions, JSON persistence, a logging decorator, comprehensions for search/filter, clean menu loop. Target 150–250 lines across multiple files |
| 4:00–4:45 | Checkpoint 1 (No-LLM, timed, no docs) | (1) Reverse a linked-list-like nested-tuple structure. (2) Explain and fix the mutable-default-argument bug. (3) Write a `@retry(n)` decorator. (4) Write a prime-number generator. (5) Explain `is` vs `==`, list vs tuple, shallow vs deep copy |
| 4:45–6:00 | Review | Grade yourself honestly against the pass criterion below; log gaps in notes |

**Pass criterion:** finish the checkpoint in under 45 min with ≤2 documentation lookups. If you fail this, repeat Day 1–6's weakest topic before moving on — don't skip ahead on a shaky foundation.

---

## WEEK 2 — NumPy & Pandas

### Day 8 — NumPy Fundamentals: Arrays & Vectorization
*No-LLM: pure-Python loop implementations (to feel why vectorization matters).*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | `ndarray`, shape/dtype, indexing/slicing, broadcasting rules, vectorized vs. loop performance |
| 1:00–4:00 | Coding Exercises | (1) Vector add, dot product, matrix multiply with pure nested-loop Python; time it. (2) Same with NumPy; compare runtime with `time.time()`/`%timeit`. (3) Normalize a matrix's rows/columns using only broadcasting (no loops). (4) Implement your own `argmax`/`argmin`/sort with boolean masks/loops, then compare to `np.argmax` etc. |
| 4:00–5:00 | Mini-Challenge | Simulate 1000 dice rolls with `np.random`, compute the frequency distribution, compare to theoretical probability |
| 5:00–6:00 | Review & Notes | Cheat sheet: broadcasting rules diagram, runtime comparison table |

**Deliverable:** `day08_numpy_basics.py`.

### Day 9 — NumPy Linear Algebra & Manual Math
*No-LLM: manual mean/variance/std/transpose/inverse implementations.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Transpose, determinant, inverse, `np.linalg`, reshaping/stacking, boolean/fancy indexing |
| 1:00–4:00 | Coding Exercises | (1) Hand-implement transpose and a 2×2 inverse formula; verify vs `np.linalg.inv`. (2) Hand-implement mean/variance/std; verify vs `np.mean/std/var`. (3) Hand-implement standardization `(x-mean)/std`; verify vs the one-liner. (4) Boolean-mask a gene-expression-style matrix: select rows where mean > threshold |
| 4:00–5:00 | Mini-Challenge | Implement a Euclidean distance matrix between two point sets using only broadcasting — no loops (this is the core of KNN) |
| 5:00–6:00 | Review & Notes | Cheat sheet: linear algebra formulas you just coded, with their NumPy equivalents side by side |

**Deliverable:** `day09_numpy_linalg.py`.

### Day 10 — Pandas Fundamentals: Series & DataFrame
*No-LLM: optional — try `.describe()` reimplementation unaided first.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | `Series` vs `DataFrame`, index, construction from dict/list/csv, `.loc`/`.iloc`, `.info()`/`.describe()` |
| 1:00–4:00 | Coding Exercises | (1) Load a real CSV (Titanic, or a breast-cancer/gene-expression dataset) into a `DataFrame`. (2) 10 `.loc`/`.iloc` selection tasks. (3) Reimplement `.describe()` for one column manually with NumPy. (4) Rename, drop, add columns; reset/set index |
| 4:00–5:00 | Mini-Challenge | Answer 10 analytical questions purely with pandas one-liners — no loops (e.g. "average age by survival status") |
| 5:00–6:00 | Review & Notes | Switch to Jupyter notebooks from here on for EDA work. Cheat sheet: `.loc` vs `.iloc` cookbook |

**Deliverable:** `day10_pandas_basics.ipynb` + dataset in `/data`.

### Day 11 — Pandas Manipulation: GroupBy, Merge, Apply
*No-LLM: try the "max-per-group" challenge unaided first.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | `groupby`+agg, `merge` types (inner/outer/left/right), `concat`, `apply`/`applymap`, `pivot_table` |
| 1:00–4:00 | Coding Exercises | (1) 8 `groupby`+agg questions including a custom `apply`-based aggregation. (2) Build two related DataFrames (patients & treatments); practice all 4 merge types and explain row-count differences. (3) Use `apply()` to engineer 3 new row-wise columns. (4) Build a pivot table across two categorical dimensions |
| 4:00–5:00 | Mini-Challenge | Recreate the SQL pattern "for each group, get the row with max value of column X" using `groupby` + `idxmax` |
| 5:00–6:00 | Review & Notes | Cheat sheet: merge-type Venn diagram, groupby cookbook |

**Deliverable:** `day11_pandas_manipulation.ipynb`.

### Day 12 — Pandas Advanced: Missing Data, Time Series, MultiIndex

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | `isna`/`fillna`/`dropna` strategies, interpolation, datetime parsing, resampling, rolling windows, `MultiIndex` |
| 1:00–4:00 | Coding Exercises | (1) Inject artificial missing values; compare mean/median/forward-fill imputation effects on summary stats. (2) Parse a date column, set as index, resample weekly/monthly. (3) Compute rolling 7-day mean and std. (4) Build a `MultiIndex` (gene × sample) DataFrame; practice `.xs()` |
| 4:00–5:00 | Mini-Challenge | Generate a synthetic time series and detect a trend using rolling stats |
| 5:00–6:00 | Review & Notes | Cheat sheet: missing-data decision tree, resampling aliases |

**Deliverable:** `day12_pandas_advanced.ipynb`.

### Day 13 — Data Cleaning Deep-Dive
*No-LLM: IQR/Z-score outlier detection from scratch.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | IQR & Z-score outlier detection, duplicates, dtype pitfalls, `.str` accessor + regex basics |
| 1:00–4:00 | Coding Exercises | (1) Hand-implement IQR-based and Z-score-based outlier detection (formulas, no library shortcut). (2) Clean a deliberately messy dataset (mixed types, whitespace, inconsistent categories, duplicates). (3) Standardize a messy text column with `.str` + regex. (4) Write a reusable `clean_dataframe(df)` function |
| 4:00–5:00 | Mini-Challenge | Take any public messy dataset and produce a before/after cleaning report explaining every step |
| 5:00–6:00 | Review & Notes | Cheat sheet: outlier-detection formulas, regex quick reference |

**Deliverable:** `day13_data_cleaning.ipynb` + `clean_dataframe.py`.

### Day 14 — Weekly Project 2 + Checkpoint 2

| Time | Block | What to do |
|---|---|---|
| 0:00–4:00 | Weekly Project | Full independent EDA on a real dataset (suggest a breast-cancer/gene-expression dataset given your thesis background, or any Kaggle dataset): load → clean → explore → summarize → write a markdown EDA report with key insights |
| 4:00–4:45 | Checkpoint 2 (No-LLM, timed) | (1) Groupby A, mean of B, sort desc, top 3 — from memory. (2) Explain merge vs join vs concat with an example. (3) Implement Z-score outlier detection from memory. (4) Normalize a matrix along `axis=0` without loops. (5) Debug a given broken pandas snippet (a `SettingWithCopyWarning`-style bug) |
| 4:45–6:00 | Review | Score yourself; note any topic needing a redo |

**Pass criterion:** complete the checkpoint with ≤2 doc lookups.

---

## WEEK 3 — Visualization, Statistics & ML Foundations From Scratch

### Day 15 — Matplotlib Fundamentals

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Figure/axes anatomy, line/bar/scatter/hist/box plots, subplots, labels/legends/styles |
| 1:00–4:00 | Coding Exercises | (1) Recreate 6 chart types from one dataset. (2) Build a 2×2 subplot dashboard, 4 different views of the data. (3) Fully customize one plot: title, labels, legend, annotations, gridlines, custom palette |
| 4:00–5:00 | Mini-Challenge | Side-by-side "before vs after outlier removal" histogram comparison |
| 5:00–6:00 | Review & Notes | Cheat sheet: matplotlib boilerplate snippets you'll reuse constantly |

**Deliverable:** `day15_matplotlib.ipynb` with 8+ saved PNGs.

### Day 16 — Seaborn & EDA Storytelling

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | `relplot`/`catplot`/`pairplot`/`heatmap`/violin/box, when to use which chart |
| 1:00–4:00 | Coding Exercises | (1) Correlation heatmap; interpret top 3 correlations in writing. (2) Pairplot colored by a categorical target; write 3 observations. (3) Compare group distributions via violin/box plots; identify the most class-separating feature |
| 4:00–5:00 | Mini-Challenge | Produce a 1-page visual EDA summary (4–6 charts + captions) written for a non-technical stakeholder |
| 5:00–6:00 | Review & Notes | Cheat sheet: chart-selection decision framework |

**Deliverable:** `day16_seaborn_eda.ipynb` + `eda_summary.md`.

### Day 17 — Statistics I: Descriptive Stats & Probability
*No-LLM: mean/variance/std/skewness from scratch.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Mean/median/mode/variance/std/skewness/kurtosis, normal/binomial/Poisson distributions, CLT intuition |
| 1:00–4:00 | Coding Exercises | (1) Hand-implement mean/variance/std/skewness; verify vs `scipy.stats`. (2) Simulate the CLT: repeatedly sample means from a non-normal distribution, plot the resulting distribution. (3) Simulate the Monty Hall problem; verify against theory |
| 4:00–5:00 | Mini-Challenge | Fit a normal distribution to a real column; overlay histogram + PDF curve |
| 5:00–6:00 | Review & Notes | Cheat sheet: distribution formulas + when each applies |

**Deliverable:** `day17_stats_basics.ipynb`.

### Day 18 — Statistics II: Inference & Hypothesis Testing
*No-LLM: manual t-test and confidence-interval implementations.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Null/alternative hypotheses, p-values, t-test, chi-square test, confidence intervals, correlation ≠ causation, p-hacking |
| 1:00–4:00 | Coding Exercises | (1) Hand-implement a one-sample t-test; verify vs `scipy.stats.ttest_1samp`. (2) Two-sample t-test between two groups in your data; interpret the p-value in plain English. (3) Chi-square test of independence between two categoricals. (4) Hand-compute a 95% CI for a mean; verify vs `statsmodels`/`scipy` |
| 4:00–5:00 | Mini-Challenge | Take a claim from Day 16's EDA and statistically test it — write a short hypothesis-test report with conclusion and caveats |
| 5:00–6:00 | Review & Notes | Cheat sheet: which test for which data type/question |

**Deliverable:** `day18_hypothesis_testing.ipynb`.

### Day 19 — Linear Regression From Scratch + Gradient Descent
*No-LLM: the entire from-scratch implementation — this is a core deliverable.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Cost function (MSE), batch gradient descent, normal equation, learning-rate intuition, convergence |
| 1:00–4:00 | Coding Exercises | (1) From-scratch gradient descent for 1D linear regression with NumPy only: init weights, predict, compute gradients, update, loop to convergence, plot the loss curve. (2) Extend to multiple features in vectorized matrix form. (3) Implement the closed-form normal equation; compare coefficients to your gradient-descent result. (4) Fit `sklearn.LinearRegression` on the same data; coefficients should match closely |
| 4:00–5:00 | Mini-Challenge | Try too-high/too-low learning rates; plot loss curves to see divergence vs. slow convergence |
| 5:00–6:00 | Review & Notes | Cheat sheet: gradient descent update rule, derivation notes |

**Deliverable:** `day19_linear_regression_scratch.ipynb`.

### Day 20 — Logistic Regression From Scratch + scikit-learn Intro
*No-LLM: the from-scratch implementation and manual metric calculations.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Sigmoid, binary cross-entropy, gradient descent for logistic regression, decision boundary, sklearn's `fit/predict/score` API |
| 1:00–4:00 | Coding Exercises | (1) From-scratch logistic regression: sigmoid, cost, gradient descent, thresholded predict — on a binary dataset. (2) Plot the decision boundary for a 2-feature toy dataset. (3) Hand-compute accuracy/precision/recall/F1 from confusion-matrix counts; verify vs `sklearn.metrics`. (4) Refit with `sklearn.LogisticRegression`; compare coefficients |
| 4:00–5:00 | Mini-Challenge | Extend to one-vs-rest multi-class logistic regression on a 3-class toy dataset |
| 5:00–6:00 | Review & Notes | Cheat sheet: classification metric formulas |

**Deliverable:** `day20_logistic_regression_scratch.ipynb`.

### Day 21 — Weekly Project 3 + Checkpoint 3

| Time | Block | What to do |
|---|---|---|
| 0:00–4:00 | Weekly Project | "EDA + From-Scratch Modeling": pick a real binary classification dataset (e.g. breast-cancer diagnostic), do full EDA + stats, implement linear/logistic regression from scratch, compare to sklearn baseline, write up findings |
| 4:00–5:00 | Checkpoint 3 (No-LLM, timed) | (1) Derive and implement the logistic-regression gradient-descent update from memory. (2) Explain bias-variance tradeoff with an example. (3) Hand-compute precision/recall/F1 from given confusion-matrix numbers. (4) Explain why we standardize features before gradient descent. (5) Implement k-fold split indices from scratch (no sklearn) |
| 5:00–6:00 | Review | Score yourself against the pass criterion |

**Pass criterion:** derive the gradient-descent update without notes, and explain it clearly enough that you could teach it to a peer.

---

## WEEK 4 — ML with scikit-learn, Feature Engineering, Evaluation & Intro PyTorch

### Day 22 — scikit-learn Pipelines & Preprocessing

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | `Pipeline`/`ColumnTransformer`, `StandardScaler`/`MinMaxScaler`, `OneHotEncoder`, stratified splits, `cross_val_score`, `GridSearchCV` |
| 1:00–4:00 | Coding Exercises | (1) Build a full `Pipeline` (preprocessing + model) on a mixed numeric/categorical dataset. (2) Use `ColumnTransformer` for column-type-specific preprocessing. (3) Run 5-fold CV; report mean ± std accuracy. (4) Run `GridSearchCV`; interpret `best_params_` |
| 4:00–5:00 | Mini-Challenge | Wrap your Day 13 `clean_dataframe` logic into a custom sklearn-compatible `Transformer` (`fit`/`transform`) |
| 5:00–6:00 | Review & Notes | Cheat sheet: pipeline boilerplate |

**Deliverable:** `day22_sklearn_pipelines.ipynb`.

### Day 23 — Feature Engineering
*No-LLM: from-scratch PCA.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Encoding strategies, scaling vs normalization, polynomial/interaction features, binning, target encoding, feature selection (variance threshold, correlation filtering, RFE, mutual information) |
| 1:00–4:00 | Coding Exercises | (1) Engineer 5 new features with a stated hypothesis each. (2) Hand-implement target encoding (mean target per category); discuss leakage risk. (3) Compare correlation-filter vs. RFE feature selection. (4) Implement PCA from scratch via eigen-decomposition of the covariance matrix; compare to `sklearn.PCA` |
| 4:00–5:00 | Mini-Challenge | Improve a baseline model's CV score through feature engineering alone (no model change); document the before/after score |
| 5:00–6:00 | Review & Notes | Cheat sheet: feature engineering checklist |

**Deliverable:** `day23_feature_engineering.ipynb`.

### Day 24 — Tree-Based Models
*No-LLM: manual Gini split-finding.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Gini/entropy splitting, overfitting in trees, bagging (random forest), boosting intuition (XGBoost), feature importance |
| 1:00–4:00 | Coding Exercises | (1) Hand-implement a single-level Gini-based split finder. (2) Train `DecisionTreeClassifier`, `RandomForestClassifier`, and `XGBoost` on the same data; compare CV accuracy. (3) Extract and compare feature importances across all three. (4) Tune random forest hyperparameters via `GridSearchCV` |
| 4:00–5:00 | Mini-Challenge | `plot_tree` a single tree; manually trace 3 predictions by hand and confirm against model output |
| 5:00–6:00 | Review & Notes | Cheat sheet: when to use tree vs. linear vs. boosting models |

**Deliverable:** `day24_tree_models.ipynb`.

### Day 25 — Model Evaluation Deep-Dive
*No-LLM: from-scratch ROC/AUC and RMSE/R².*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Confusion matrix, ROC/AUC, precision-recall curve, class imbalance (SMOTE/class weights), MAE/RMSE/R², learning curves |
| 1:00–4:00 | Coding Exercises | (1) Hand-implement ROC curve computation (TPR/FPR across thresholds); compare to `sklearn.roc_curve`. (2) Hand-implement RMSE and R² for a regression model. (3) Handle class imbalance with `class_weight`/SMOTE; compare metrics before/after. (4) Plot learning curves to diagnose bias/variance |
| 4:00–5:00 | Mini-Challenge | Given two models with similar accuracy but different ROC curves, decide which is "better" for a high-recall use case (e.g. disease screening) and justify it in writing |
| 5:00–6:00 | Review & Notes | Cheat sheet: metric selection guide by problem type |

**Deliverable:** `day25_model_evaluation.ipynb`.

### Day 26 — Intro to PyTorch: Tensors & Autograd
*No-LLM: manual gradient descent using raw PyTorch tensors.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Tensor ops (NumPy parallels), CPU/GPU device handling, `requires_grad`, `.backward()`, computational graph intuition |
| 1:00–4:00 | Coding Exercises | (1) Recreate 5 of your Day 8–9 NumPy exercises using `torch` tensors. (2) Compute gradients of `y = x² + 3x` by hand on paper, then verify with `.backward()`. (3) Implement linear regression's forward pass + loss with `requires_grad=True` tensors, manually call `.backward()` and update weights — **no optimizer object** |
| 4:00–5:00 | Mini-Challenge | Build a tiny manual computational graph (linear → ReLU → linear) using only tensor ops; verify gradients flow correctly via `.grad` |
| 5:00–6:00 | Review & Notes | Cheat sheet: NumPy ↔ PyTorch tensor API mapping |

**Deliverable:** `day26_pytorch_tensors.ipynb`.

### Day 27 — Neural Networks From Scratch, Then PyTorch `nn.Module`
*No-LLM: the entire NumPy forward+backward implementation — the single most important exercise in this roadmap.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Forward pass, backprop (chain rule), sigmoid/ReLU/softmax, MSE/cross-entropy, `nn.Module`/`nn.Linear`, optimizers, `zero_grad`/`backward`/`step` |
| 1:00–4:30 | Coding Exercises | (1) Hand-derive and implement a 2-layer NN's forward **and** backward pass in pure NumPy (manual chain-rule derivatives per layer) on a toy binary classification dataset. Train it with your own gradient descent loop; plot the loss curve and confirm it converges. (2) Reimplement the *exact same* network with `torch.nn.Module` + an optimizer + `loss.backward()`; confirm similar convergence |
| 4:30–5:15 | Mini-Challenge | Deliberately omit `optimizer.zero_grad()` in your PyTorch loop, observe the broken gradients, and write down why this happens |
| 5:15–6:00 | Review & Notes | Cheat sheet: backprop derivation, side-by-side NumPy vs PyTorch training-loop comparison |

**Deliverable:** `day27_nn_from_scratch.ipynb` (NumPy) + `day27_nn_pytorch.ipynb` (PyTorch).

### Day 28 — Weekly Project 4 + Checkpoint 4

| Time | Block | What to do |
|---|---|---|
| 0:00–4:00 | Weekly Project | Kaggle-style end-to-end project: EDA → cleaning → feature engineering → train linear baseline + tree model + small NN → proper evaluation → written model-comparison report with a justified winner |
| 4:00–5:00 | Checkpoint 4 (No-LLM, timed) | (1) Derive backprop gradients for a single-layer sigmoid+MSE network from memory. (2) Explain SGD vs. mini-batch vs. batch gradient descent. (3) Write a PyTorch training-loop skeleton from memory (forward/loss/backward/step/zero_grad) for a given model. (4) Explain regularization/dropout/early stopping and when each applies. (5) Given an ROC curve, pick the best threshold for a stated cost tradeoff |
| 5:00–6:00 | Review | Score yourself against the pass criterion |

**Pass criterion:** write a correct training-loop skeleton entirely from memory in under 10 minutes.

---

## WEEK 5 — Deep Learning, NLP & End-to-End Capstone

### Day 29 — PyTorch Training Loops, Datasets & DataLoaders
*No-LLM: the full training loop must be written unaided.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Custom `Dataset` (`__len__`/`__getitem__`), `DataLoader` batching/shuffling, `model.train()`/`model.eval()`, `state_dict` save/load |
| 1:00–4:00 | Coding Exercises | (1) Wrap your Day 28 tabular data in a custom `Dataset`; load via `DataLoader`. (2) Write the complete training loop from scratch: epoch loop → batch loop → forward → loss → backward → step → zero_grad → running-loss tracking. (3) Add a validation loop (`eval()`, `no_grad()`); plot train/val loss curves. (4) Save/reload `state_dict`; verify identical predictions |
| 4:00–5:00 | Mini-Challenge | Implement early stopping yourself (stop if val loss doesn't improve for N epochs) — no library helper |
| 5:00–6:00 | Review & Notes | Cheat sheet: canonical PyTorch training-loop template, written from memory |

**Deliverable:** `day29_training_loop.ipynb` + saved checkpoint file.

### Day 30 — CNNs & Image Classification
*No-LLM: manual 2D convolution implementation.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Convolution intuition, `Conv2d`/`MaxPool2d`/`Flatten`, basic CNN architecture, image transforms |
| 1:00–4:00 | Coding Exercises | (1) Hand-implement a 2D convolution (slide a kernel, dot products) on a small NumPy matrix. (2) Build a small CNN (2–3 conv layers + pooling + FC) for MNIST or a CIFAR-10 subset. (3) Train it reusing your Day 29 loop structure (don't rewrite — prove you internalized it). (4) Visualize a few correct/incorrect predictions |
| 4:00–5:00 | Mini-Challenge | Mini ablation: change one architecture choice (extra layer, kernel size, dropout), document the effect on val accuracy |
| 5:00–6:00 | Review & Notes | Cheat sheet: CNN layer-shape arithmetic |

**Deliverable:** `day30_cnn_image_classification.ipynb`.

### Day 31 — NLP Fundamentals: Preprocessing & Embeddings
*No-LLM: manual bag-of-words and TF-IDF implementations.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Tokenization, stopwords, stemming/lemmatization, bag-of-words, TF-IDF, word-embedding intuition, `nn.Embedding` |
| 1:00–4:00 | Coding Exercises | (1) Hand-implement a tokenizer + bag-of-words vectorizer; verify vs `CountVectorizer`. (2) Hand-implement TF-IDF formulas; verify vs `TfidfVectorizer`. (3) Load pretrained GloVe vectors; find nearest neighbors for a few query words. (4) Build an `nn.Embedding` layer and inspect token→vector mapping |
| 4:00–5:00 | Mini-Challenge | Train a TF-IDF + logistic regression text classifier (spam/sentiment) end-to-end; report accuracy/F1 |
| 5:00–6:00 | Review & Notes | Cheat sheet: text-preprocessing pipeline steps |

**Deliverable:** `day31_nlp_fundamentals.ipynb`.

### Day 32 — NLP with PyTorch: RNN/LSTM Text Classifier
*No-LLM: manual single RNN-cell forward pass.*

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | Sequence modeling, RNN/LSTM cell mechanics, padding, many-to-one classification |
| 1:00–4:00 | Coding Exercises | (1) Hand-implement a single RNN cell's recurrence (`h_t = tanh(W_x x_t + W_h h_{t-1} + b)`) on a toy sequence with NumPy. (2) Build an `Embedding → LSTM → Linear` classifier in PyTorch for Day 31's text task. (3) Handle variable-length sequences (padding + masking, or `pack_padded_sequence` if time allows). (4) Train with your Day 29 loop; compare to the Day 31 TF-IDF baseline |
| 4:00–5:00 | Mini-Challenge | Compare frozen vs. fine-tuned embeddings; note the accuracy difference |
| 5:00–6:00 | Review & Notes | Cheat sheet: RNN/LSTM gate diagram |

**Deliverable:** `day32_lstm_text_classifier.ipynb`.

### Day 33 — End-to-End Pipeline + Lightweight Deployment

| Time | Block | What to do |
|---|---|---|
| 0:00–1:00 | Concept Study | `src/` project layout, config management, reproducibility (seeds), minimal model-serving with FastAPI |
| 1:00–4:00 | Coding Exercises | (1) Refactor an earlier project into modules: data loading, preprocessing, training, evaluation, inference, with a single `run.py` entry point. (2) Move hyperparameters into a YAML/dict config instead of hardcoding. (3) Build a minimal FastAPI endpoint serving predictions from your trained model; test with a sample request |
| 4:00–5:00 | Mini-Challenge | Write a `requirements.txt` and a basic `Dockerfile`, understanding the structure even if you don't fully test the container |
| 5:00–6:00 | Review & Notes | Write a clean `README.md` explaining how to run the pipeline end-to-end |

**Deliverable:** runnable project folder + working FastAPI endpoint + README.

### Day 34 — Capstone Build Day

| Time | Block | What to do |
|---|---|---|
| 0:00–6:00 | Capstone | Build the full pipeline for your chosen capstone (suggested: a gene-expression/TNBC-style classification task, leveraging your thesis domain knowledge, or any dataset you're genuinely curious about): EDA → feature engineering → classical ML baseline → small neural net → proper evaluation → optional NLP component → FastAPI serving → repo structure → README. Aim for ~80% completion today |

**Deliverable:** capstone repo at ~80% completion.

### Day 35 — Capstone Completion + Final Checkpoint + Interview Prep Review

| Time | Block | What to do |
|---|---|---|
| 0:00–3:00 | Capstone Polish | Finish the pipeline, add docstrings/type hints, write a results report (markdown) with key findings, push to GitHub with a clean README — this becomes a portfolio piece |
| 3:00–4:30 | Final Checkpoint 5 (No-LLM, timed, take-home simulation) | (1) 30 min: live-code linear regression with gradient descent from scratch on a given dataset, report final MSE. (2) 20 min: clean a messy DataFrame and answer 3 analytical questions with pandas. (3) 20 min: write a PyTorch training-loop skeleton from memory. (4) 20 min: explain 5 questions from the interview bank below, in your own words, as if teaching them |
| 4:30–6:00 | Wrap-Up | Review your full 35-day cheat sheet, identify your top 3 weakest areas, draft a 1-week supplementary practice plan for them, and update your resume/LinkedIn "Projects" section with the capstone |

**Deliverable:** completed capstone repo, final checkpoint results, a 1-week gap-closing plan, updated resume/LinkedIn draft.

---

## No-LLM Mode Index (compiled)

These are the non-negotiable unaided exercises across the 35 days — the ones that build actual implementation muscle rather than recognition:

- Day 1: all C++→Python ports and string drills
- Day 2: sorting from scratch, comprehension conversions
- Day 3: Stack/Queue, BankAccount
- Day 4: `@timer`/`@memoize` decorators, custom generators/iterators
- Day 5: custom context manager
- Day 6: BFS on a graph
- Day 8–9: pure-Python loop versions, manual mean/variance/std/transpose/inverse
- Day 13: IQR & Z-score outlier detection
- Day 17–18: mean/variance/skewness, manual t-test, manual confidence interval
- Day 19: full linear regression + gradient descent from scratch
- Day 20: full logistic regression from scratch + manual metrics
- Day 23: PCA from scratch
- Day 24: manual Gini split-finder
- Day 25: manual ROC/AUC, RMSE/R²
- Day 26: manual gradient descent with raw PyTorch tensors
- Day 27: full NumPy neural network forward + backward pass (the most important one)
- Day 29: full PyTorch training loop
- Day 30: manual 2D convolution
- Day 31: manual bag-of-words and TF-IDF
- Day 32: manual RNN cell forward pass
- All 5 weekly checkpoints

If you can do all of these unaided by Day 35, you've genuinely closed the "I understand it but can't implement it" gap.

---

## Common Python / Data Science Interview Question Bank

Use this for spaced review (e.g., 15 min daily from Week 3 onward) and as the basis for Day 35's self-quiz.

**Python core & Pythonic style**
1. Mutable vs. immutable types, and the classic mutable-default-argument bug.
2. `is` vs `==`; shallow vs. deep copy.
3. How does Python's GIL affect multithreading vs. multiprocessing?
4. Generators vs. list comprehensions — memory/performance tradeoffs.
5. `*args`/`**kwargs` and when to use each.
6. Decorators — write one with and without arguments.
7. `@staticmethod` vs `@classmethod` vs instance methods.
8. EAFP vs LBYL — when does each style make sense?
9. How does Python's garbage collection work (reference counting + cycle detection)?
10. `__slots__` — what problem does it solve?

**Data structures & coding (DSA in Python)**
11. Implement a LRU cache (using `OrderedDict` or manually with a dict + doubly linked list).
12. Reverse a linked list / detect a cycle.
13. Implement binary search, quicksort, mergesort in Python idiom.
14. Two-sum, sliding window max, top-k frequent elements.
15. Implement a trie for prefix search.

**NumPy / Pandas**
16. Explain broadcasting with an example that would fail vs. succeed.
17. `.loc` vs `.iloc`; why does chained indexing sometimes raise `SettingWithCopyWarning`?
18. How would you efficiently process a 50GB CSV that doesn't fit in memory? (chunking, dtypes, `dask`)
19. `merge` vs `join` vs `concat` — when does each apply?
20. How do you handle a highly imbalanced categorical column with 10,000 unique values?

**Statistics**
21. p-value — define it precisely (a common interview trap: most candidates misstate it).
22. Type I vs Type II error; how does changing the significance threshold affect each?
23. When would you use a t-test vs. a chi-square test vs. ANOVA?
24. What is the Central Limit Theorem, and why does it matter for inference?
25. Explain confounding variables and Simpson's paradox with an example.

**ML theory & implementation**
26. Derive the gradient descent update for linear regression from the MSE loss.
27. Bias-variance tradeoff — how does model complexity affect each?
28. L1 vs L2 regularization — effect on coefficients, when to prefer each.
29. Precision vs. recall — give a real scenario where you'd optimize for each.
30. How does a random forest reduce variance compared to a single decision tree?
31. Explain how gradient boosting differs from bagging.
32. What is data leakage, and give two concrete examples that are easy to miss.
33. Why do we scale features before gradient descent but not always before tree-based models?
34. Explain k-fold cross-validation and why a single train/test split can mislead you.
35. How would you detect and handle multicollinearity?

**Deep learning / PyTorch**
36. Write a PyTorch training loop from memory, narrating each line's purpose.
37. What does `optimizer.zero_grad()` do, and what breaks if you forget it?
38. Vanishing vs. exploding gradients — causes and common fixes.
39. Why does the choice of activation function matter for gradient flow?
40. Explain dropout and batch normalization, and why they help generalization.
41. What's the difference between `model.eval()` and `torch.no_grad()` — why use both?

**NLP**
42. TF-IDF vs. word embeddings — what does TF-IDF miss that embeddings capture?
43. Why do RNNs struggle with long sequences, and how do LSTMs partially address it?
44. What is the intuition behind attention, at a level you could explain without equations?

**Applied / case-study style**
45. Walk through how you'd approach a new tabular classification problem end-to-end, from data receipt to a deployed model.
46. A model performs well in cross-validation but poorly in production — what's your debugging checklist?
47. How would you explain a random forest's prediction to a non-technical stakeholder?

---

## What You Should Be Able To Do By Day 35

- Write clean, idiomatic Python without constantly stopping to check syntax.
- Perform a full EDA — load, clean, visualize, statistically test — on an unfamiliar dataset independently.
- Build an sklearn ML pipeline (preprocessing → model → evaluation → tuning) from a blank notebook.
- Write and debug a PyTorch training loop without a template in front of you.
- Implement linear regression, logistic regression, a 2-layer neural network, and basic NLP vectorization from scratch, unaided.
- Complete a small end-to-end data science project — from raw data to a served model — independently, with a portfolio-ready GitHub repo to show for it.

**A realistic caveat:** 35 days of disciplined practice will get you genuinely fluent in implementation and confident in interviews and take-home assignments — it will not make you an expert in every sub-area (e.g., transformers from scratch, distributed training, advanced time-series). Treat Day 35's "weakest 3 areas" plan as the start of an ongoing practice habit, not a finish line.