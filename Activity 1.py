import seaborn as sns
import matplotlib.pyplot as plt 
#Part 1: Bar plot and count plot
df = sns.load_dataset('tips')
df=df.dropna()
print(df.head())
print(df.info())
sns.barplot(x='day', y='total_bill', hue='sex', data=df)
plt.title('Average Total bill per day by gender')
plt.xlabel('Day')
plt.ylabel('Average Bill($)')
plt.show()
sns.countplot(x='day', hue='sex', data=df)
plt.title('Number of Diners per day by gender')
plt.xlabel('Day')
plt.ylabel('Count')
plt.show()

#Part 2: Box plot, Strip plot and Swarm plot
sns.boxplot(x='day', y='total_bill', data=df)
plt.title('Spread of Total bill per day')
plt.xlabel('Day')
plt.ylabel('Total Bill($)')
plt.show()
sns.stripplot(x='day', y='total_bill', data=df, jitter=True)
plt.title('Every bill amount per day(stripplot)')
plt.xlabel('Day')
plt.ylabel('Total bill($)')
plt.show()
sns.swarmplot(x='day', y='total_bill', data=df)
plt.title('Every bill amount per day (Swarm plot)')
plt.xlabel('Day')
plt.ylabel('Total Bill($)')
plt.show()

#Part 3: Joint Plot
sns.jointplot(x='total_bill', y='tip', data=df)
plt.suptitle('Total bill vs tip', y=1.02)
plt.show()

sns.jointplot(x='total_bill', y='tip', data=df, kind='kde')
plt.suptitle('Total bill vs tip - KDE Joint Plot', y=1.02)
plt.show()

#Part 4: Pair plot
sns.pairplot(df[['total_bill', 'tip', 'size']])
plt.suptitle('Pair Plot - Bill, Tip and Party Size', y=1.02)
plt.show()

#Part 5: Point plot and lmplot
sns.pointplot(x='day', y='total_bill', hue='sex', data=df)
plt.title('Average Bill per Day by Gender')
plt.xlabel('Day')
plt.ylabel('Average Bill($)')
plt.show()

sns.lmplot(x='total_bill', y='tip', data=df)
plt.title('Total bill vs Tip - Trend Line')
plt.show()