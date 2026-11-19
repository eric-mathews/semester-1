import pandas
import matplotlib as plt
import seaborn as sns

data = pandas.read_csv("lifestyle_data.csv")


# What data type is `data` as output from the `read_csv()` method?
#print(type(data))==> returned DataFrame

# For each of the following pieces of information, try and use pandas to find the answer from the dataset in 'data'
# - You can open the csv file to see what data is available.
# - Use the pandas documentation to explore functions that you can use.
# - Leave your code under the comments.

# Find the total number of students ==> 2000 rows.

# Find the mean average GPA of the students

# Find the standard deviation of how much sleep students get per day

# Find the maximum amount of study hours per day
print(data.describe().round(2))

# Sort the students by social hours per day ascending (lowest -> highest)
data_social_desc_sorted = data.sort_values("Social_Hours_Per_Day",ascending=False)

# Add a column 'Total_hours' which adds together all the Hours_Per_Day columns into one
data["Total_hours"]=data[]
# Filter all students with a 'high' stress level, and all the students with a 'low' stress level.
data[data["Stress_level"].isin(["high","low"])]
# Can you work out whether having a higher stress level leads to a higher GPA?
data["GPA"].corr(data["Stress_level"])

sns.heatmap(data["GPA"].corr(data["Stress_level"]),anot=True,cmap="coolwarm",center=0)
plt.title("Correlation Matrix")
plt.show()