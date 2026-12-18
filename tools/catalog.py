"""Curated exercise catalog used by next.py, ordered roughly from easier to harder.

Add your own entries freely: (title, leetcode_slug or None, difficulty, problem).
"""
from __future__ import annotations

from dataclasses import dataclass

LEETCODE = "https://leetcode.com/problems/{}/"


@dataclass(frozen=True)
class Problem:
    category: str
    title: str
    slug: str | None
    difficulty: str
    problem: str = ""

    @property
    def url(self) -> str:
        return LEETCODE.format(self.slug) if self.slug else ""


# LeetCode "SQL 50" study plan, plus a few classics
_SQL = [
    ("Recyclable and Low Fat Products", "recyclable-and-low-fat-products", "Easy"),
    ("Find Customer Referee", "find-customer-referee", "Easy"),
    ("Big Countries", "big-countries", "Easy"),
    ("Article Views I", "article-views-i", "Easy"),
    ("Invalid Tweets", "invalid-tweets", "Easy"),
    ("Replace Employee ID With The Unique Identifier", "replace-employee-id-with-the-unique-identifier", "Easy"),
    ("Product Sales Analysis I", "product-sales-analysis-i", "Easy"),
    ("Customer Who Visited but Did Not Make Any Transactions", "customer-who-visited-but-did-not-make-any-transactions", "Easy"),
    ("Rising Temperature", "rising-temperature", "Easy"),
    ("Average Time of Process per Machine", "average-time-of-process-per-machine", "Easy"),
    ("Employee Bonus", "employee-bonus", "Easy"),
    ("Students and Examinations", "students-and-examinations", "Easy"),
    ("Managers with at Least 5 Direct Reports", "managers-with-at-least-5-direct-reports", "Medium"),
    ("Confirmation Rate", "confirmation-rate", "Medium"),
    ("Not Boring Movies", "not-boring-movies", "Easy"),
    ("Average Selling Price", "average-selling-price", "Easy"),
    ("Project Employees I", "project-employees-i", "Easy"),
    ("Percentage of Users Attended a Contest", "percentage-of-users-attended-a-contest", "Easy"),
    ("Queries Quality and Percentage", "queries-quality-and-percentage", "Easy"),
    ("Monthly Transactions I", "monthly-transactions-i", "Medium"),
    ("Immediate Food Delivery II", "immediate-food-delivery-ii", "Medium"),
    ("Game Play Analysis IV", "game-play-analysis-iv", "Medium"),
    ("Number of Unique Subjects Taught by Each Teacher", "number-of-unique-subjects-taught-by-each-teacher", "Easy"),
    ("User Activity for the Past 30 Days I", "user-activity-for-the-past-30-days-i", "Easy"),
    ("Product Sales Analysis III", "product-sales-analysis-iii", "Medium"),
    ("Classes More Than 5 Students", "classes-more-than-5-students", "Easy"),
    ("Find Followers Count", "find-followers-count", "Easy"),
    ("Biggest Single Number", "biggest-single-number", "Easy"),
    ("Customers Who Bought All Products", "customers-who-bought-all-products", "Medium"),
    ("The Number of Employees Which Report to Each Employee", "the-number-of-employees-which-report-to-each-employee", "Easy"),
    ("Primary Department for Each Employee", "primary-department-for-each-employee", "Easy"),
    ("Triangle Judgement", "triangle-judgement", "Easy"),
    ("Consecutive Numbers", "consecutive-numbers", "Medium"),
    ("Product Price at a Given Date", "product-price-at-a-given-date", "Medium"),
    ("Last Person to Fit in the Bus", "last-person-to-fit-in-the-bus", "Medium"),
    ("Count Salary Categories", "count-salary-categories", "Medium"),
    ("Employees Whose Manager Left the Company", "employees-whose-manager-left-the-company", "Easy"),
    ("Exchange Seats", "exchange-seats", "Medium"),
    ("Movie Rating", "movie-rating", "Medium"),
    ("Restaurant Growth", "restaurant-growth", "Medium"),
    ("Friend Requests II: Who Has the Most Friends", "friend-requests-ii-who-has-the-most-friends", "Medium"),
    ("Investments in 2016", "investments-in-2016", "Medium"),
    ("Department Top Three Salaries", "department-top-three-salaries", "Hard"),
    ("Fix Names in a Table", "fix-names-in-a-table", "Easy"),
    ("Patients With a Condition", "patients-with-a-condition", "Easy"),
    ("Delete Duplicate Emails", "delete-duplicate-emails", "Easy"),
    ("Second Highest Salary", "second-highest-salary", "Medium"),
    ("Group Sold Products By The Date", "group-sold-products-by-the-date", "Easy"),
    ("List the Products Ordered in a Period", "list-the-products-ordered-in-a-period", "Easy"),
    ("Find Users With Valid E-Mails", "find-users-with-valid-e-mails", "Easy"),
    ("Nth Highest Salary", "nth-highest-salary", "Medium"),
    ("Rank Scores", "rank-scores", "Medium"),
    ("Department Highest Salary", "department-highest-salary", "Medium"),
    ("Trips and Users", "trips-and-users", "Hard"),
]

