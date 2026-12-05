# Machine Learning Glossary

## 1. Supervised Learning

Supervised Learning is a type of Machine Learning in which a model learns from labelled data. It uses input features and their correct outputs to learn patterns and make predictions.

**House Price Example:** We provide a model with information about houses, such as area, bedrooms, and age, along with their actual prices. The model learns from these examples so it can predict the price of a new house.

## 2. Regression

Regression is a type of supervised learning used to predict continuous numerical values.

**House Price Example:** Predicting the price of a house based on its area, number of bedrooms, age, and distance from the city is a regression problem.

## 3. Feature

A feature is an input variable or piece of information used by a Machine Learning model to make predictions.

**House Price Example:** The area of a house, number of bedrooms, age of the house, distance from the city, and garage availability are features used to predict its price.

## 4. Label

A label is the correct output or target value that a Machine Learning model learns to predict.

**House Price Example:** In our house-price dataset, `price` is the label because it is the value we want the model to predict.

## 5. Training Set

A training set is the portion of data used by a Machine Learning model to learn patterns and relationships between features and labels.

**House Price Example:** We use 400 houses from our dataset as the training set so the model can learn how house features relate to prices.

## 6. Validation Set

A validation set is a portion of data used to evaluate and improve a model during development. It helps us choose model settings before final testing.

**House Price Example:** We can use a separate group of houses to compare different model settings and decide which model performs better.

## 7. Test Set

A test set is a portion of data kept separate from training and model development. It is used to evaluate the model's performance on unseen data.

**House Price Example:** In our dataset, 100 houses are used as the test set. We use them to check how well the model predicts prices for houses it has not learned from.

## 8. Baseline

A baseline is a simple model or method used as a starting point to compare the performance of more advanced models.

**House Price Example:** We use the average price of the training houses to predict the price of every test house. This baseline helps us check whether a more advanced model performs better.

## 9. Overfitting

Overfitting occurs when a Machine Learning model learns the training data too closely, including noise and unnecessary details. As a result, it performs well on training data but poorly on unseen data.

**House Price Example:** A model memorizes the training houses and their prices but makes inaccurate predictions for new houses.

## 10. Data Leakage

Data leakage occurs when information that would not be available during real-world prediction is used while training a model. It can make model performance appear better than it actually is.

**House Price Example:** If we accidentally include the actual `price` column among the input features, the model gets access to the answer it is supposed to predict.

## 11. MAE (Mean Absolute Error)

MAE measures the average absolute difference between actual values and predicted values. A lower MAE means the predictions are closer to the actual values.

**House Price Example:** If a model has an MAE of 10,000, its predictions are off by an average of 10,000 price units.

## 12. RMSE (Root Mean Squared Error)

RMSE measures the square root of the average squared differences between actual and predicted values. It gives more weight to larger prediction errors.

**House Price Example:** If a model makes some very large house-price prediction errors, RMSE penalizes those errors more strongly than MAE.

## 13. R-squared (R²)

R-squared measures how well a regression model explains the variation in the target values. A value closer to 1 generally indicates a better fit, while a negative value means the model performs worse than a baseline that predicts the mean of the evaluated target values.

**House Price Example:** An R-squared value of 0.80 means the model explains 80% of the variation in house prices in the evaluated dataset.

