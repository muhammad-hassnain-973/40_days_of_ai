# Student Performance Analysis

**Prepared for:** University leadership and student-success teams  
**Prepared by:** Data Analysis Portfolio Project  
**Data analyzed:** `StudentsPerformance.csv` supplied with this project  
**Analysis type:** Descriptive, cross-sectional exploration

## Executive summary

This analysis reviews 1,000 student records with mathematics, reading, and writing scores plus five categorical descriptors. The mean across the three subject scores is **67.8/100**. Mathematics has the lowest subject mean (**66.1**), compared with **69.2** in reading and **68.1** in writing. Reading and writing scores have a strong positive Pearson correlation (**r = 0.955**), indicating that these two scores tend to move together in this sample.

Using an explicitly exploratory rule that flags a three-subject average below 50, **103 records (10.3%)** fall below the threshold. A separate, broader screen finds **188 records (18.8%)** with at least one subject score below 50. Neither rule is an official academic standing definition or a validated prediction of future outcomes.

Several descriptive differences merit follow-up research. Records for students marked as completing the test-preparation course have a mean composite score 7.6 points higher than records marked as having no course. Records in the standard-lunch category average 8.6 points higher than those in the free/reduced-lunch category. These observed differences do **not** show that course preparation or lunch category caused score outcomes. Selection effects, prior achievement, access, and unmeasured context may contribute.

**Decision use:** Treat these findings as questions for university teams to investigate—not as a basis for student-level decisions, demographic profiling, or claims of program impact. Validate the cohort, assessment, thresholds, and data definitions before operational use.

## Executive KPI summary

| KPI | Result | Definition |
|---|---:|---|
| Records in supplied file | 1,000 | One row per record; no student identifier supplied |
| Source fields | 8 | Five categorical descriptors and three subject scores |
| Missing source cells | 0 | Across the eight supplied fields |
| Exact duplicate source rows | 0 | Exact match across all source fields |
| Mean of three subject scores | 67.8 / 100 | Unweighted per-record mean, then sample mean |
| Median of three subject scores | 68.3 / 100 | Median of per-record means |
| Mean score below 50 | 103 (10.3%) | Exploratory composite-score screen |
| At least one subject below 50 | 188 (18.8%) | Exploratory subject-level screen |

## Dataset and scope

### Fields

The supplied CSV contains:

- **Descriptors:** gender, race/ethnicity group label, parental level of education, lunch category, and test-preparation-course status.
- **Outcomes:** mathematics, reading, and writing scores, each ranging from 0 to 100 in the supplied records.

The file includes no data dictionary, assessment version, institution, academic term, program, student ID, attendance, or course context. Group labels are therefore reported as encoded in the source; their meaning is not inferred.

### Data quality audit

All 1,000 rows are complete across the eight source fields, and no exact duplicate source rows were found. No imputation, row deletion, or source-value correction was performed. The notebook creates a derived arithmetic mean for descriptive comparison only; this is not represented as a validated GPA or institutional outcome.

## Findings

### 1. Subject performance and distributions

| Subject | Mean | Median | Standard deviation | Records below 50 |
|---|---:|---:|---:|---:|
| Mathematics | 66.09 | 66 | 15.16 | 135 (13.5%) |
| Reading | 69.17 | 70 | 14.60 | 90 (9.0%) |
| Writing | 68.05 | 69 | 15.20 | 114 (11.4%) |

Mathematics has the lowest mean and the largest number of scores below 50 in this sample. The distributions are broad, so averages alone do not describe individual variation. The values below 50 are descriptive counts, not pass/fail determinations.

![Subject score distributions](plots/score_distributions.png)

### 2. Demographic and group-level comparisons

The table below gives unadjusted composite means and the proportion with a mean score below 50. The encoded categories should not be treated as explanations or inherent traits.

| Source category | Records | Mean composite | Mean below 50 |
|---|---:|---:|---:|
| Gender: female | 518 | 69.6 | 7.5% |
| Gender: male | 482 | 65.8 | 13.3% |
| Race/ethnicity: group A | 89 | 63.0 | 18.0% |
| Race/ethnicity: group B | 190 | 65.5 | 14.2% |
| Race/ethnicity: group C | 319 | 67.1 | 10.0% |
| Race/ethnicity: group D | 262 | 69.2 | 7.3% |
| Race/ethnicity: group E | 140 | 72.8 | 6.4% |

Female records have higher average reading and writing scores in this file, while male records have a higher average mathematics score. Across the encoded race/ethnicity groups, composite means range from 63.0 to 72.8. These comparisons are unadjusted, have no supplied group definitions, and may reflect many unmeasured factors. They are not suitable for individual-level inference or allocation of opportunity.

![Group-level comparisons](plots/demographic_group_comparisons.png)

### 3. Behavioral and contextual comparisons

| Descriptor | Category | Records | Mean composite | Mean below 50 |
|---|---|---:|---:|---:|
| Test preparation | Completed | 358 | 72.7 | 5.0% |
| Test preparation | None | 642 | 65.0 | 13.2% |
| Lunch | Standard | 645 | 70.8 | 6.5% |
| Lunch | Free/reduced | 355 | 62.2 | 17.2% |

