import matplotlib.pyplot as plt
import numpy as np

Age = []
Sex = []
chest_pain_type = []
resting_bp = []
cholesterol = []
fasting_blood_sugar = []
resting_ecg = []
maximum_heart_rate = []
exercise_induced_angine = []
oldpeak = []
slope = []
major_vessels = []
thal = []
target = []


file = open("heart_cleaned.csv", "r").readlines()
for line in file:
    line = line.strip("\n")
    line = line.split(",")
    if line[0] == "age":
        pass
    else:
        Age.append(int(line[0]))
        Sex.append(int(line[1]))
        chest_pain_type.append(int(line[2]))
        resting_bp.append(int(line[3]))
        cholesterol.append(int(line[4]))
        fasting_blood_sugar.append(int(line[5]))
        resting_ecg.append(int(line[6]))
        maximum_heart_rate.append(int(line[7]))
        exercise_induced_angine.append(int(line[8]))
        oldpeak.append(float(line[9]))
        slope.append(int(line[10]))
        major_vessels.append(int(line[11]))
        thal.append(int(line[12]))
        target.append(int(line[13]))
fig, ax = plt.subplots()             # Create a figure containing a single Axes.
ax.hist(cholesterol, cumulative=True)  # Plot some data on the Axes.
ax.set_xlabel('Serum cholesterol [mg/dl]')
ax.set_ylabel('Patients')
plt.show() 