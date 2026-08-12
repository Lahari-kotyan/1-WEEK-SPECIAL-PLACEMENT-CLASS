import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,classification_report
df=pd.read_csv("logistic_data.csv")
# print(df)

# Distribution count calculate
# print(df.groupby("Pass")['Pass'].count())

# prepare the independent variable

# Independent Variable
X=df[['Hours_Studied','Attendance']]
# dependent Variable/Target
y=df['Pass']

# split the data into training set and test set
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.1,random_state=42)

# Logistic Regression model
model=LogisticRegression()

# Training process
model.fit(X_train,y_train)
# test data
print(X_test)
result=model.predict(X_test)
print(result)

# Accuracy Score 
print(f"Accuracy Score:  {accuracy_score(y_test,result)}")

# Classification Report
print(classification_report(y_test,result))
