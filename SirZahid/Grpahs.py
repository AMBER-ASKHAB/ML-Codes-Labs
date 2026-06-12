#===========================  GROUPED BAR GRAPH
import numpy as np
import matplotlib.pyplot as plt

# Data
categories = ['A', 'B', 'C', 'D', 'E']
values1 = [23, 45, 56, 78, 32]
values2 = [40, 35, 60, 55, 25]
values3 = [30, 50, 45, 70, 40]
# Plot
x = np.arange(len(categories))
width = 0.25

fig, ax = plt.subplots()
rects1 = ax.bar(x - width/2, values1, width, label='Group 1')
ax.bar(x,         values3, width, label='Group 2')
rects2 = ax.bar(x + width/2, values2, width, label='Group 3')

ax.set_xlabel('Categories')
ax.set_ylabel('Values')
ax.set_title('Grouped Bar Graph')
ax.set_xticks(x)
ax.set_xticklabels(categories)
ax.legend()

plt.show()

#===========================
import matplotlib.pyplot as plt

# Data
categories = ['A', 'B', 'C', 'D', 'E']
values1 = [23, 45, 56, 78, 32]
values2 = [40, 35, 60, 55, 25]

# Plot
plt.bar(categories, values1, label='Group 1')
plt.bar(categories, values2, bottom=values1, label='Group 2')
plt.xlabel('Categories')
plt.ylabel('Values')
plt.title('Stacked Bar Graph')
plt.legend()
plt.show()

#========================= coloured bar graph
import matplotlib.pyplot as plt

# Data
categories = ['A', 'B', 'C', 'D', 'E']
values = [23, 45, 56, 78, 32]
colors = ['red', 'blue', 'green', 'orange', 'purple']

# Plot
plt.bar(categories, values, color=colors)
plt.xlabel('Categories')
plt.ylabel('Values')
plt.title('Colored Bar Graph')
plt.show()

#======================== LINE GRAPH
import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 35]

# Plot
plt.plot(x, y)
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Simple Line Graph')
plt.show()
#======================= Line Graph with multiple lines
import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y1 = [10, 20, 25, 30, 35]
y2 = [15, 18, 22, 27, 32]

# Plot
plt.plot(x, y1, label='Line 1')
plt.plot(x, y2, label='Line 2')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Line Graph with Multiple Lines')
plt.legend()
plt.show()
#=======================
import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 35]

# Plot
plt.plot(x, y, marker='o')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Line Graph with Markers')
plt.show()
'''
'.'	Point / pixel	tiny dot
','	Pixel	smallest dot
'o'	Circle	default circle
'v'	Triangle down	▼
'^'	Triangle up	▲
'<'	Triangle left	◀
'>'	Triangle right	▶
'1'	Tripod down	⬇️ with stem
'2'	Tripod up	⬆️
'3'	Tripod left	⬅️
'4'	Tripod right	➡️
's'	Square	■
'p'	Pentagon	⬟
'*'	Star	★
'h'	Hexagon1	⬡
'H'	Hexagon2	⬢
'+'	Plus	+
'x'	X	×
'D'	Diamond	◆
'd'	Thin diamond	◇
`'	'`	Vertical line
'_'	Horizontal line	―

'''
#======================= Line Graph with Customization
import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 35]

# Plot
plt.plot(x, y, color='green', linestyle='--', marker='o', markersize=8)
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Line Graph with Customization')
plt.show()

#=======================Pie Chart
import matplotlib.pyplot as plt

# Data
labels = ['A', 'B', 'C', 'D']
sizes = [15, 30, 45, 10]

# Plot
plt.pie(sizes, labels=labels, autopct='%1.1f%%')
plt.title('Simple Pie Chart')
plt.show()

#=======================Exploded Pie Chart
import matplotlib.pyplot as plt

# Data
labels = ['A', 'B', 'C', 'D']
sizes = [15, 30, 45, 10]
explode = (0, 0.1, 0, 0)  # "explode" the 2nd slice (B)

# Plot
plt.pie(sizes, explode=explode, labels=labels, autopct='%1.1f%%')
plt.title('Exploded Pie Chart')
plt.show()

