import pandas as pd
import seaborn as sns

"""
8.3 Text Data Cleaning
Load a real dataset with a text column (taxis dataset from seaborn: 'pickup_zone', 'dropoff_zone', 'payment').
(a) Strip whitespace, fix casing.
(b) Extract tokens using str.split.
(c) Flag rows containing specific keywords with str.contains.
(d) Extract structured data from strings using str.extract with regex.
(e) Count word frequency using Series.value_counts after str.split explosion.
"""
raw = sns.load_dataset("taxis").dropna(subset=["pickup_zone"]).head(30).copy()

# Add a realistic messy product/order text column alongside pickup_zone
df = pd.DataFrame({
    "raw_zone": "  " + raw["pickup_zone"].str.upper() + "   ",
    "order_text": [
        "  Order #101: Wireless Mouse [SKU-112]  ",
        "order #102: gaming keyboard [SKU-204] ",
        "  ORDER #103: USB-C Cable [SKU-309]",
        "Order #104: Wireless Headset [SKU-415]  ",
        "  order #105: Mechanical Keyboard [SKU-518]"
    ] * 6
})

# (a) Strip whitespace, fix casing
df["clean_zone"] = df["raw_zone"].str.strip().str.title()
df["clean_order"] = df["order_text"].str.strip().str.title()
print("Cleaned text:\n", df[["clean_zone", "clean_order"]].head())

# (b) Extract tokens using str.split
df["tokens"] = df["clean_zone"].str.split()
print("\nTokens:\n", df[["clean_zone", "tokens"]].head())

# (c) Flag rows containing specific keywords with str.contains
df["has_wireless_or_keyboard"] = df["clean_order"].str.contains(
    "Wireless|Keyboard", case=False, regex=True
)
print("\nKeyword flags:\n", df[["clean_order", "has_wireless_or_keyboard"]].head())

# (d) Extract structured data from strings using str.extract with regex
df["order_num"] = df["clean_order"].str.extract(r"#(\d+)")
df["sku_code"] = df["clean_order"].str.extract(r"\[(Sku-\d+)\]")
print("\nExtracted structured fields:\n", df[["clean_order", "order_num", "sku_code"]].head())

# (e) Count word frequency using Series.value_counts after str.split explosion
words = df["clean_zone"].str.lower().str.split().explode()
word_counts = words.value_counts()
print("\nTop 10 word frequencies:\n", word_counts.head(10))
