import pandas as pd

df = pd.read_csv("tested.csv")

# Task 1: Clean messy names from tested.csv (strip, title-case, split first and last name)
a = pd.DataFrame({"raw_name": df["Name"].head(10)})
a["clean_name"] = a["raw_name"].str.strip().str.replace(r"\s+", " ", regex=True).str.title()
parts = a["clean_name"].str.split(" ", n=1, expand=True)
a["first_name"] = parts[0]
a["last_name"] = parts[1]
print(a)

# Task 2: Extract first 2 chars, middle 4 chars, and last 2 chars from Ticket in tested.csv
b = pd.DataFrame({"ticket": df["Ticket"].head(10)})
b["category"] = b["ticket"].str[:2]
b["id"] = b["ticket"].str[2:6]
b["suffix"] = b["ticket"].str[-2:]
print("\nTicket parts:\n", b)

# Task 3: Find passengers in tested.csv whose Name contains 'Mr' or 'Mrs' and count each group
has_mr = df["Name"].str.contains(r"\bMr\b", regex=True, na=False)
has_mrs = df["Name"].str.contains(r"\bMrs\b", regex=True, na=False)

print("\nCount with 'Mr':", has_mr.sum())
print("Count with 'Mrs':", has_mrs.sum())

# Task 4: Extract cabin deck letter from Cabin in tested.csv using str.extract with a regex group
cabins = pd.DataFrame({"cabin": df["Cabin"].dropna().head(10)})
cabins["deck"] = cabins["cabin"].str.extract(r"([A-Za-z]+)")
print("\nCabin deck letters:\n", cabins)