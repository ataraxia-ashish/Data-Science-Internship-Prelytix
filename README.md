# Data Science Internship at Prelytix Private Limited
 
This repository contains my daily work and practice code from my internship at **Prelytix Private Limited**, Anand. The internship covers Python libraries used in data science (NumPy, Pandas, Matplotlib and Seaborn), machine learning basics and a final project. Each day has its own folder with the code I wrote while studying the topic and solving the practice tasks.
 
## Internship Details
 
| Item | Details |
|------|---------|
| Student | Makwana Ashish Bipinbhai |
| Class | TYBCA |
| Organization | Prelytix Private Limited, Anand |
| Internship Guide | Mayank Rajput |
| Internship Duration | 18/11/2026 to 12/12/2026 ( 21 Days ) |
| Libraries Used | NumPy, Pandas, Matplotlib, Seaborn, scikit-learn |
| Tools Used | VS Code, Kaggle , Google Colab |
 
## Daily Summary
 
The dates below are the same as the dates in my internship logbook.
 
| Day | Date | Topic | Folder |
|-----|------|-------|--------|
| 1 | 18/11/2026 | Basics of NumPy: arrays, array attributes, factory functions | `day-1-numpy-basics` |
| 2 | 19/11/2026 | Basic NumPy operations: indexing, slicing, reshaping | `day-2-numpy-operations` |
| 3 | 20/11/2026 | Advanced NumPy: broadcasting, mathematical and statistical functions | `day-3-numpy-advanced` |
| 4 | 23/11/2026 | Basics of Pandas: Series, DataFrames, loading data | `day-4-pandas-dataframes` |
| 5 | 24/11/2026 | Advanced Pandas: selecting, filtering and cleaning data | `day-5-pandas-filtering` |
| 6 | 25/11/2026 | Pandas: Titanic dataset, handling missing values and data cleaning | `day-6-pandas-data-cleaning` |
| 7 | 26/11/2026 | Matplotlib basics: creating histogram chart & working with pandas | `day-07-matplotlib-histograms` |
| 8 | 27/11/2026 | Matplotlib: scatter chart, customizing marker size, color & transparency | `day-08-matplotlib-scatter-custom` |
| 9 | 28/11/2026 | Matplotlib: bar chart, pie chart, subplots & saving files/charts | `day-09-matplotlib-bar-pie-subplots` |
| 10 | 30/11/2026 | Seaborn basics: scatterplot with hue, size & style, KDE plot & its tasks | `day-10-seaborn-basics` |
| 11 | 01/12/2026 | Seaborn: barplot, countplot, boxplot, heatmap, pairplot, themes, palettes & tasks | `day-11-seaborn-plots-themes` |
| 12 | 02/12/2026 | Comprehensive EDA challenge: diamonds dataset analysis using Matplotlib and Seaborn | `day-12-diamonds-eda` |
| 13 | 03/12/2026 | ML workflow: train-test split and basics of regression | `day-13-ml-workflow-&-regression` |
| 14 | 04/12/2026 | Classification algorithms and evaluation metrics | `day-14-classification-algorithms` |
| 15 | 05/12/2026 | Model selection, overfitting and underfitting, clustering basics | `day-15-model-selection-and-clustering` |
| 16 | 07/12/2026 | Project: problem statement, dataset selection and understanding | [Project repository](https://github.com/ataraxia-ashish/satellite-classification) |
| 17 | 08/12/2026 | Project: data cleaning, EDA and feature engineering | [Project repository](https://github.com/ataraxia-ashish/satellite-classification)|
| 18 | 09/12/2026 | Project: baseline model building | [Project repository](https://github.com/ataraxia-ashish/satellite-classification) |
| 19 | 10/12/2026 | Project: feature tweaks, model comparison and tuning | [Project repository](https://github.com/ataraxia-ashish/satellite-classification) |
| 20 | 11/12/2026 | Project: error analysis, model saving and code clean-up | [Project repository](https://github.com/ataraxia-ashish/satellite-classification) |
| 21 | 12/12/2026 | Project presentation: final demo, viva Q&A and wrap-up | [Project repository](https://github.com/ataraxia-ashish/satellite-classification) |

## Day-wise Details
 
### Day 1: Basics of NumPy (18/11/2026)
 
**Folder:** `day-1-numpy-basics`
 
**Topics covered**
- What NumPy is and why NumPy arrays are faster than Python lists
- Installing and importing NumPy
- Creating arrays from lists and tuples
- Factory functions: `zeros`, `ones`, `full`, `eye`, `empty`, `arange`, `linspace`, `logspace`
- Random arrays: `rand`, `randn`, `randint`
- Array attributes: `shape`, `ndim`, `size`, `dtype`, `itemsize`, `nbytes`
- Common data types and changing the type with `astype`
- Transpose of an array
**Tasks practiced**
- Creating arrays using different functions
- Printing and comparing array attributes
- Writing a function that prints all attributes of a given array
  
---
 
### Day 2: Basic NumPy Operations (19/11/2026)
 
**Folder:** `day-2-numpy-operations`
 
**Topics covered**
- Indexing and slicing of 1D and 2D arrays
- Views and copies
- Boolean indexing and `np.where`
- Combining conditions with `&`, `|` and `~`
- `np.select` for more than two outcomes
- Fancy indexing with lists of positions and `np.ix_`
- Reshaping with `reshape`, `ravel` and `flatten`
- Adding dimensions with `np.newaxis`
- Stacking and splitting arrays: `vstack`, `hstack`, `concatenate`, `vsplit`, `hsplit`
**Tasks practiced**
- Extracting sub-matrices and reversing rows using slicing
- Replacing values using boolean masks
- Classifying scores using `np.where` and `np.select`
- Reshaping, stacking and splitting arrays
  
---
 
### Day 3: Advanced NumPy (20/11/2026)
 
**Folder:** `day-3-numpy-advanced`
 
**Topics covered**
- Element-wise arithmetic on arrays
- Universal functions: `sqrt`, `square`, `abs`, `exp`, `log`, `sin`, `ceil`, `floor`, `round`
- Statistical functions: `sum`, `mean`, `std`, `var`, `min`, `max`, `argmin`, `argmax`, `cumsum`, `prod`
- Using the `axis` parameter for row-wise and column-wise results
- Broadcasting rules and predicting the result shape
- `keepdims=True` and standardising data column by column
- Distance matrix using broadcasting
- Matrix multiplication with `@`, and `np.linalg.solve`, `inv`, `det`, `norm`
**Tasks practiced**
- Normalising an array to mean 0 and standard deviation 1
- Finding sums, maximums and means along different axes
- Creating a multiplication table using broadcasting without loops
- Solving a system of linear equations and verifying the answer with `np.allclose`
  
---
 
### Day 4: Basics of Pandas (23/11/2026)
 
**Folder:** `day-4-pandas-dataframes`
 
**Topics covered**
- Introduction to Pandas and why it is used for tabular data
- Creating a Series from a list and from a dictionary, with a custom index
- Arithmetic on Series and index alignment
- Creating a DataFrame from a dictionary, a NumPy array and a list of dictionaries
- Loading data using `read_csv` and `read_excel`
- Loading the Titanic dataset using Seaborn
- Inspecting data: `shape`, `columns`, `dtypes`, `info`, `describe`, `head`, `tail`, `value_counts`, `nunique`
**Tasks practiced**
- Finding the hottest and coldest day in a Series using `idxmax` and `idxmin`
- Filtering a Series using the mean
- Creating a student DataFrame and adding a Total column
- Writing a function `df_summary` that prints the main details of any DataFrame
 
---
 
### Day 5: Advanced Pandas (24/11/2026)
 
**Folder:** `day-5-pandas-filtering`
 
**Topics covered**
- Selecting one column and multiple columns
- Selecting data with `.loc` and `.iloc`, and with `.at` and `.iat`
- Boolean filtering with `&`, `|` and `~`
- Filtering with `.query()`, `isin()` and `between()`
- Creating new columns from existing columns
- Using `apply` with a lambda function
- Dropping columns, renaming columns and changing data types
**Tasks practiced**
- Extracting a range of rows and selected columns from the Titanic dataset
- Filtering passengers by class, gender and survival
- Adding the columns FamilySize, IsAlone and AgeGroup
- Renaming columns and converting the data type of a column
 
---
 
### Day 6: Pandas, Titanic Dataset, Missing Values and Data Cleaning (25/11/2026)
 
**Folder:** `day-6-pandas-data-cleaning`
 
**Topics covered**
- Finding missing values with `isnull` and calculating the percentage of missing data
- Removing missing data with `dropna`
- Filling missing data with the median, the mode and a constant value
- Forward fill, backward fill and interpolation
- Filling missing values group-wise, for example age by passenger class
- Cleaning the Titanic dataset and saving the cleaned data to a CSV file
**Tasks practiced**
- Finding the percentage of missing values in each column
- Dropping columns with more than 50 percent missing values
- Comparing `dropna`, `fillna` with 0, `fillna` with the mean and `interpolate`
- Titanic data cleaning exercise: filling missing values, adding new columns, filtering and exporting `titanic_clean.csv`

---

### Day 7: Matplotlib Basics — Histograms & Pandas (26/11/2026)

**Folder:** `day-07-matplotlib-histograms`

**Topics covered**
- Introduction to Matplotlib and basic plots
- Creating histogram charts with `plt.hist()` (`bins`, `color`, `edgecolor`)
- Working with Pandas Series and DataFrames for histogram plotting
**Tasks practiced**
- Generating random ages and plotting a histogram with custom bins and edge color
- Plotting a histogram directly from Pandas data

---

### Day 8: Matplotlib — Scatter Chart & Marker Customization (27/11/2026)

**Folder:** `day-08-matplotlib-scatter-custom`

**Topics covered**
- Line plots and scatter plots with `plt.plot()` and `plt.scatter()`
- Customizing marker size (`s`), marker style (`marker`), color (`c`/`color`), and transparency (`alpha`)
- Adding legends, titles, and axis labels
**Tasks practiced**
- Plotting squares of numbers from 1 to 10 (dashed green line)
- Plotting two lines (`y=x^2` and `y=x^3`) on the same graph with a legend
- Creating a height vs. weight scatter plot with custom color and triangle markers

---

### Day 9: Matplotlib — Bar, Pie, Subplots & Saving Charts (28/11/2026)

**Folder:** `day-09-matplotlib-bar-pie-subplots`

**Topics covered**
- Bar charts (`plt.bar`, `plt.barh`) and pie charts (`plt.pie`, `autopct`, `explode`)
- Customizing titles, labels, axis limits (`xlim`, `ylim`), ticks (`xticks`), and grids
- Creating subplot grids with `plt.subplots()` and saving figures with `plt.savefig()`
**Tasks practiced**
- Horizontal bar chart for population across 5 countries
- Daily time allocation pie chart with the study slice exploded
- Customizing a line plot with limits and grid, plus a 2x2 subplot grid saved as a JPG image

---

### Day 10: Seaborn Basics — Scatterplot & KDE Plot (30/11/2026)

**Folder:** `day-10-seaborn-basics`

**Topics covered**
- Loading sample datasets with Seaborn (`tips`)
- Scatterplots with `hue`, `size`, and `style`
- Kernel Density Estimate (`kdeplot`) and distribution comparisons
**Tasks practiced**
- Scatterplot of `total_bill` vs. `tip` grouped by category and size
- KDE plot comparing distributions across groups

---

### Day 11: Seaborn — Categorical Plots, Heatmap, Pairplot, Themes & Palettes (01/12/2026)

**Folder:** `day-11-seaborn-plots-themes`

**Topics covered**
- Categorical plots: `barplot` and `countplot`
- Distribution and multivariate plots: `boxplot`, `heatmap`, and `pairplot`
- Styling with `sns.set_theme()` and `sns.set_palette()`
**Tasks practiced**
- Applying themes and palettes to barplots and countplots
- Creating boxplots, correlation heatmaps, and pairplots on numeric features

---
### Day 12: Comprehensive EDA Challenge — Diamonds Dataset (02/12/2026)

**Folder:** `day-12-diamonds-eda`

**Topics covered**
- Combining Matplotlib and Seaborn for exploratory data analysis (EDA)
- Categorical countplots and boxplots across ordered categories
- Scatterplots with `hue` grouping and correlation heatmaps on numeric features
- Exporting high-resolution analysis plots with `plt.savefig()`

**Tasks practiced**
- Creating a countplot of diamond `cut` types
- Comparing `price` across `color` grades using a boxplot
- Plotting `carat` vs. `price` colored by `clarity`
- Plotting a numeric correlation heatmap and saving the main chart as `diamonds_analysis.png`

---
### Day 13: ML Workflow and Regression Basics (03/12/2026)

**Folder:** `day-13-ml-workflow-&-regression`

**Topics covered**
- Steps of a basic ML workflow: load and prepare data, split, train, predict, evaluate
- Preparing data: `dropna` and converting `sex` to numbers (0 and 1)
- Splitting data into 80% train and 20% test with `train_test_split` and `random_state`
- Regression with `LinearRegression` and `DecisionTreeRegressor` (`max_depth=3`)
- Evaluating regression with MAE and R2 score

**Tasks practiced**
- Predicting Titanic passenger `fare` from `pclass`, `sex` and `age` using Linear Regression (`linear-regression.py`)
- Doing the same with a Decision Tree Regressor and comparing MAE and R2 (`Decision-Tree-Regressor.py`)

---

### Day 14: Classification Algorithms and Evaluation Metrics (04/12/2026)

**Folder:** `day-14-classification-algorithms`

**Topics covered**
- Classification with `LogisticRegression` and `DecisionTreeClassifier`
- Limiting tree size with `max_depth` to keep the tree readable
- Evaluating classification with accuracy score and confusion matrix

**Tasks practiced**
- Predicting Titanic `survived` from `pclass`, `sex`, `age` and `fare` using Logistic Regression (`logistic-regression.py`)
- Doing the same with a Decision Tree Classifier and comparing accuracy and confusion matrix (`Decision-Tree-Classifier.py`)

---

### Day 15: Model Selection, Overfitting and Clustering Basics (05/12/2026)

**Folder:** `day-15-model-selection-and-clustering`

**Topics covered**
- Overfitting and underfitting, and how `max_depth` changes train and test accuracy
- Model selection by comparing models with 5-fold cross-validation (`cross_val_score`)
- Unsupervised learning: K-Means clustering
- Scaling features with `StandardScaler` before clustering
- Reading cluster sizes and average values per cluster with `groupby`

**Tasks practiced**
- Training decision trees with `max_depth` 1, 3 and `None` and comparing train vs test accuracy (`overfitting-underfitting.py`)
- Comparing Logistic Regression and Decision Tree using cross-validation and test accuracy (`model-selection.py`)
- Grouping Titanic passengers into 3 clusters using `pclass`, `age` and `fare` (`clustering-basics.py`)

---

### Day 16 to Day 21: Final Project (07/12/2026 to 12/12/2026)

**Work kept in project repository:** [satellite-monitoring-and-classification](https://github.com/ataraxia-ashish/satellite-monitoring-and-classification)

**Day 16 (07/12/2026): Problem statement, dataset selection and understanding**
- Problem: classify Earth-orbit objects as active satellites or debris
- Dataset: CelesTrak GP and SATCAT catalogues, 19,610 objects (16,929 active, 2,681 debris)

**Day 17 (08/12/2026): Data cleaning, EDA and feature engineering**
- Merged GP and SATCAT data, computed orbit geometry and labelled active vs debris
- EDA of class balance and feature distributions, plus debris density by latitude and altitude
- Added features: mean altitude, altitude spread and log of drag term

**Day 18 (09/12/2026): Baseline model building**
- Stratified 80/20 split
- `DummyClassifier` as baseline, then first runs of Logistic Regression, Random Forest and HistGradientBoosting

**Day 19 (10/12/2026): Feature tweaks, model comparison and tuning**
- Compared the three models using F1 score for the debris class
- Leave-one-breakup-out check: train on two breakup events, test on the third
- Removed `INCLINATION` from the model features

**Day 20 (11/12/2026): Error analysis, model saving and code clean-up**
- Analysed model errors
- Saved the trained model
- Cleaned up the code

**Day 21 (12/12/2026): Project presentation**
- Final demo, viva Q&A and wrap-up
---

## Final Project: Satellite Monitoring and Classification

A project to classify Earth-orbit objects as active-like or debris-like from their orbit data, with a web app to view and test it.

**Live demo:** https://satellite-classification-gpss.onrender.com

**Code:** [satellite-classification](https://github.com/ataraxia-ashish/satellite-classification)

**What it does**
- Model: reads orbit numbers (altitude, eccentricity, mean motion, drag terms) and shows how much an orbit looks like debris from known breakup events
- Web app: 3D Earth tracker with day/night, orbit zone layers, CSV upload, manual satellite entry, search, data table and Debris/Active/Unclassified filters
- A FastAPI backend runs the saved model on the uploaded data
- Web stack: React, Vite, Tailwind CSS, FastAPI

**CSV columns**
- Classification: `NORAD_CAT_ID`, `MEAN_MOTION`, `ECCENTRICITY`, `BSTAR`, `MEAN_MOTION_DOT`
- Orbit drawing: `INCLINATION`, `RA_OF_ASC_NODE`, `ARG_OF_PERICENTER`, `MEAN_ANOMALY`, `EPOCH`
- Optional: `OBJECT_NAME`

**Data**
- CelesTrak snapshot taken on 07/12/2026: 19,610 objects, 86.33% active and 13.67% debris
- Debris label comes from breakup events: Fengyun-1C (1,991 objects), Cosmos-2251 (581), Iridium-33 (107) and Cosmos-1408 (2)

**Main findings**
- Debris density is highest at high latitudes, up to 4.2 times the uniform level near 82.5°N
- 33.2% of debris is above 60° latitude, against 11.8% of active satellites
- 66.8% of debris has perigee in 600-800 km, while 71.4% of active satellites are at 400-600 km

**Model and honest score**
- Final model: HistGradientBoosting using 9 orbit features. `INCLINATION` is not a model input, it is only used to draw orbits
- Inclination was removed because the model memorised breakup fingerprints (leave-one-breakup-out F1 dropped to 0.27 with it)
- Random 5-fold F1 for debris is 0.97, but this is inflated because pieces from the same breakup appear in both train and test
- Honest score (leave-one-breakup-out) is **F1 = 0.82**. This was measured on catalogue data with all 9 features

**Limits**
- Debris class is only 4 breakup events. Rocket bodies, paint flecks and mission debris are not in the training data
- The model learns "orbit unlike active satellites", not "is debris". New debris in active-like orbits will be missed
- Result means "debris-like orbit", not confirmed debris
- Only valid for LEO (99.7% of debris in the data is LEO). Do not use for HEO or GEO
- Snapshot data only, no change over time. Reentry, collision risk and Kessler simulation are out of scope
- Cosmos-1408 (2 rows) is too small to trust
- Not an operational tool. Real catalogues use tracking and origin records


## Project Structure
 
```Internship/
├── README.md
├── day-01-numpy-basics/
├── day-02-numpy-operations/
├── day-03-numpy-advanced/
├── day-04-pandas-dataframes/
├── day-05-pandas-filtering/
├── day-06-pandas-data-cleaning/
├── day-07-matplotlib-histograms/
├── day-08-matplotlib-scatter-custom/
├── day-09-matplotlib-bar-pie-subplots/
├── day-10-seaborn-basics/
├── day-11-seaborn-plots-themes/
├── day-12-diamonds-eda/
├── day-13-ml-workflow-&-regression/
├── day-14-classification-algorithms/
└── day-15-model-selection-and-clustering/

```
 
## Progress

This README covers the full internship, Day 1 to Day 21.
 
## Acknowledgement
 
I thank Mr. Mayank Rajput, my internship guide at Prelytix Private Limited, for the training material and guidance.
 
