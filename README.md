# Spam SMS Detection

## About the Project

This project is developed as part of the **CodSoft Machine Learning Virtual Internship – Task 4**.

The aim is to build a Machine Learning model that classifies SMS messages as **Spam** or **Ham (Legitimate)** using Natural Language Processing (NLP).

## Dataset

- **Dataset:** SMS Spam Collection
- **Total messages after cleaning:** 5,169
- **Ham messages:** 4,516
- **Spam messages:** 653

The dataset is cleaned by selecting the required columns and removing duplicate messages.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

## Machine Learning Techniques

- **TF-IDF Vectorization:** Converts text messages into numerical features.
- **Multinomial Naive Bayes:** Classifies messages as spam or legitimate.
- **Train-Test Split:** Divides the dataset into training and testing data.
- **Evaluation:** Uses accuracy, precision, recall, F1-score, and a confusion matrix.

## Project Workflow

1. Load the SMS dataset.
2. Clean the dataset and remove duplicate messages.
3. Convert labels into numerical values.
4. Split the dataset into training and testing sets.
5. Convert messages into TF-IDF features.
6. Train the Multinomial Naive Bayes model.
7. Predict whether messages are spam or legitimate.
8. Evaluate the model performance.

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd CODSOFT_TASK4
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Python file

```bash
python spam_detection.py
```

## Model Performance

The model achieved the following results:

- **Accuracy:** 96.62%

### Classification Report

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Ham | 0.96 | 1.00 | 0.98 | 903 |
| Spam | 0.99 | 0.74 | 0.85 | 131 |
| **Overall Accuracy** | | | **0.97** | **1,034** |
| Macro Average | 0.98 | 0.87 | 0.91 | 1,034 |
| Weighted Average | 0.97 | 0.97 | 0.96 | 1,034 |

A confusion matrix is also generated when the program runs.

## Project Structure

```text
CODSOFT_TASK4/
│
├── spam_detection.py
├── spam.csv
├── requirements.txt
└── README.md
```

## Internship

- **Organization:** CodSoft
- **Domain:** Machine Learning
- **Task:** Task 4 – Spam SMS Detection