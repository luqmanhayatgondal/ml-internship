# Week 5 — Final Report: Phishing URL Classification

## 1. Project Overview

The objective of this project was to develop and evaluate machine learning models for detecting phishing URLs. The classifier predicts whether a URL is legitimate (0) or phishing (1).

## 2. Dataset Description

The dataset contained 4,200 URL records with two columns: `url` and `label`.

Initial class distribution:
- Legitimate URLs: 3,783
- Phishing URLs: 417

The dataset contained 1,232 duplicate URLs. After removing duplicates, 2,968 unique URLs remained:
- Legitimate: 2,573
- Phishing: 395

Nine numerical features were extracted from URLs, including URL length, digit count, hyphen count, special characters, HTTPS usage, IP address presence, and query parameter count.

## 3. Baseline Model

A DummyClassifier with the `most_frequent` strategy was used as the baseline.

Validation results:
- Accuracy: 86.74%
- Precision: 0.00
- Recall: 0.00
- F1-score: 0.00

Although the baseline achieved 86.74% accuracy, it failed to detect phishing URLs because it always predicted the majority class.

## 4. Model Comparison

Four machine learning models were evaluated using 5-Fold Stratified Cross-Validation.

| Model | Mean F1-score | F1 Standard Deviation |
|---|---:|---:|
| Logistic Regression | 0.7624 | 0.0623 |
| KNN (k=3) | 0.8968 | 0.0143 |
| Decision Tree | 0.9200 | 0.0321 |
| Random Forest | 0.9281 | 0.0203 |

Random Forest achieved the highest mean F1-score of 0.9281 and showed strong overall performance.

## 5. Selected Evaluation Metrics

Accuracy alone is insufficient because the dataset contains significantly more legitimate URLs than phishing URLs.

Precision measures how many URLs predicted as phishing are actually phishing.

Recall measures how many actual phishing URLs are successfully detected.

F1-score balances precision and recall. It was selected as an important comparison metric because both false alarms and missed phishing URLs matter.

For security applications, recall is particularly important because failing to identify a phishing URL can expose users to threats.

## 6. Decision Threshold Selection

The decision threshold was evaluated using the validation dataset with the KNN (k=3) model.

A threshold of 0.30 was selected for a security-first approach.

At this threshold:
- False Positives: 12
- False Negatives: 3
- Precision: 0.8333
- Recall: 0.9524
- F1-score: 0.8889

This choice accepts additional false alarms to reduce missed phishing URLs.

## 7. Acceptable Security Errors

For a phishing detection system, false negatives are especially concerning because actual phishing URLs may go undetected.

The preferred approach is to tolerate some false positives rather than unnecessarily miss phishing threats. However, the acceptable false-positive rate should ultimately be decided according to the needs of the real-world application.

## 8. Data Leakage Prevention

The original evaluation script fitted StandardScaler on the complete dataset before splitting.

The corrected script:
- Removed duplicate URLs before splitting.
- Used stratified train-test splitting.
- Used a Pipeline to fit the scaler only on training data.

The original script reported 95.24% accuracy, while the corrected script reported 93.10%. The difference cannot be attributed to one correction alone because multiple changes were made.

## 9. Dataset Limitations

- The dataset contains duplicate records, which required removal.
- It may not represent all phishing techniques found in real-world URLs.
- The model uses manually extracted URL features rather than webpage content.
- New phishing techniques may differ from patterns learned during training.
- Performance on this dataset does not guarantee performance on future real-world URLs.

## 10. Conclusion

The project demonstrated how machine learning can help identify phishing URLs using numerical URL features.

Random Forest achieved the highest mean F1-score in cross-validation. The threshold experiment demonstrated the trade-off between false positives and false negatives.

The project also highlighted the importance of preventing data leakage, handling duplicate records, and selecting evaluation metrics appropriate for security applications.