# Classic interview algorithms (NeetCode / Blind 75 style)
_LEETCODE = [
    ("Two Sum", "two-sum", "Easy"),
    ("Contains Duplicate", "contains-duplicate", "Easy"),
    ("Valid Anagram", "valid-anagram", "Easy"),
    ("Valid Parentheses", "valid-parentheses", "Easy"),
    ("Valid Palindrome", "valid-palindrome", "Easy"),
    ("Best Time to Buy and Sell Stock", "best-time-to-buy-and-sell-stock", "Easy"),
    ("Binary Search", "binary-search", "Easy"),
    ("Majority Element", "majority-element", "Easy"),
    ("Move Zeroes", "move-zeroes", "Easy"),
    ("Missing Number", "missing-number", "Easy"),
    ("Climbing Stairs", "climbing-stairs", "Easy"),
    ("Merge Two Sorted Lists", "merge-two-sorted-lists", "Easy"),
    ("Reverse Linked List", "reverse-linked-list", "Easy"),
    ("Linked List Cycle", "linked-list-cycle", "Easy"),
    ("Invert Binary Tree", "invert-binary-tree", "Easy"),
    ("Maximum Depth of Binary Tree", "maximum-depth-of-binary-tree", "Easy"),
    ("Group Anagrams", "group-anagrams", "Medium"),
    ("Top K Frequent Elements", "top-k-frequent-elements", "Medium"),
    ("Product of Array Except Self", "product-of-array-except-self", "Medium"),
    ("Longest Consecutive Sequence", "longest-consecutive-sequence", "Medium"),
    ("Valid Sudoku", "valid-sudoku", "Medium"),
    ("Longest Substring Without Repeating Characters", "longest-substring-without-repeating-characters", "Medium"),
    ("Container With Most Water", "container-with-most-water", "Medium"),
    ("3Sum", "3sum", "Medium"),
    ("Maximum Subarray", "maximum-subarray", "Medium"),
    ("Merge Intervals", "merge-intervals", "Medium"),
    ("Min Stack", "min-stack", "Medium"),
    ("Daily Temperatures", "daily-temperatures", "Medium"),
    ("Search in Rotated Sorted Array", "search-in-rotated-sorted-array", "Medium"),
    ("Find Minimum in Rotated Sorted Array", "find-minimum-in-rotated-sorted-array", "Medium"),
    ("Koko Eating Bananas", "koko-eating-bananas", "Medium"),
    ("Binary Tree Level Order Traversal", "binary-tree-level-order-traversal", "Medium"),
    ("Validate Binary Search Tree", "validate-binary-search-tree", "Medium"),
    ("Lowest Common Ancestor of a Binary Search Tree", "lowest-common-ancestor-of-a-binary-search-tree", "Medium"),
    ("Kth Largest Element in an Array", "kth-largest-element-in-an-array", "Medium"),
    ("Number of Islands", "number-of-islands", "Medium"),
    ("Course Schedule", "course-schedule", "Medium"),
    ("Subsets", "subsets", "Medium"),
    ("Permutations", "permutations", "Medium"),
    ("Combination Sum", "combination-sum", "Medium"),
    ("Rotate Image", "rotate-image", "Medium"),
    ("Spiral Matrix", "spiral-matrix", "Medium"),
    ("Set Matrix Zeroes", "set-matrix-zeroes", "Medium"),
    ("Jump Game", "jump-game", "Medium"),
    ("House Robber", "house-robber", "Medium"),
    ("Coin Change", "coin-change", "Medium"),
    ("Unique Paths", "unique-paths", "Medium"),
    ("Longest Increasing Subsequence", "longest-increasing-subsequence", "Medium"),
    ("Word Break", "word-break", "Medium"),
]

