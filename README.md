This program contains many machine learning concepts. For a presentation or viva, you should be able to explain every line, every function, and why it is used. Below is a detailed explanation.

Program Flow
Import Libraries
       │
       ▼
Create Dataset
       │
       ▼
Split Dataset
       │
       ▼
Train Classification Model
       │
       ▼
Predict Pass/Fail
       │
       ▼
Calculate Accuracy
       │
       ▼
Train Regression Model
       │
       ▼
Predict Marks
       │
       ▼
Calculate Error
       │
       ▼
Predict New Student
       │
       ▼
Generate Graphs
1. Import Libraries
import matplotlib.pyplot as plt
What is matplotlib?

Matplotlib is a Python library used to draw graphs.

Examples

Bar Chart
Scatter Plot
Line Graph
Pie Chart
Histogram

We use

plt

instead of writing

matplotlib.pyplot

every time.

from sklearn.model_selection import train_test_split
What is sklearn?

Scikit-learn is one of the most popular Machine Learning libraries.

It contains

Classification algorithms
Regression algorithms
Clustering
Data preprocessing
Evaluation metrics
train_test_split()

Purpose

Splits dataset into

Training Data

Testing Data

Example

Suppose

15 students

80%

↓

12 students

20%

↓

3 students

Training teaches the model.

Testing checks the model.

from sklearn.neighbors import KNeighborsClassifier

This imports the

KNN Classification algorithm.

Purpose

Predict

Pass

Fail
from sklearn.neighbors import KNeighborsRegressor

This imports

KNN Regression.

Purpose

Predict

Marks

Salary

Temperature

Price
from sklearn.metrics import accuracy_score

Accuracy tells

How many predictions are correct.

Formula

Accuracy=
Total
Correct
	​

×100

Example

10 students

9 correct

1 wrong

Accuracy

90%

mean_squared_error

Used only in

Regression.

Formula

MSE=
N
∑(Actual−Predicted)
2
	​


Smaller MSE

↓

Better model.

ConfusionMatrixDisplay

Creates

Confusion Matrix.

Example

	Pred Pass	Pred Fail
Actual Pass	5	1
Actual Fail	0	4
2. Creating Dataset
X = [
[85,90,88],
...
]

This is called

Features

or

Independent Variables.

Each row

↓

One Student

Each column

↓

One Subject

Column	Meaning
0	Engineering Maths
1	Physics
2	Programming

Example

[85,90,88]

Means

Maths = 85

Physics = 90

Programming = 88

3. Classification Target
y_class

Target

Dependent Variable

Output

1

0

Meaning

1

↓

Pass

0

↓

Fail

The computer learns

Marks

↓

Pass/Fail

4. Regression Target
y_reg

Now

Output changes.

Instead of

Pass

Fail

Output

↓

Marks

Example

95

82

57

40

Now

Machine predicts

Marks

instead of

Category.

5. Class Names
class_names=["Fail","Pass"]

Computer understands

0

1

Humans understand

Fail

Pass

So

class_names[1]

↓

Pass

6. train_test_split()
X_train

X_test

y_train_class

y_test_class

Meaning

Variable	Meaning
X_train	Training Features
X_test	Testing Features
y_train_class	Training Output
y_test_class	Testing Output
test_size=0.2

Means

20%

Testing

80%

Training

random_state=42

Every time

Same students selected.

Without this

Every run

Different students.

Results change.

7. Creating Classifier
classifier=KNeighborsClassifier(
n_neighbors=3)

Creates

KNN model.

K=3

Algorithm always checks

3 nearest students.

8. Training
classifier.fit(
X_train,
y_train_class)

What does fit mean?

Training.

Unlike Neural Networks,

KNN

does NOT learn equations.

Instead

Stores

Training dataset.

Think

Teacher memorizes

12 students.

Later

Compares

New student

with

those 12 students.

9. Prediction
classifier.predict(X_test)

Steps

Student arrives

↓

Distance calculated

↓

Nearest 3 students found

↓

Voting

↓

