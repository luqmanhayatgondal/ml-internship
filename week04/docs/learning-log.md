# Week 4 Learning Log

## Monday – Machine Learning Fundamentals

### What I learned
- Understood supervised learning and regression using a house-price prediction example.
- Identified features (X) and target/label (y).
- Learned why data is divided into training and testing sets.
- Explored house-price distributions using histograms and scatter plots.
- Calculated correlations between house area, bedrooms, and prices.
- Learned how a baseline model predicts prices using the training mean.
- Implemented and tested MAE, RMSE, and R-squared metrics.
- Studied data leakage and why preprocessing must use training data only.

### Dataset and split
- Total houses: 500
- Training records: 400
- Testing records: 100
- Number of input features: 5
- Split configuration: test_size=0.20, random_state=42

### Baseline results
- Training mean price: 268096.80
- Baseline MAE: approximately 68156
- Baseline RMSE: approximately 84780
- Baseline R-squared: approximately -0.026

### Data leakage experiment
- Compared StandardScaler fitted on all 500 records with one fitted only on 400 training records.
- Maximum difference between feature means: 12.244.
- Transformed training and testing data using the training-only scaler.
- Intentionally demonstrated leakage by fitting a scaler on the complete dataset.
- Learned that test data must not influence preprocessing or model training.

### Challenges and solutions
- Fixed the dataset path so the notebook could locate house_prices.csv.
- Learned that Jupyter notebook cells must run in the correct order.
- Resolved NameError issues by running the required imports and variable-creation cells first.

### What I need to improve
- Practise explaining train/test splitting and baseline models.
- Improve my understanding of negative R-squared values.
- Practise identifying data leakage in machine learning workflows.

### Summary
Monday helped me understand the basic machine learning workflow, evaluate a baseline model, implement regression metrics, and identify data leakage through a practical StandardScaler experiment.

## Tuesday – Linear Regression from Scratch

### What I learned
- Implemented linear regression using NumPy without using sklearn for model training.
- Created functions for scaling, transforming, prediction, cost calculation, gradients, and gradient descent.
- Learned how gradient descent updates weights and bias to reduce prediction error.
- Calculated scaling parameters using training data only, then applied them to both training and testing features.
- Compared gradient descent results with NumPy's closed-form least-squares solution.
- Verified predictions against sklearn LinearRegression.

### Model results
- Training records: 400
- Testing records: 100
- Learning rate: 0.1
- Epochs: 1000
- Final training cost: approximately 307256902.33
- Test RMSE: approximately 23128.79
- sklearn test RMSE: approximately 23128.79
- Maximum prediction difference from sklearn: less than 0.001

### Experiments
- Tested different learning rates and observed how they affect convergence.
- Removed feature scaling and observed numerical instability.
- Reversed the gradient update sign and observed the cost increase.
- Removed the bias term and compared prediction performance.
- Compared gradient descent weights with the least-squares solution.

### What I need to improve
- Practise explaining gradients and why gradient descent subtracts them.
- Understand how learning rate affects convergence.
- Practise explaining the role of the bias term.
- Learn to interpret model coefficients in original feature units.

### Summary
Tuesday helped me understand how linear regression learns from data through gradient descent and how to verify a from-scratch implementation against established numerical and machine learning methods.
