# AI Exercise 1 - Football Data Analysis
# International Football Results from 1872 to 2024
# Student submission

import pandas as pd
import matplotlib.pyplot as plt

# Loading the data
df = pd.read_csv('results.csv')
print("First few rows:")
print(df.head())

print("\n" + "="*60)
print("BASIC EXPLORATION")
print("="*60)

# Q1: How many matches?
print("\n1. Total matches in dataset")
print("Number of matches:", df.shape[0])
# shape gives us (rows, columns) so we take the first value

# Q2: Date range
print("\n2. Earliest and latest dates")
df['date'] = pd.to_datetime(df['date'])  # convert to datetime first
print("Earliest:", df['date'].min())
print("Latest:", df['date'].max())

# Q3: Unique countries
print("\n3. How many unique countries")
# need to check both home and away columns since a team might only play home or away
home_teams = set(df['home_team'].unique())
away_teams = set(df['away_team'].unique())
all_teams = home_teams.union(away_teams)
print("Unique countries:", len(all_teams))

# Q4: Most frequent home team
print("\n4. Most frequent home team")
home_counts = df['home_team'].value_counts()
print("Top 5 home teams:")
print(home_counts.head())
print("\nMost frequent:", home_counts.index[0])

print("\n" + "="*60)
print("GOALS ANALYSIS")
print("="*60)

# Create total_goals column
df['total_goals'] = df['home_score'] + df['away_score']

# Q5: Average goals
print("\n5. Average goals per match")
avg = df['total_goals'].mean()
print(f"Average: {avg:.2f} goals per match")

# Q6: Highest scoring match
print("\n6. Highest scoring match")
max_idx = df['total_goals'].idxmax()
match = df.loc[max_idx]
print(f"Match: {match['home_team']} vs {match['away_team']}")
print(f"Score: {match['home_score']}-{match['away_score']}")
print(f"Total goals: {match['total_goals']}")
print(f"Date: {match['date']}")

# Q7: Home vs away goals
print("\n7. Home vs Away goals comparison")
home_goals = df['home_score'].sum()
away_goals = df['away_score'].sum()
print(f"Total home goals: {home_goals}")
print(f"Total away goals: {away_goals}")
print(f"Difference: {home_goals - away_goals}")
print("More goals are scored at home!")

# Q8: Most common total goals
print("\n8. Most common total goals")
goal_counts = df['total_goals'].value_counts()
print("Distribution:")
print(goal_counts.head(10))
print(f"\nMost common: {goal_counts.index[0]} goals")

print("\n" + "="*60)
print("MATCH RESULTS")
print("="*60)

# Create result column
def match_result(row):
    if row['home_score'] > row['away_score']:
        return 'Home Win'
    elif row['home_score'] < row['away_score']:
        return 'Away Win'
    else:
        return 'Draw'

df['result'] = df.apply(match_result, axis=1)

# Q9: Home win percentage
print("\n9. Percentage of home wins")
results = df['result'].value_counts()
print(results)
home_wins = results['Home Win']
total = len(df)
pct = (home_wins / total) * 100
print(f"\nHome win percentage: {pct:.2f}%")

# Q10: Home advantage?
print("\n10. Does home advantage exist?")
print("Looking at the data:")
print(f"  Home wins: {results['Home Win']} ({(results['Home Win']/total*100):.1f}%)")
print(f"  Away wins: {results['Away Win']} ({(results['Away Win']/total*100):.1f}%)")
print(f"  Draws: {results['Draw']} ({(results['Draw']/total*100):.1f}%)")
print("\nYes, home advantage definitely exists!")
print("Home teams win much more often than away teams.")
print("Also home teams score more goals on average.")

# Q11: Country with most wins
print("\n11. Country with most wins")
# count wins when team is home
home_wins_by_team = df[df['result'] == 'Home Win']['home_team'].value_counts()
# count wins when team is away
away_wins_by_team = df[df['result'] == 'Away Win']['away_team'].value_counts()

# combine them
teams_list = list(all_teams)
win_counts = {}
for team in teams_list:
    home_w = home_wins_by_team.get(team, 0)
    away_w = away_wins_by_team.get(team, 0)
    win_counts[team] = home_w + away_w

# sort by wins
sorted_wins = sorted(win_counts.items(), key=lambda x: x[1], reverse=True)
print("\nTop 10 countries by total wins:")
for i, (team, wins) in enumerate(sorted_wins[:10], 1):
    print(f"{i}. {team}: {wins} wins")

print("\n" + "="*60)
print("VISUALIZATIONS")
print("="*60)

# Create plots
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('International Football Analysis', fontsize=14, fontweight='bold')

# 1. Histogram of goals
axes[0,0].hist(df['total_goals'], bins=15, color='blue', edgecolor='black')
axes[0,0].set_xlabel('Goals per Match')
axes[0,0].set_ylabel('Frequency')
axes[0,0].set_title('Distribution of Goals Per Match')
axes[0,0].axvline(avg, color='red', linestyle='--', label=f'Mean={avg:.2f}')
axes[0,0].legend()

# 2. Match outcomes bar chart
axes[0,1].bar(results.index, results.values, color=['green', 'red', 'gray'])
axes[0,1].set_xlabel('Result')
axes[0,1].set_ylabel('Number of Matches')
axes[0,1].set_title('Match Outcomes')
# add percentages
for i, (result, count) in enumerate(results.items()):
    p = count/total*100
    axes[0,1].text(i, count, f'{p:.1f}%', ha='center', va='bottom')

# 3. Top 10 winners
top10 = sorted_wins[:10]
teams = [t[0] for t in top10]
wins = [t[1] for t in top10]
axes[1,0].barh(teams, wins, color='steelblue')
axes[1,0].set_xlabel('Total Wins')
axes[1,0].set_title('Top 10 Countries by Wins')
axes[1,0].invert_yaxis()

# 4. Home vs away comparison  
categories = ['Home', 'Away']
goal_totals = [home_goals, away_goals]
axes[1,1].bar(categories, goal_totals, color=['green', 'orange'])
axes[1,1].set_ylabel('Total Goals')
axes[1,1].set_title('Home vs Away Goals')
for i, v in enumerate(goal_totals):
    axes[1,1].text(i, v, str(v), ha='center', va='bottom')

plt.tight_layout()
plt.savefig('analysis_plots.png', dpi=200)
print("\nPlots saved as 'analysis_plots.png'")

# Summary
print("\n" + "="*60)
print("SUMMARY")
print("="*60)
print(f"Total matches analyzed: {len(df)}")
print(f"Countries involved: {len(all_teams)}")
print(f"Average goals per match: {avg:.2f}")
print(f"Home advantage confirmed: Home teams win {pct:.1f}% of matches")
print(f"Top country: {sorted_wins[0][0]} with {sorted_wins[0][1]} wins")
print("\nAnalysis complete!")
