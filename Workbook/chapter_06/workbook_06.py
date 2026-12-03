# # WORKED EXAMPLE 1: Number each post
titles = ["Hello", "Launch"]
for number, title in enumerate(titles, start=1):
    print(f"{number}. {title}")

titles = ["Hello", "Launch", "About Us", "Our Home"]
for number, title in enumerate(titles, start=50):
    print(f"{number}. {title}")

# # WORKED EXAMPLE 2: Filter and transform
posts = [{"title": "Hello", "views": 2},
         {"title": "Launch", "views": 12}]
popular = [p["title"].upper() for p in posts
           if p["views"] >= 10]
print(popular)

posts = [{"title": "Okay", "views": 2},
         {"title": "Good", "views": 12},
         {"title": "Amazing", "views": 22}]
popular = [p["title"].lower() for p in posts
           if p["views"] >= 20]
print(popular)

# # WORKED EXAMPLE 3: A bounded while loop
attempt = 0
while attempt < 3:
    attempt += 1
    print(f"Attempt {attempt}")

# # WORKED EXAMPLE 4: Totals and early exit
views = [3, 0, 7]
total = 0
for value in views:
    total += value
print(total)
for value in views:
    if value == 0:
        print("Unviewed post found")
        break

views = [3, 0, 7, 10]
total = 0
for value in views:
    total += value
print(total)
for value in views:
    if value == 5:
        print("Unviewed post found")
        break

# EXERCISE 1: Search titles
search_titles = ["Home", "About"]