The observed preparation-course gap is **7.6 points** in the composite mean. The lunch-category gap is **8.6 points**. Neither comparison is randomized or adjusted for baseline differences. The dataset cannot determine whether course completion improved outcomes, whether participation reflects existing achievement or access, or what the lunch categories represent beyond their labels.

![Behavioral and contextual comparisons](plots/behavioral_context_comparisons.png)

### 4. Relationship among subject scores

|  | Mathematics | Reading | Writing |
|---|---:|---:|---:|
| Mathematics | 1.000 | 0.818 | 0.803 |
| Reading | 0.818 | 1.000 | 0.955 |
| Writing | 0.803 | 0.955 | 1.000 |

Reading and writing have the strongest linear association in the sample. This co-movement may motivate coordinated literacy support or further study, but correlation does not establish that one score causes another.

![Subject score correlation heatmap](plots/subject_correlation_heatmap.png)

### 5. Exploratory support-screening indicators

The composite-below-50 screen identifies 103 records (10.3%). The broader rule, at least one subject below 50, identifies 188 (18.8%). Since these two rules answer different questions, their counts should not be interchanged.

In the preparation-course groups, the composite-below-50 rate is 5.0% among records marked completed and 13.2% among those marked none. In the lunch groups, it is 6.5% for standard and 17.2% for free/reduced. These aggregate contrasts can help teams formulate questions about access to supports; they do not justify labeling or targeting individuals based on these fields.

![Exploratory support-screen indicators](plots/exploratory_support_screen.png)

### 6. Outlier diagnostics

Two exploratory methods were applied to each subject and to the derived composite:

1. **Z-score screen:** absolute population z-score greater than 3.
2. **IQR screen:** observations below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR.

| Measure | Min | Max | Absolute z > 3 | IQR fences | IQR flags |
|---|---:|---:|---:|---:|---:|
| Mathematics | 0 | 100 | 4 | 27.00 to 107.00 | 8 |
| Reading | 17 | 100 | 4 | 29.00 to 109.00 | 6 |
| Writing | 10 | 100 | 4 | 25.88 to 110.88 | 5 |
| Three-subject mean | 9 | 100 | 4 | 29.33 to 106.67 | 6 |

The upper IQR fence exceeds the score scale maximum in every measure; observed IQR flags are therefore on the lower tail. Statistical flags are not data errors by themselves. No flagged observation was deleted or altered. Without source assessment records, the appropriate next step is validation with the data owner—not automatic exclusion.

![Score outlier diagnostics](plots/score_outlier_diagnostics.png)

## Recommendations

1. **Validate score meaning before setting targets.** Confirm grading policy, assessment comparability, cohort coverage, and whether any threshold is institutionally approved.
2. **Review mathematics learning support.** Mathematics has the lowest mean and 135 records below 50. Consider an accessible, voluntary diagnostic and tutoring pathway; evaluate its outcomes prospectively.
3. **Assess test-preparation access and effectiveness.** Examine eligibility, participation, barriers, timing, and baseline performance. Use an appropriate evaluation design before making claims about program impact.
4. **Investigate contextual barriers carefully.** The lunch-category contrast may warrant a confidential review of support access and resource constraints. Avoid attributing outcomes to students or treating the category as a causal variable.
5. **Improve future analytical readiness.** With appropriate governance, collect approved de-identified term, program, assessment-version, and course metadata. Define the group labels and outcome thresholds in a data dictionary.
6. **Protect students and avoid automated labeling.** Do not use these results for admission, grading, discipline, eligibility, or demographic targeting. Keep outreach supportive, current, transparent, and subject to human review and institutional policy.

## Methodology and caveats

- **Data source:** only the provided `StudentsPerformance.csv`; no external data, enrichment, or undocumented transformations.
- **Tools:** pandas, NumPy, matplotlib, Markdown, and Python's standard-library `pathlib` for file paths. No seaborn, plotly, scipy, or streamlit.
- **Composite:** unweighted arithmetic mean of mathematics, reading, and writing for each row.
- **Screening thresholds:** composite below 50 and any subject below 50 are analyst-defined examples, not official pass/fail or risk criteria.
- **Outliers:** population z-score with threshold |z| > 3 and Tukey 1.5 × IQR fences. Flags prompt investigation; no rows are removed.
- **Comparisons:** unadjusted group means and rates. There are no confidence intervals, significance tests, causal estimates, or predictions.
- **Correlation:** Pearson correlation describes linear association in this sample and does not establish causality.
- **Coverage limits:** no IDs, terms, programs, or assessment metadata; no trends, within-student comparisons, or external generalization can be made from this file alone.
- **Responsible use:** group differences should prompt careful, policy-aware investigation of support access, not stereotyping or individual decisions.

## Reproducibility

Open `student_performance_analysis.ipynb` and run all cells from top to bottom. The notebook discovers the supplied CSV when launched from the project directory or repository root and exports the six PNG figures to `plots/`.
