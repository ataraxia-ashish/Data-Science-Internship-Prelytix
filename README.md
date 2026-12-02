# Data Science Internship at Prelytix Private Limited
 
This repository contains my daily work and practice code from my internship at **Prelytix Private Limited**, Anand. The internship covers Python libraries used in data science: NumPy, Pandas and Matplotlib. Each day has its own folder with the code I wrote while studying the topic and solving the practice tasks.
 
## Internship Details
 
| Item | Details |
|------|---------|
| Student | Makwana Ashish Bipinbhai |
| Class | TYBCA |
| Organization | Prelytix Private Limited, Anand |
| Internship Guide | Mayank Rajput |
| Internship Duration | 18/11/2026 to 22/12/2026 ( 21 Days ) |
| Libraries Used | Numpy , Pandas , Seaborn , Matplotlib |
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
**Reference material:** NumPy Day 1 Lecture Notes and Practical Tasks, sections 1 to 3 (Prelytix training material)
 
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
**Reference material:**
- NumPy Day 1 Lecture Notes and Practical Tasks, sections 4 and 6
- Practice Tasks: NumPy Day 2, sections 1 and 2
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
**Reference material:**
- NumPy Day 1 Lecture Notes and Practical Tasks, section 5
- Practice Tasks: NumPy Day 2, sections 3 and 4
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
**Reference material:** Pandas Day 3 Lecture Notes and Practical Tasks, sections 1 to 3 (Prelytix training material)
 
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
**Reference material:** Pandas Day 3 Lecture Notes and Practical Tasks, sections 4 and 6
 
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
**Reference material:** Pandas Day 3 Lecture Notes and Practical Tasks, section 5 and Challenge 7.2
 
---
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
**Reference material:** Matplotlib Day 5 Lecture Notes and Practical Tasks, section 2 (Prelytix training material)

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
**Reference material:** Matplotlib Day 5 Lecture Notes and Practical Tasks, section 1 (Prelytix training material)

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
**Reference material:** Matplotlib Day 5 Lecture Notes and Practical Tasks, sections 2 and 3 (Prelytix training material)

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
**Reference material:** Prelytix Seaborn training material (Day 10)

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
**Reference material:** Prelytix Seaborn training material (Day 11)

---
 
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
└── day-11-seaborn-plots-themes/
```
 
## Progress
 
This README covers the work from Day 1 to Day 6. Entries for the remaining days will be added as the internship continues.
 
## Acknowledgement
 
I thank Mr. Mayank Rajput, my internship guide at Prelytix Private Limited, for the training material and guidance.
 