#======================= Pie Chart with Custom Colors
import matplotlib.pyplot as plt

# Data
labels = ['A', 'B', 'C', 'D']
sizes = [15, 30, 45, 10]
colors = ['red', 'blue', 'green', 'orange']

# Plot
plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%')
plt.title('Pie Chart with Custom Colors')
plt.show()

#=======================Nested Pie Chart
import matplotlib.pyplot as plt

# Data
labels_outer = ['Group 1', 'Group 2']
sizes_outer = [60, 40]
labels_inner = ['A', 'B', 'C', 'D']
sizes_inner = [20, 15, 25, 40]

# Plot
fig, ax = plt.subplots()
ax.pie(sizes_outer, labels=labels_outer, radius=1.2)
ax.pie(sizes_inner, labels=labels_inner, radius=0.7)
plt.title('Nested Pie Chart')
plt.show()


#======================= Simple Scatter Plot
import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [10, 15, 20, 25, 30]

# Plot
plt.scatter(x, y)
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Simple Scatter Plot')
plt.show()

#=======================Scatter Plot with Different Colors and Sizes
import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [10, 15, 20, 25, 30]
sizes = [100, 200, 300, 400, 500]
colors = ['red', 'blue', 'green', 'orange', 'purple']

# Plot
plt.scatter(x, y, s=sizes, c=colors, alpha=0.5)
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Scatter Plot with Different Colors and Sizes')
plt.show()

#=======================Scatter Plot with Regression Line
import matplotlib.pyplot as plt
import numpy as np

# Data
x = [1, 2, 3, 4, 5]
y = [10, 15, 20, 25, 30]

# Fit a linear regression line
slope, intercept = np.polyfit(x, y, 1)
fit_line = [slope * i + intercept for i in x]

# Plot
plt.scatter(x, y)
plt.plot(x, fit_line, color='red')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Scatter Plot with Regression Line')
plt.show()

#=======================Scatter Plot with Annotation
import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [10, 15, 20, 25, 30]

# Plot
plt.scatter(x, y)
for i, txt in enumerate(y):
    plt.annotate(txt, (x[i], y[i]))
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Scatter Plot with Annotation')
plt.show()

#=======================Histogram

import matplotlib.pyplot as plt
import numpy as np

# Data
data = np.random.normal(loc=0, scale=1, size=1000)

# Plot
plt.hist(data, bins=30)
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.title('Simple Histogram')
plt.show()
'''What is Bin?

In histograms, bins represent intervals into which the data range is divided. Each bin corresponds to a specific range of values, and the height of the bar within each bin represents the 
frequency or count of data points falling within that range. 
Choosing an appropriate number of bins is crucial as it determines the granularity
of the histogram; too few bins may oversimplify the data distribution, while too many bins may introduce noise or obscure underlying patterns. Adjusting the bin size allows for a balance between capturing important details of the data distribution and maintaining clarity in visualization.
'''

#=======================Histogram with Custom Bins
import matplotlib.pyplot as plt
import numpy as np

# Data
data = np.random.normal(loc=0, scale=1, size=1000)

# Plot
plt.hist(data, bins=[-3, -2, -1, 0, 1, 2, 3])
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.title('Histogram with Custom Bins')
plt.show()


#=======================Overlayed Histograms
import matplotlib.pyplot as plt
import numpy as np

# Data
data1 = np.random.normal(loc=0, scale=1, size=1000)
data2 = np.random.normal(loc=2, scale=1, size=1000)

# Plot
plt.hist(data1, bins=30, alpha=0.5, label='Data 1')
plt.hist(data2, bins=30, alpha=0.5, label='Data 2')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.title('Overlayed Histograms')
plt.legend()
plt.show()

#=======================Histogram with Density Plot
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Data
data = np.random.normal(loc=0, scale=1, size=1000)

# Plot : kde = Kernel Density Estimation
sns.histplot(data, kde=True)
plt.xlabel('Value')
plt.ylabel('Density')
plt.title('Histogram with Density Plot')
plt.show()

