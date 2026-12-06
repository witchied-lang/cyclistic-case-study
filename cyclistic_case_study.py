# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 14:04:38 2026

@author: witch
##move exls file to pandas
"""
import pandas as pd

file_path = r"C:\Users\witch\OneDrive\Documents\2019 Divvy Trips info.xlsx"
df = pd.read_excel(file_path)
print(df.head())

print(df.columns.tolist())
#See all 18 column names

#count riders from each group customers and subscribers

print(df['usertype'].value_counts())

#find how long each ride is


#find day of week each tend to ride
print(df.groupby(['usertype', 'day_of_week']).size())

#find where they end their ride


#where they start out at
 print(df[df['usertype'] == 'Customer']['from_station_name'].value_counts().head(10))
 print(df[df['usertype'] == 'Subscriber']['from_station_name'].value_counts().head())
           
 #make chart
import matplotlib.pyplot as plt
df.groupby(['usertype', 'day_of_week']).size().unstack(0).plot(kind='bar')
plt.show    