Project Overview
This project implements a Machine Learning-based Disease Prediction System using Logistic Regression. It analyzes patient health information and predicts a binary classification result based on five input parameters.

The system takes patient details such as height, weight, age, glucose level, and blood pressure as input and predicts whether a possible disease indicator is detected.

This project demonstrates the practical implementation of supervised machine learning using Python and Scikit-learn.

🎯 Project Objectives
Develop a basic disease prediction system using Machine Learning.

Implement Logistic Regression for binary classification.

Analyze multiple patient health parameters.

Train and test a machine learning model.

Evaluate model performance using accuracy.

Predict results for new patient information.

🛠️ Technologies Used
Python

Scikit-learn

Logistic Regression

Machine Learning

Jupyter Notebook / VS Code

📊 Dataset Information
The project uses a sample dataset containing 22 patient records.

Input Feature	Description
Height	Patient height (cm)
Weight	Patient weight (kg)
Age	Patient age (years)
Glucose	Glucose level
Blood Pressure	Blood pressure reading
Target Variable:

0 – No Disease Predicted

1 – Possible Disease Detected

⚙️ Machine Learning Algorithm
Logistic Regression

Logistic Regression is a supervised machine learning algorithm used for classification problems. It predicts the probability of an input belonging to a particular class using the sigmoid function.

In this project, it is used to classify patient information into two categories (0 and 1).

🔄 Project Workflow
Import required Python libraries.

Create the patient dataset.

Separate input features and target labels.

Split the dataset into training and testing sets.

Train the Logistic Regression model.

Evaluate model accuracy.

Get patient details from the user.

Predict the classification result.

Display the prediction.

💻 Installation and Execution
Step 1: Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL
Step 2: Navigate to the Project Folder

cd Disease-Prediction
Step 3: Install Required Libraries

pip install scikit-learn
Step 4: Run the Python Program

python main.py
🖥️ Sample Input
Enter height: 170
Enter weight: 75
Enter age: 35
Enter glucose level: 100
Enter blood pressure: 80
📌 Sample Output
PATIENT DETAILS

Accuracy: Model-dependent

No Disease Predicted
Note: The sample output is illustrative. Actual predictions depend on the trained model and dataset.

🚀 Future Enhancements
Use a larger and clinically validated dataset.

Implement Random Forest and Decision Tree algorithms.

Develop a web application using Flask or Streamlit.

Integrate a MySQL database.

Add data visualization and performance metrics.

Improve model evaluation using precision, recall, and F1-score.

📚 Learning Outcomes
Through this project, I gained practical knowledge of:

Supervised Machine Learning

Logistic Regression

Dataset Preparation

Train-Test Splitting

Model Training and Evaluation

Classification and Prediction using Python

👨‍💻 Author
Sandhiya 

Machine Learning | Python | Data Analytics

⚠️ Disclaimer
This is an educational machine learning project developed using a small sample dataset. It is not a medically validated diagnostic tool and should not be used for actual medical decisions.

⭐ Support
If you find this project useful, consider giving this repository a ⭐ star!

