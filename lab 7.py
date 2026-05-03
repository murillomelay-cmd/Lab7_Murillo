import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.animation import FuncAnimation, PillowWriter
import os

# =========================
# STUDENT INFO
# =========================
student_name = "Melanie Murillo"
student_id = "TUPM-25-0141"

id_num = int(student_id[-3:])

color_bar = f"#{(id_num * 7) % 256:02x}{(id_num * 3) % 256:02x}{(id_num * 5) % 256:02x}"
color_line = f"#{(id_num * 2) % 256:02x}{(id_num * 9) % 256:02x}{(id_num * 4) % 256:02x}"
cmap_color = "coolwarm"

# =========================
# LOAD DATA
# =========================
df = pd.read_csv(r"data\spotify_top_1000_tracks.csv", encoding="utf-8")

# Create needed columns safely
if 'duration_ms' in df.columns:
    df['duration_min'] = df['duration_ms'] / 60000

if 'release_date' in df.columns:
    df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
    df['year'] = df['release_date'].dt.year

df = df.dropna(subset=['duration_min', 'year', 'popularity'])

# =========================
# 1. LONGEST TRACKS
# =========================
top10_longest = df.nlargest(10, 'duration_min')

print("\nTOP 10 LONGEST TRACKS")
print(top10_longest[['track_name', 'artist', 'duration_min']])

plt.figure(figsize=(10, 6))
plt.barh(top10_longest['track_name'], top10_longest['duration_min'], color=color_bar)
plt.xlabel("Duration (minutes)")
plt.title(f"{student_name} ({student_id})\nTop 10 Longest Tracks")
plt.gca().invert_yaxis()
plt.grid(True, linestyle='--', alpha=0.3)
plt.show()

# =========================
# 2. SONG RELEASE TREND
# =========================
yearly_counts = df.groupby('year').size()
cumulative = yearly_counts.cumsum()

plt.figure(figsize=(10, 6))

plt.bar(yearly_counts.index, yearly_counts.values, color=color_bar, alpha=0.6, label="Yearly Count")
plt.plot(cumulative.index, cumulative.values, color=color_line, marker='o', label="Cumulative")

plt.title(f"{student_name} ({student_id})\nSong Release Trend")
plt.xlabel("Year")
plt.ylabel("Number of Songs")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.3)
plt.show()

# =========================
# 3. ANIMATED HEXBIN
# =========================
fig, ax = plt.subplots(figsize=(8, 6))

years = sorted(df['year'].dropna().unique())

def animate(i):
    ax.clear()
    year_data = df[df['year'] <= years[i]]

    ax.hexbin(
        year_data['duration_min'],
        year_data['popularity'],
        gridsize=25,
        cmap=cmap_color,
        alpha=0.8
    )

    ax.set_title(f"{student_name} ({student_id})\nHexbin Evolution up to {years[i]}")
    ax.set_xlabel("Duration (min)")
    ax.set_ylabel("Popularity")

ani = FuncAnimation(fig, animate, frames=len(years), interval=300)

gif_path = os.path.abspath("spotify_hexbin.gif")
ani.save(gif_path, writer=PillowWriter(fps=5))

plt.close(fig)

print(f"\nAnimation saved at: {gif_path}")