# Implement from scratch with numpy, then assert against scipy / statsmodels
_STATS = [
    ("Monte Carlo estimate of pi", "Estimate pi by sampling, report a 95% CI and show how the error shrinks with n."),
    ("Central limit theorem simulation", "Sample means from a skewed distribution; check mean and std against theory."),
    ("Pearson and Spearman correlation", "Implement both from scratch; assert equal to scipy.stats."),
    ("Bootstrap confidence interval", "Percentile bootstrap CI for the median; compare with scipy.stats.bootstrap."),
    ("Two-sample t-test", "Welch t statistic and p-value from scratch; assert against scipy.stats.ttest_ind."),
    ("Permutation test", "Permutation test for a difference in means; compare p-value with the t-test."),
    ("Chi-square test of independence", "Expected counts, statistic and p-value; assert against scipy.stats.chi2_contingency."),
    ("A/B test sample size", "Sample size per arm for two proportions given baseline, MDE, alpha and power."),
    ("A/B test analysis", "Two-proportion z-test with CI on the lift; interpret the result in two lines."),
    ("Beta-Binomial Bayesian update", "Posterior for a conversion rate and P(B > A) by sampling."),
    ("Maximum likelihood for the exponential", "Derive the MLE, verify numerically with scipy.optimize."),
    ("Simpson's paradox", "Build a small dataset where the aggregate trend reverses by group."),
    ("Kolmogorov-Smirnov test", "Two-sample KS statistic from scratch; assert against scipy.stats.ks_2samp."),
    ("Multiple testing corrections", "Bonferroni and Benjamini-Hochberg; assert against statsmodels multipletests."),
]

# Implement from scratch with numpy, then assert against scikit-learn
_ML = [
    ("Classification metrics from scratch", "Confusion matrix, precision, recall, F1; assert against sklearn.metrics."),
    ("ROC curve and AUC", "Compute ROC points and AUC by hand; assert against roc_auc_score."),
    ("Train-test split and k-fold CV", "Write both with numpy; check fold sizes and no overlap."),
    ("Standardization and data leakage", "Show how fitting the scaler on all data inflates the CV score."),
    ("Linear regression closed form", "Normal equation; assert coefficients against LinearRegression."),
    ("Linear regression with gradient descent", "Batch GD with learning-rate check; match the closed form."),
    ("Ridge regression", "Closed form with L2; assert against sklearn Ridge."),
    ("Logistic regression from scratch", "Gradient descent on log-loss; compare accuracy with LogisticRegression."),
    ("Numerically stable softmax and cross-entropy", "Log-sum-exp trick; test with very large logits."),
    ("k-nearest neighbors", "Vectorized distances; assert predictions against KNeighborsClassifier."),
    ("k-means", "Lloyd's algorithm with k-means++ init; compare inertia with sklearn KMeans."),
    ("PCA via SVD", "Explained variance ratio; assert against sklearn PCA up to sign."),
    ("Gaussian Naive Bayes", "Fit means and variances per class; assert against GaussianNB."),
    ("Decision tree split with Gini", "Find the best split of one feature; verify with a depth-1 DecisionTreeClassifier."),
    ("Gradient check for a 2-layer MLP", "Backprop by hand and verify against finite differences."),
]

CATALOG: list[Problem] = (
    [Problem("sql", t, s, d) for t, s, d in _SQL]
    + [Problem("pandas", t, s, d, "Pandas version: switch the LeetCode editor language to Pandas.") for t, s, d in _SQL]
    + [Problem("leetcode", t, s, d) for t, s, d in _LEETCODE]
    + [Problem("stats", t, None, "", p) for t, p in _STATS]
    + [Problem("ml", t, None, "", p) for t, p in _ML]
)

# how often each category comes up when no category is given
WEIGHTS = {"sql": 3, "pandas": 2, "leetcode": 2, "stats": 1, "ml": 1}