'''
Choosing the Right Graph 
A Practical + Intuition-Based Guide
Choosing the correct visualization is not cosmetic. it directly affects interpretation, insight, and decision-making. The same data shown with the wrong chart can lead to wrong conclusions.

1. Bar Chart
Use when: Comparing values across discrete categories.
Key idea:
•	Each bar represents a category
•	Height/length = magnitude
•	Categories have no inherent order (unless you impose one)
Typical Examples
•	Sales by region (Asia, Europe, America)
•	Number of students per department
•	Average salary by job title
Variants
•	Vertical bar chart → default
•	Horizontal bar chart → better for:
o	Long category names
o	Many categories
🔹 NLP Example
•	Number of documents per class in AG News Dataset
(World, Sports, Business, Sci/Tech)
•	Count of positive vs negative reviews in IMDb Reviews
🔹 Computer Vision Example
•	Number of images per class in MNIST (digits 0–9)
•	Image count per category in ImageNet (dog, cat, car, etc.)

2. Stacked Bar Chart
Use when:
You want to compare totals across categories and show sub-category composition.
Key idea:
•	Total bar height = total value
•	Each segment = part of the whole
Examples
•	Total sales per region, split by product type
•	Student strength per department, split by gender
⚠️ Warning
•	Hard to compare individual segments across bars
•	If comparison of sub-categories is important → use grouped bar chart
🔹 NLP Example
•	Total tweets per topic, split by sentiment
(Positive / Negative / Neutral)
🔹 Vision Example
•	Images per dataset split into Train / Validation / Test

3. Line Chart
Use when: Showing trends over time or ordered sequences.
Key idea:
•	Focus is on change, direction, and rate
•	X-axis must be continuous or ordered
Examples
•	Stock prices over months
•	Daily website traffic
•	Temperature changes
Rule of Thumb
 If your x-axis is time → start with a line chart
🔹 NLP Example
•	Training vs validation loss over epochs
•	Accuracy improvement during fine-tuning of BERT
🔹 Vision Example
•	CNN accuracy over epochs
•	FPS (frames/sec) vs training iterations

4. Scatter Plot
Use when: Exploring relationships between two continuous variables.
Key idea:
Reveals:
•	Correlation
•	Clusters
•	Outliers
Examples
•	Height vs weight
•	Ad spend vs revenue
Advanced
•	Add color → third variable (class, category)
•	Add size → fourth variable
🔹 NLP Example
•	Sentence length vs prediction confidence
•	TF-IDF score vs classification probability
🔹 Vision Example
•	Object size vs detection confidence
•	Brightness vs classification accuracy

5. Histogram
Use when: Understanding the distribution of a single continuous variable.
Key idea:
•	X-axis = numeric ranges (bins)
•	Y-axis = frequency or density
•	Shows shape of data
Examples
•	Exam score distribution
•	Age distribution
•	Transaction amount distribution
Answers questions like:
•	Is data normal or skewed?
•	Are there multiple peaks?
•	Are there outliers?

🔴 Bar Chart vs Histogram (Most Confusing Part)
Feature	Bar Chart	Histogram
Data type	Categorical	Continuous
X-axis	Labels (A, B, C)	Numeric ranges (0–10, 10–20)
Bar spacing	Gaps	No gaps
Meaning	Compare categories	Understand distribution
🔹 NLP Example
•	Bar chart: Number of documents per class
•	Histogram: Distribution of sentence lengths
🔹 Vision Example
•	Bar chart: Number of images per label
•	Histogram: Distribution of pixel intensities
 Rule to remember:
If you can name the x-axis values → Bar chart
If you can measure them → Histogram

6. Pie Chart / Donut Chart
Use when: Showing simple proportions (≤ 4–5 categories).
Key idea:
•	Emphasizes part-to-whole
Examples
•	Market share
•	Budget allocation
Why Data Scientists Avoid Them
•	Humans compare lengths better than angles
•	Poor for precise comparison
•	Impossible to compare across multiple pies
Better Alternative
✔ Bar chart
✔ Stacked bar chart
🔹 NLP Example (Rare but acceptable)
•	Proportion of languages in a small dataset

'''