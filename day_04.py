import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import streamlit as st

# load data set
df = pd.read_csv("experience_salary.csv")

X = df[["YearsExperience"]]
y = df[["Salary"]]



model = LinearRegression()
model.fit(X, y)

st.title("Salary Prediction based on experience")
st.write("Enter your years of experience to predict your salary: ")

years_input = st.number_input("Years of experience", min_value=0, max_value=50, value=0, step=1)

if years_input:
    st.write(years_input)

predicted_salary = model.predict([[years_input]])
st.success(f"Predicted Salary: {round(predicted_salary[0][0])}")

st.subheader("Regression Line")

fig, ax = plt.subplots()
ax.scatter(X, y, color="blue", label="Actual Data")
ax.plot(X, model.predict(X), color="red", label="Regression line")
ax.set_xlabel("Years of experience")
ax.set_ylabel("Salary")
ax.set_title("Salary vs Experience")
ax.legend()
ax.grid(True)
fig.tight_layout()
st.pyplot(fig)