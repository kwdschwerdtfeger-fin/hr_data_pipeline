1) Which file appears to represent the most active period? Explain using at least two metrics. Consider that this is a 30 year old participant and compare your output to the column titled "Target HR Zone 50-85%" within this link: https://www.heart.org/en/healthy-living/fitness/fitness-basics/target-heart-rates
# phase1.txt has an Average of 87.3 and a Median of 88.5, which are the highest out of all phases. This implies the highest level of activity.
# The target HR Zone 50-85% for men age 30 is 95-162 bpm.

2) Which file had the **poorest** data quality? How do you know?
# phase0.txt has the poorest quality data because it contained the greatest number of malformed values.

3) Suppose one heart-rate file contains the following cleaned values: `68, 70, 71, 72, 72, 73, 74, 75, 180`. The value 180 was recorded during a sensor glitch.

a) Calculate the range of this dataset.
# 180 - 68 = 112
# Range is 112

b) Explain how the extreme value affects the range.
# Excluding 180
# 75 - 68 = 7
# Range is 7

c) Identify a different statistic that would better represent the typical variability of the dataset. Why would this measure be better?
# Calculating the interquartile range. This would eliminate outliers and give a better representation of the typical varaibility of the dataset.