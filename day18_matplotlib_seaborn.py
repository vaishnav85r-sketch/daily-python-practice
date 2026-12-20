"""
Day 18 - matplotlib + seaborn: bar chart, line plot, heatmap, max lookup
Date: 2026-12-20 (IST)

Exercise: a district hospital logs mean pulse rate (bpm) for four wards at four
times of day, rows = wards, columns = 08:00, 12:00, 16:00, 20:00.
1. bar chart of each ward's mean pulse, with title and axis labels
2. line plot of all four wards' hourly values on one figure, with a legend
3. seaborn heatmap of the 4x4 grid with annot and cmap
4. print the ward with the highest mean pulse, and the ward + hour of the
   single highest reading

Output:
Highest mean ward: W2 96.0
Highest reading: 101 at W2 16:00
"""

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
wards = np.array(["W1", "W2", "W3", "W4"])
time = ["08:00", "12:00", "16:00", "20:00"]
pulse = np.array([[78, 84, 88, 81],
                  [92, 96, 101, 95],
                  [70, 72, 74, 71],
                  [85, 90, 94, 88]])
plt.figure(figsize = (4,3))
mean_pulse_bpm = np.array(pulse).mean(axis = 1)
plt.bar(wards, mean_pulse_bpm)
plt.xlabel("wards")
plt.ylabel("Mean pulse bpm")
plt.title("Pulse readings")
plt.show()

plt.figure(figsize = (5,3))
for i in range(4):
  plt.plot(time, pulse[i], marker = "o", label = wards[i])
plt.title("Hourly pulse by ward")
plt.xlabel("Time")
plt.ylabel("Pulse (bpm)")
plt.legend()
plt.show()

sns.heatmap(pulse, annot = True, cmap = "coolwarm",
            xticklabels = time, yticklabels = wards)
plt.show()

top = list(mean_pulse_bpm).index(max(mean_pulse_bpm))
print("Highest mean ward:", wards[top], mean_pulse_bpm[top])
pos = np.unravel_index(np.argmax(pulse), pulse.shape)
print("Highest reading:", pulse[pos], "at", wards[pos[0]], time[pos[1]])
