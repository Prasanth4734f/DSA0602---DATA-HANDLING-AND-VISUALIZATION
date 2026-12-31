# Set 13: E-commerce Product Returns — Questions

**Dataset:** `Ecommerce_Returns.csv`

1. Using Python, draw a mosaic plot of `Category` against `Returned` with `statsmodels.graphics.mosaicplot.mosaic()`. Explain how tile area represents proportions.
2. Using Python, create a boxplot of `Discount_pct` by `Returned` with seaborn and overlay the orders with `stripplot()`. Discuss whether heavy discounts are linked with more returns.
3. Using Python, build a parallel categories diagram with `plotly.express.parallel_categories()` showing `Category → Returned → Return_Reason`. Identify the main return pathway.
4. Import `Ecommerce_Returns.csv` into Tableau. Create a bar chart of return rate (%) by `Category`, a pie chart of `Return_Reason`, a `Category` filter and a slider for `Discount_pct`. Build a dashboard and recommend ways to reduce returns.
