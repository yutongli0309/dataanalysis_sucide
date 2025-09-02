# Author: Yutong Li
# Final Project
# This script analyze dataset regarding suicide
# Topic: Suicide in the US

# import needed libraries
import pandas as pd
import matplotlib.pyplot as plt

# reading file into panda dataframe
df = pd.read_csv('full_data.csv')

# ------ cleaning data: deleting unnecessary column ------
df = df.drop(columns=["Unnamed: 0", "police", "hispanic"])

#--------analyzing amount of death per intent----------
death_type = df["intent"].value_counts().sort_index()
print("\nNumber of Death per intent:")
print(death_type)

plt.figure(figsize = (10,5))
plt.pie(death_type, labels = death_type.index,labeldistance=1.1, autopct='%1.1f%%')
plt.legend(title = "Death Type")
plt.title('Percentage of Death per intent (2012-2014)')
plt.axis('equal')
plt.show()

# -------filter to only suicides-------
suicide_df = df[df["intent"] == "Suicide"]

# ---------age analysis--------
age_counts = suicide_df["age"].value_counts().sort_index()
print("\nNumber of suicides per age:")
print(age_counts.to_string())

#--------plotting suicide rates per age graph---------
plt.figure(figsize=(12, 6))
plt.bar(age_counts.index, age_counts.values)
plt.xlabel('Age')
plt.ylabel('Number of Suicides')
plt.title('Number of Suicides by Age (2012–2014)')
plt.tight_layout()
plt.show()

# --- yearly suicide trend ---
yearly_counts = suicide_df["year"].value_counts().sort_index()
print("\nSuicides per Year:")
print(yearly_counts)

plt.figure(figsize=(8,5))
plt.plot(yearly_counts.index, yearly_counts.values, marker='o')
plt.xlabel('Year')
plt.ylabel('Number of Suicides')
plt.title('Yearly Suicide Trend (2012–2014)')
plt.grid(True)
plt.tight_layout()
plt.show()

# --- monthly suicide trend per year ---

# group year and month
monthly_per_year = suicide_df.groupby(["year", "month"]).size().reset_index(name="count")

# create separate data for each year
monthly_2012 = monthly_per_year[monthly_per_year["year"] == 2012]
monthly_2013 = monthly_per_year[monthly_per_year["year"] == 2013]
monthly_2014 = monthly_per_year[monthly_per_year["year"] == 2014]

# plot each year
plt.figure(figsize=(10,6))
plt.plot(monthly_2012["month"], monthly_2012["count"], marker='o', label="2012")
plt.plot(monthly_2013["month"], monthly_2013["count"], marker='s', label="2013")
plt.plot(monthly_2014["month"], monthly_2014["count"], marker='^', label="2014")

plt.xlabel("Month")
plt.ylabel("Number of Suicides")
plt.title("Monthly Suicide Trend per Year (2012–2014)")
plt.xticks(ticks=range(1,13), labels=[ "Jan", "Feb", "Mar", "Apr", "May", "Jun","Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
plt.legend(title="Year")
plt.tight_layout()
plt.show()

#------education analysis-------
education_counts = suicide_df["education"].value_counts().sort_index()
print("\nsuicide per education:")
print(education_counts)

plt.figure(figsize=(12, 6))
plt.bar(education_counts.index, education_counts.values)
plt.xlabel('education')
plt.ylabel('Number of Suicides')
plt.title("Number of Suicides by Education Level (2012-2014)")
plt.tight_layout()
plt.show()

#-----calculating number of suicides per gender------
gender_counts = suicide_df["sex"].value_counts()
print("\nNumber of suicides per gender:")
print(gender_counts)

#-----plotting suicide rates per gender pie chart-----
plt.figure(figsize=(6, 6))
plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%', startangle=140)
plt.title('Suicides by Gender (2012–2014)')
plt.axis('equal')
plt.show()

#-----group by gender and race------
combo_counts = suicide_df.groupby(["sex", "race"]).size().sort_values(ascending=False)
print("\nList of suicide per gender and race:")
print(combo_counts)

# ---- count number of suicides per place ----
place_counts = suicide_df["place"].value_counts().sort_values(ascending=False)

# print the result
print("\nNumber of Suicides by Place:")
print(place_counts)

# plotting suicides by place
plt.figure(figsize=(10,6))
plt.bar(place_counts.index, place_counts.values)
plt.xlabel('Place')
plt.ylabel('Number of Suicides')
plt.title('Number of Suicides by Place (2012–2014)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



