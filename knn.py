from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# 1. Load Iris dataset
iris = load_iris()

X = iris.data       # Input features
y = iris.target     # Output classes

# 2. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Create KNN model
knn = KNeighborsClassifier(n_neighbors=3)

# 4. Train the model
knn.fit(X_train, y_train)

# 5. Predict test data
y_pred = knn.predict(X_test)

# 6. Print correct and wrong predictions
for actual, predicted in zip(y_test, y_pred):
    actual_name = iris.target_names[actual]
    predicted_name = iris.target_names[predicted]

    if actual == predicted:
        print("Actual:", actual_name,
              "| Predicted:", predicted_name,
              "| Correct")
    else:
        print("Actual:", actual_name,
              "| Predicted:", predicted_name,
              "| Wrong")

# 7. Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)
print("\nAccuracy:", accuracy * 100, "%")