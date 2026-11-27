# Spam SMS Detection

## About the Project

This project is developed as part of the **CodSoft Machine Learning Virtual Internship – Task 4**.

It uses Machine Learning and Natural Language Processing (NLP) to classify SMS messages as **Spam** or **Ham (Legitimate)**.

## Dataset

- Dataset: SMS Spam Collection
- Total messages: 5,169
- Ham messages: 4,516
- Spam messages: 653

The dataset was cleaned by selecting the required columns and removing duplicate messages.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

## Machine Learning Techniques

- **TF-IDF Vectorization:** Converts text messages into numerical features.
- **Multinomial Naive Bayes:** Classifies messages as Spam or Ham.
- **Train-Test Split:** Splits the dataset into training and testing sets.
- **Model Evaluation:** Uses accuracy, precision, recall, F1-score and a confusion matrix.

## Model Performance

- **Accuracy:** 96.62%
- **Ham Precision:** 0.96
- **Spam Precision:** 0.99
- **Ham Recall:** 1.00
- **Spam Recall:** 0.74
- **Ham F1-score:** 0.98
- **Spam F1-score:** 0.85

## How to Run

1. Clone the repository:

   git clone https://github.com/Abitha0312/CODSOFT_TASK4.git

2. Open the project folder:

   cd CODSOFT_TASK4

3. Install the required libraries:

   pip install -r requirements.txt

4. Run the program:

   python spam_detection.py

## Project Structure

    CODSOFT_TASK4/
    ├── spam_detection.py
    ├── spam.csv
    ├── requirements.txt
    └── README.md

## Internship Details

- **Organization:** CodSoft
- **Domain:** Machine Learning
- **Task:** Task 4 – Spam SMS Detection