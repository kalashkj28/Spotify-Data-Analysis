import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load all streaming history files into a single DataFrame
# Make sure to place your 'MyData' folder in the same directory as your script
# Or provide the full path to the files.
history_df = pd.read_json('StreamingHistory_music_0.json')
# If you have more files, load and append them:
# history1_df = pd.read_json('MyData/StreamingHistory1.json')
# history_df = history_df.append(history1_df)

print("Successfully loaded your streaming history!")


# Convert 'endTime' to datetime objects
history_df['endTime'] = pd.to_datetime(history_df['endTime'])

# Convert milliseconds played to minutes
history_df['minutesPlayed'] = history_df['msPlayed'] / 60000

# Extract the hour of the day
history_df['hour'] = history_df['endTime'].dt.hour

print("Data prepared for analysis.")

# Count plays for each artist
top_10_artists = history_df['artistName'].value_counts().head(10)

print("--- Your Top 10 Artists ---")
print(top_10_artists)

# Count plays for each track
top_10_tracks = history_df['trackName'].value_counts().head(10)

print("\n--- Your Top 10 Tracks ---")
print(top_10_tracks)

# Count plays for each hour of the day
listening_by_hour = history_df['hour'].value_counts().sort_index()

print("\n--- Your Listening by Hour ---")
print(listening_by_hour)




# Set the style for the plots
sns.set(style="whitegrid")

# Create the plot
plt.figure(figsize=(10, 6))
sns.barplot(x=top_10_artists.values, y=top_10_artists.index, palette="viridis")

# Add titles and labels
plt.title('My Top 10 Most Streamed Artists on Spotify', fontsize=16)
plt.xlabel('Number of Streams', fontsize=12)
plt.ylabel('Artist', fontsize=12)

# Show the plot
plt.tight_layout()
plt.show()


# Create the plot
plt.figure(figsize=(12, 6))
sns.lineplot(x=listening_by_hour.index, y=listening_by_hour.values, marker='o', color='purple')

# Add titles and labels
plt.title('My Spotify Listening by Hour of the Day', fontsize=16)
plt.xlabel('Hour of the Day (24-hour format)', fontsize=12)
plt.ylabel('Number of Streams', fontsize=12)
plt.xticks(range(24)) # Ensure all hours are shown on the x-axis
plt.grid(True)

# Show the plot
plt.tight_layout()
plt.show()