Prediction.

10. Accuracy
accuracy_score(
y_test_class,
class_prediction
)

Compares

Actual

↓

Predicted

Formula

Accuracy=
Total
Correct
	​

×100
11. KNN Regression
regressor=KNeighborsRegressor(
n_neighbors=3)

Difference

Classifier

↓

Predict

Pass/Fail

Regressor

↓

Predict

Marks

12. Training Regression
regressor.fit(
X_train,
y_train_reg
)

Stores

Training marks

for comparison.

13. Regression Prediction
reg_prediction=
regressor.predict(
X_test)

Instead of

Voting

KNN Regression

Finds

Nearest 3 students

↓

Takes Average

Example

Nearest marks

75

80

85

Average

3
75+80+85
	​

=80

Prediction

80

14. Mean Squared Error
mean_squared_error()

Measures

Prediction Error.

Suppose

Actual

90

Prediction

85

Difference

5

Square

25

Repeat

Average

↓

MSE

Smaller

↓

Better.

15. New Student
new_student=[[80,82,79]]

Means

One student

Maths

80

Physics

82

Programming

79

classifier.predict()

Predicts

Pass/Fail

regressor.predict()

Predicts

Marks

16. Scatter Plot
plt.scatter()

Scatter plot

Each dot

↓

One student.

Green

↓

Pass

Red

↓

Fail

X-axis

↓

Maths

Y-axis

↓

Physics

Purpose

Visualize

Student groups.

17. plt.figure()
plt.figure(
figsize=(8,6))

Creates

Window

8 inches

×

6 inches

18. plt.scatter()
plt.scatter(
x,
y)

Draws

One point.

color="green"

Green dot.

marker="o"

Circle.

marker="x"

Cross.

s=120

Point size.

label="Pass"

Legend.

19. Grid
plt.grid(True)

Shows

Background lines.

Makes graph readable.

20. Legend
plt.legend()

Shows

Green

↓

Pass

Red

↓

Fail

21. Confusion Matrix
ConfusionMatrixDisplay

Example

	Pred Pass	Pred Fail
Actual Pass	5	1
Actual Fail	0	4

Meaning

5

Correct Pass

1

Wrong

4

Correct Fail

22. Line Plot
plt.plot()

Draws

Lines.

Blue

↓

Actual

Orange

↓

Predicted

If

Lines overlap

↓

Excellent model.

23. Bar Graph
plt.bar()

Shows

Maths

Physics

Programming

Predicted Marks

Easy comparison.

24. plt.show()
plt.show()

Displays

Current graph.

Without it

No graph appears.

25. K = 3 (Most Important Concept)

When

KNeighborsClassifier(
n_neighbors=3)

Suppose

New Student

80

82

79

Nearest Students

Student	Distance	Result
A	2.5	Pass
B	3.1	Pass
C	4.0	Fail

Votes

Pass = 2

Fail = 1

Prediction

PASS

Regression

Nearest Students

Student	Marks
A	80
B	82
C	84

Average

3
80+82+84
	​

=82

Prediction

82

Complete Viva Summary
Concept	Explanation
Scikit-learn	Python library for machine learning algorithms.
Matplotlib	Library used to create graphs and visualizations.
Features (X)	Input variables (Maths, Physics, Programming marks).
Target (y)	Output variable (Pass/Fail or Final Marks).
Classification	Predicts a category (Pass or Fail).
Regression	Predicts a continuous numerical value (Final Marks).
train_test_split()	Splits data into training and testing sets.
fit()	Trains the model (stores training data in KNN).
predict()	Predicts results for unseen data.
K = 3	Uses the three nearest neighbors to make a prediction.
Accuracy	Percentage of correct classification predictions.
Mean Squared Error (MSE)	Average squared error between actual and predicted regression values.
Scatter Plot	Visualizes Pass vs Fail students.
Confusion Matrix	Shows correct and incorrect classification predictions.
Line Plot	Compares actual marks with predicted marks.
Bar Chart	Displays a new student's marks and predicted final marks.
