# Lab 01 – Sentiment Analysis Using Machine Learning

## Objective
Develop a traditional machine learning pipeline
to classify text reviews as positive or negative.

## Tools and Technologies
- Python
- Pandas and NumPy
- Scikit-learn
- NLTK
- Matplotlib and Seaborn

## Dataset
The dataset contains 3,000 labelled reviews
from Amazon, IMDb and Yelp.

After preprocessing and duplicate removal,
2,968 reviews remained.

- Training samples: 2,374
- Testing samples: 594

## Implementation
- Dataset loading
- Text preprocessing
- Exploratory data analysis
- Train-test splitting
- Bag-of-Words vectorization
- TF-IDF vectorization
- Logistic Regression
- Linear Support Vector Machine
- Performance evaluation
- Confusion matrix visualization
- Sentiment prediction on new sentences

## Model Performance

| Model | Accuracy | F1 Score |
|---|---:|---:|
| Logistic Regression (BoW) | 80.3% | 0.799 |
| Linear SVM (BoW) | 81.0% | 0.809 |
| Logistic Regression (TF-IDF) | 82.5% | 0.823 |

## Observations
Logistic Regression with TF-IDF achieved the
highest recorded accuracy.

Traditional machine learning models performed
reasonably well on sentiment classification.
However, negation and mixed sentiment remained
challenging.

## Practical Evidence
The results folder contains:
- Data visualization
- Word frequency analysis
- Confusion matrix
- Model evaluation results
- Model comparison
- Sentiment prediction outputs

## Limitations
- Limited dataset size
- Difficulty understanding context
- Difficulty identifying negation and sarcasm
- Limited understanding of mixed sentiment

## Future Improvements
- Use larger datasets.
- Optimize model hyperparameters.
- Explore transformer-based sentiment analysis.

## Learning Outcomes
This lab developed practical knowledge of text
preprocessing, feature extraction, machine
learning classification and model evaluation.