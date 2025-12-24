import csv
import random

# Y2K fashion item examples
items = [
    "Low-rise jeans", "Cargo pants", "Mini skirt", "Velour tracksuit", "Butterfly top",
    "Platform sandals", "Crop top", "Halter top", "Chain belt", "Choker necklace",
    "Denim jacket", "Baggy hoodie", "Ringer tee", "Tube top", "Flared pants",
    "Cargo skirt", "Baguette bag", "Tinted sunglasses", "Frosted lip gloss", "Logo tees"
]

categories = {
    "Low-rise jeans": "Bottom",
    "Cargo pants": "Bottom",
    "Mini skirt": "Bottom",
    "Velour tracksuit": "Top",
    "Butterfly top": "Top",
    "Platform sandals": "Shoe",
    "Crop top": "Top",
    "Halter top": "Top",
    "Chain belt": "Accessory",
    "Choker necklace": "Accessory",
    "Denim jacket": "Top",
    "Baggy hoodie": "Top",
    "Ringer tee": "Top",
    "Tube top": "Top",
    "Flared pants": "Bottom",
    "Cargo skirt": "Bottom",
    "Baguette bag": "Accessory",
    "Tinted sunglasses": "Accessory",
    "Frosted lip gloss": "Accessory",
    "Logo tees": "Top"
}

subcategories = {
    "Top": ["Crop Top", "Halter Top", "Ringer Tee", "Tube Top", "Velour Top", "Denim Jacket", "Baggy Hoodie"],
    "Bottom": ["Low-rise Jeans", "Cargo Pants", "Mini Skirt", "Flared Pants", "Cargo Skirt"],
    "Accessory": ["Chain Belt", "Choker Necklace", "Baguette Bag", "Tinted Sunglasses", "Logo Belt"],
    "Shoe": ["Platform Sandals", "Chunky Sneakers"]
}

colors = ["Baby Blue", "Hot Pink", "Neon Green", "Silver", "White", "Black", "Yellow", "Purple", "Pastel Pink", "Orange"]

resurgence_status = ["Classic", "Returning Trend", "New Trend"]

# Generate CSV
with open("y2k_fashion_trends.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Item Name", "Category", "Subcategory", "Color", "Year Observed",
        "Hype Score", "Social Media Mentions", "Luxury Brand Adoption",
        "Resurgence Status", "Predicted 2026 Popularity", "Moodboard Image URL"
    ])
    
    for _ in range(120):
        item = random.choice(items)
        category = categories[item]
        subcategory = random.choice(subcategories[category])
        color = random.choice(colors)
        year_observed = random.randint(2020, 2025)
        hype_score = random.randint(3, 10)
        social_media_mentions = random.randint(500, 10000)
        luxury_brand_adoption = random.choice(["Yes", "No"])
        resurgence = random.choice(resurgence_status)
        predicted_popularity = min(10, max(1, hype_score + random.randint(-2, 2)))
        moodboard_url = ""  # optional, placeholder
        
        writer.writerow([
            item, category, subcategory, color, year_observed,
            hype_score, social_media_mentions, luxury_brand_adoption,
            resurgence, predicted_popularity, moodboard_url
        ])

print("CSV created with enhanced Y2K fashion trend entries.")
