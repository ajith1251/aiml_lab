"""A simple academic Python program using K-Nearest Neighbors (KNN) to classify the Iris dataset and print both correct and wrong predictions is shown below.
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# Load Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Train KNN model
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

# Predict
pred = model.predict(X_test)

# Print results
for actual, predicted in zip(y_test, pred):
    if actual == predicted:
        print(f"Correct -> Actual: {iris.target_names[actual]}, Predicted: {iris.target_names[predicted]}")
    else:
        print(f"Wrong -> Actual: {iris.target_names[actual]}, Predicted: {iris.target_names[predicted]}")
Description:
Loads the Iris dataset.
Splits it into training (70%) and testing (30%) data.
Trains a KNN classifier with k = 3.
Predicts the test data.
Prints Correct predictions and Wrong predictions by comparing the actual and predicted class names.



Explanation of the KNN Iris Classification Code
Import Libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
load_iris() loads the built-in Iris dataset.
train_test_split() divides the dataset into training and testing sets.
KNeighborsClassifier creates the K-Nearest Neighbors (KNN) model.
Load the Dataset
iris = load_iris()
X = iris.data
y = iris.target
X contains the flower features:
Sepal length
Sepal width
Petal length
Petal width
y contains the class labels:
0 → Setosa
1 → Versicolor
2 → Virginica
Split the Data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)
test_size=0.3 means:
70% data is used for training.
30% data is used for testing.
random_state=42 ensures the same split every time the program runs.
Create and Train the KNN Model
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)
n_neighbors=3 means the algorithm looks at the 3 nearest neighbors.
fit() trains the model using the training data.
Make Predictions
pred = model.predict(X_test)
The trained model predicts the class of each test sample.
Compare Actual and Predicted Values
for actual, predicted in zip(y_test, pred):
zip() pairs each actual label with its predicted label.
Print Correct and Wrong Predictions
if actual == predicted:
    print(f"Correct -> Actual: {iris.target_names[actual]}, Predicted: {iris.target_names[predicted]}")
else:
    print(f"Wrong -> Actual: {iris.target_names[actual]}, Predicted: {iris.target_names[predicted]}")
If the predicted class matches the actual class, it prints Correct.
Otherwise, it prints Wrong.
iris.target_names converts numeric labels (0, 1, 2) into flower names (Setosa, Versicolor, Virginica).
Summary
Load the Iris dataset.
Split it into training and testing data.
Train a KNN model with k = 3.
Predict the test samples.
Compare predictions with actual labels. """