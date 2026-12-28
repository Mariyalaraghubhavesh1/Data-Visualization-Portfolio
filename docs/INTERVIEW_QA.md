# Interview / Viva Questions — Data Visualization

This project demonstrates visualization and descriptive analytics. It does not build or deploy a clinical prediction model.

1. **What is data visualization?**  
   It is the graphical representation of data to communicate distributions, comparisons, trends, and relationships clearly.

2. **Which dataset did you use?**  
   I used scikit-learn's built-in diabetes dataset, which contains 442 records, 10 numerical baseline features, and a quantitative target measure.

3. **Why did you choose this dataset?**  
   It is readily available through scikit-learn and is useful for demonstrating numerical distributions, relationships, and correlation plots without an external download.

4. **Which libraries did you use?**  
   pandas and NumPy for data handling, Matplotlib and Seaborn for charts, and scikit-learn to load the dataset.

5. **What does a histogram show?**  
   It groups numerical values into bins and shows their frequency, helping reveal shape, spread, and skewness.

6. **What is a KDE curve?**  
   Kernel density estimation is a smoothed estimate of a variable's distribution. It complements a histogram but depends on a smoothing bandwidth.

7. **What does a scatter plot show?**  
   It plots paired numerical observations and helps reveal patterns, clusters, and possible relationships.

8. **Why add a regression line?**  
   It provides a simple visual summary of a linear trend. It is descriptive and does not prove causation.

9. **What does correlation measure?**  
   Pearson correlation measures the direction and strength of linear association, ranging from -1 to +1.

10. **Does correlation imply causation?**  
    No. Confounding factors, study design, and other explanations may account for an association.

11. **Why use a heatmap?**  
    It displays a matrix of values using color, making patterns in pairwise correlations easier to compare.

12. **What is a boxplot?**  
    It summarizes a distribution using the median, quartiles, whiskers, and potential outlier markers.

13. **What are BMI quartiles?**  
    They divide the BMI values into four groups based on ordered data, allowing descriptive comparisons across groups.

14. **Why save charts at 180 DPI?**  
    Higher resolution generally makes chart details clearer in reports and presentations.

15. **How did you check data quality?**  
    The script exports data types, missing-value counts, unique-value counts, and duplicate-row counts.

16. **What files does the project generate?**  
    It saves descriptive statistics, a data-quality report, correlation values, charts, BMI-quartile summaries, and text/JSON summaries in `outputs/`.

17. **Why use scikit-learn's built-in dataset?**  
    It makes the project reproducible and avoids a separate manual data-download step.

18. **What is a limitation of this project?**  
    The dataset is small and educational. Visual associations may not generalize to other populations or settings.

19. **Can this project diagnose diabetes?**  
    No. Its target is a quantitative disease-progression measure in a research dataset. It is not a diagnostic label or clinical tool.

20. **What would you do next?**  
    I would add a separate, carefully evaluated modeling project only if the task and data support it, using suitable validation and metrics.

## 45-second project explanation

“I created a data-visualization project in Python using scikit-learn's diabetes dataset. I checked the dataset structure and quality, generated descriptive statistics, visualized the target and selected feature distributions, explored feature-versus-target relationships, and built a correlation heatmap. I also compared target summaries across BMI quartiles. The project exports charts and reusable CSV summaries. I treated the findings as descriptive patterns and documented that the dataset is educational, not a clinical tool.”
