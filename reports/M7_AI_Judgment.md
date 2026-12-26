# M7 – AI JUDGMENT
## How I Used AI in My Zippto Night Owl Project

### 1. How I Used AI

I worked on this project with the help of AI tools, mainly to understand problems, write Python code, debug errors and improve my analysis.

I used AI for:

- Writing and understanding Pandas code for data cleaning.
- Handling duplicate records, missing values, city names and timestamp conversion.
- Developing Python code to calculate revenue, operating costs and contribution.
- Understanding statistical tests, p-values and confidence intervals.
- Building and debugging my Streamlit dashboard.
- Understanding the business meaning of the analysis results.

AI helped me work faster, but I still ran and checked the code myself.

### 2. How I Checked AI Suggestions

I did not blindly accept every suggestion from AI. Whenever I received code or an explanation, I tested it using my actual dataset.

Some of the checks I performed were:

- Checked the number of rows and columns before and after cleaning.
- Verified that duplicate records and test orders were removed correctly.
- Checked whether UTC timestamps were converted into IST before identifying night orders.
- Compared revenue and cost calculations with the assumptions given in the project files.
- Matched refund records with their original order IDs.
- Checked experiment group sizes and statistical test results.
- Compared important dashboard numbers with my Colab notebook outputs.

### 3. Some Important Problems I Identified

**Problem 1: Different time zones**

The dataset contained timestamps from two systems. Legacy POS timestamps were in UTC, while app timestamps were already in IST. I understood that using the same conversion for both could classify orders in the wrong time period. I handled the two sources separately.

**Problem 2: Refund records**

Refund order IDs contained an additional `-R` suffix. I had to remove this suffix to connect refunds with their original orders. I also used the original order timestamp to classify refunds into day and night periods.

**Problem 3: Night-store operating costs**

Initially, it might seem reasonable to calculate store costs only for nights when orders were placed. However, the project assumptions required costs for every applicable store-night, even when a store received zero orders. I included those nights in the calculation.

**Problem 4: Free-delivery experiment**

At first glance, free delivery looked successful because it increased average night orders per assigned customer by 14.85%.

However, after checking contribution per customer, I found that the free-delivery group generated ₹12.48 less contribution per customer than the control group. This changed my business recommendation.

### 4. What I Learned About Using AI

During this project, I learned that AI can help with coding and analysis, but it cannot automatically understand every business requirement correctly.

For example, a calculation can run without errors and still produce an incorrect business result if the assumptions or data handling are wrong.

I had to understand the project requirements, check the results and decide whether the findings made business sense.

### 5. My Final Judgment

Based on my analysis, I would not recommend introducing free delivery across all cities.

Although it increased order frequency, it reduced contribution per assigned customer significantly. I would recommend testing targeted offers, minimum basket values and selected locations before making a larger business decision.

**My key learning:** AI helped me build the project faster, but understanding the data, validating the results and making the final business decisions were my responsibility.