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


#initialize every attribute from dataset in its own list (all are ints apart from oldpeak)
file = open("Data/heart_cleaned.csv", "r").readlines()
for line in file:
    line = line.strip("\n")
    line = line.split(",")
    if line[0] == "age":
        pass
    else: #Everything in its own list incase other variables need to be plotted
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

def Histogram(plotVariable, xLabel, yLabel = "Patients", title = "Histogram"):
    fig, ax = plt.subplots()             # Create a figure containing a single Axes.
    ax.hist(plotVariable, cumulative=True)  # Plot some data on the Axes.
    ax.set_title(title)
    ax.set_xlabel(xLabel)
    ax.set_ylabel(yLabel)
    plt.show() 

Histogram(cholesterol, "Serum cholesterol [mg/dl]", title = "Patient Blood Cholesterol [mg/dl]") #closing this window then proceeds to the next histogram

Histogram(maximum_heart_rate, "Max Heart Rate")
