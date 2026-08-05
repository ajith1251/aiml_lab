import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier, KNeighborsRegressor
from sklearn.metrics import (
    accuracy_score,
    mean_squared_error,
    ConfusionMatrixDisplay
)

# =====================================================
# ENGINEERING STUDENT DATASET
# =====================================================

# Features:
# [Engineering Maths, Physics, Programming]

X = [
    [85,90,88],
    [78,72,80],
    [92,95,94],
    [35,40,38],
    [50,55,52],
    [65,70,68],
    [30,28,35],
    [88,85,90],
    [75,78,80],
    [45,50,48],
    [60,62,58],
    [95,93,97],
    [55,60,57],
    [25,30,28],
    [82,79,84]
]

# =====================================================
# CLASSIFICATION TARGET
# 1 = Pass
# 0 = Fail
# =====================================================

y_class = [
    1,1,1,
    0,0,1,
    0,1,1,
    0,1,1,
    1,0,1
]

class_names = ["Fail", "Pass"]

# =====================================================
# REGRESSION TARGET
# Final Semester Marks
# =====================================================

y_reg = [
    88,
    77,
    95,
    40,
    53,
    68,
    30,
    89,
    78,
    48,
    60,
    96,
    57,
    28,
    82
]

# =====================================================
# SPLIT DATASET
# =====================================================

X_train, X_test, y_train_class, y_test_class = train_test_split(
    X,
    y_class,
    test_size=0.2,
    random_state=42
)

_, _, y_train_reg, y_test_reg = train_test_split(
    X,
    y_reg,
    test_size=0.2,
    random_state=42
)

# =====================================================
# KNN CLASSIFICATION
# =====================================================

classifier = KNeighborsClassifier(n_neighbors=3)

classifier.fit(X_train, y_train_class)

class_prediction = classifier.predict(X_test)

print("=" * 60)
print("           KNN CLASSIFICATION")
print("=" * 60)

for actual, predicted in zip(y_test_class, class_prediction):
    print(
        "Actual:",
        class_names[actual],
        "| Predicted:",
        class_names[predicted]
    )

accuracy = accuracy_score(y_test_class, class_prediction)

print("\nClassification Accuracy = {:.2f}%".format(accuracy * 100))

# =====================================================
# KNN REGRESSION
# =====================================================

regressor = KNeighborsRegressor(n_neighbors=3)

regressor.fit(X_train, y_train_reg)

reg_prediction = regressor.predict(X_test)

print("\n")
print("=" * 60)
print("             KNN REGRESSION")
print("=" * 60)

for actual, predicted in zip(y_test_reg, reg_prediction):
    print(
        "Actual Marks:",
        actual,
        "| Predicted:",
        round(predicted,2)
    )

mse = mean_squared_error(y_test_reg, reg_prediction)

print("\nMean Squared Error =", round(mse,2))

# =====================================================
# NEW STUDENT PREDICTION
# =====================================================

new_student = [[80,82,79]]

predicted_class = classifier.predict(new_student)

predicted_marks = regressor.predict(new_student)

print("\n")
print("=" * 60)
print("         NEW STUDENT PREDICTION")
print("=" * 60)

print("Engineering Maths :", new_student[0][0])
print("Physics           :", new_student[0][1])
print("Programming       :", new_student[0][2])

print("\nPredicted Result  :", class_names[predicted_class[0]])
print("Predicted Marks   :", round(predicted_marks[0],2))

# =====================================================
# PLOT 1
# CLASSIFICATION SCATTER
# =====================================================

plt.figure(figsize=(8,6))

for i in range(len(X)):

    if y_class[i] == 1:

        plt.scatter(
            X[i][0],
            X[i][1],
            color="green",
            marker="o",
            s=120,
            label="Pass" if i == 0 else ""
        )

    else:

        plt.scatter(
            X[i][0],
            X[i][1],
            color="red",
            marker="x",
            s=120,
            label="Fail" if i == 3 else ""
        )

plt.title("Classification Dataset")

plt.xlabel("Engineering Maths Marks")

plt.ylabel("Physics Marks")

plt.legend()

plt.grid(True)

plt.show()

# =====================================================
# PLOT 2
# CONFUSION MATRIX
# =====================================================

ConfusionMatrixDisplay.from_predictions(
    y_test_class,
    class_prediction,
    display_labels=["Fail","Pass"],
    cmap="Blues"
)

plt.title("Confusion Matrix")

plt.show()

# =====================================================
# PLOT 3
# REGRESSION
# =====================================================

plt.figure(figsize=(8,6))

plt.plot(
    range(len(y_test_reg)),
    y_test_reg,
    marker="o",
    linewidth=3,
    label="Actual Marks"
)

plt.plot(
    range(len(reg_prediction)),
    reg_prediction,
    marker="s",
    linewidth=3,
    label="Predicted Marks"
)

plt.title("Actual vs Predicted Marks")

plt.xlabel("Student")

plt.ylabel("Marks")

plt.legend()

plt.grid(True)

plt.show()

# =====================================================
# PLOT 4
# BAR GRAPH
# =====================================================

subjects = [
    "Maths",
    "Physics",
    "Programming",
    "Predicted\nMarks"
]

values = [
    new_student[0][0],
    new_student[0][1],
    new_student[0][2],
    predicted_marks[0]
]

plt.figure(figsize=(8,5))

plt.bar(subjects, values)

plt.title("New Student Analysis")

plt.ylabel("Marks")

plt.ylim(0,100)

plt.grid(axis="y")

plt.show()

print("\n")
print("=" * 60)
print("PROGRAM COMPLETED SUCCESSFULLY")
print("=" * 60)