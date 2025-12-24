import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV
df = pd.read_csv("y2k_fashion_trends.csv")

# Define colors for categories
category_colors = {
    "Top": "hotpink",
    "Bottom": "skyblue",
    "Accessory": "gold",
    "Shoe": "plum"
}

# -------------------------
# 1. Top 10 predicted 2026 items
# -------------------------
top_items = df.groupby("Item Name")["Predicted 2026 Popularity"].mean().sort_values(ascending=False).head(10)
top_items_colors = [category_colors[df[df["Item Name"]==item]["Category"].iloc[0]] for item in top_items.index]

plt.figure(figsize=(10,6))
bars = plt.bar(top_items.index, top_items.values, color=top_items_colors)
plt.title("Top 10 Predicted Y2K Fashion Items for 2026", fontsize=16)
plt.ylabel("Predicted Popularity (1-10)")
plt.xticks(rotation=45, ha="right")

# Add value labels on top of bars
for bar, val in zip(bars, top_items.values):
    plt.text(bar.get_x() + bar.get_width()/2, val + 0.1, f"{val:.1f}", ha='center', va='bottom', fontsize=10)

plt.tight_layout()
plt.show()

# -------------------------
# 2. Category Breakdown
# -------------------------
category_counts = df["Category"].value_counts()
plt.figure(figsize=(6,6))
colors = [category_colors[cat] for cat in category_counts.index]
category_counts.plot(kind="pie", autopct="%1.1f%%", colors=colors, startangle=90)
plt.title("Category Distribution of Y2K Items", fontsize=16)
plt.ylabel("")
plt.tight_layout()
plt.show()

# -------------------------
# 3. Color Trend Prediction
# -------------------------
top_colors = df.groupby("Color")["Predicted 2026 Popularity"].mean().sort_values(ascending=False).head(10)
# Map bar color to actual color name (approximate)
color_mapping = {
    "Baby Blue": "#89CFF0",
    "Hot Pink": "#FF69B4",
    "Neon Green": "#39FF14",
    "Silver": "#C0C0C0",
    "White": "#FFFFFF",
    "Black": "#000000",
    "Yellow": "#FFFF00",
    "Purple": "#800080",
    "Pastel Pink": "#FFD1DC",
    "Orange": "#FFA500"
}
bar_colors = [color_mapping.get(color, "grey") for color in top_colors.index]

plt.figure(figsize=(10,6))
bars = plt.bar(top_colors.index, top_colors.values, color=bar_colors)
plt.title("Top 10 Predicted Colors for Y2K Trends in 2026", fontsize=16)
plt.ylabel("Predicted Popularity")
plt.xticks(rotation=45, ha="right")
for bar, val in zip(bars, top_colors.values):
    plt.text(bar.get_x() + bar.get_width()/2, val + 0.1, f"{val:.1f}", ha='center', va='bottom', fontsize=10)
plt.tight_layout()
plt.show()

# -------------------------
# 4. Popularity Growth Over Time (top 5 items)
# -------------------------
top5_items = df.groupby("Item Name")["Predicted 2026 Popularity"].mean().sort_values(ascending=False).head(5).index
plt.figure(figsize=(10,6))

markers = {"Top": "o", "Bottom": "s", "Accessory": "^", "Shoe": "D"}

for item in top5_items:
    item_data = df[df["Item Name"]==item]
    yearly_avg = item_data.groupby("Year Observed")["Hype Score"].mean()
    category = df[df["Item Name"]==item]["Category"].iloc[0]
    plt.plot(yearly_avg.index, yearly_avg.values, marker=markers[category],
             color=category_colors[category], label=f"{item} ({category})")

plt.title("Popularity Growth of Top 5 Y2K Items (2020-2025)", fontsize=16)
plt.xlabel("Year Observed")
plt.ylabel("Average Hype Score")
plt.xticks(yearly_avg.index)
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

print("Analysis complete! Charts now clearly show trends, categories, and predicted popularity for 2026.")
