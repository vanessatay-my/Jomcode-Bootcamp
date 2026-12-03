# # WORKED EXAMPLE 1: A list of titles
titles = ["Hello", "Learning"]
titles.append("Launch")
print(titles[0])
print(titles[-1])
print(len(titles))

# # WORKED EXAMPLE 2: A post dictionary
post = {"id": "p1", "title": "Hello"}
post["title"] = "Updated"
print(post["title"])
print(post.get("image_path"))
print("title" in post)

# # WORKED EXAMPLE 3: Tuples and unique authors
dimensions = (640, 480)
width, height = dimensions
authors = {"Ada", "Lin", "Ada"}
print(width, height)
print(sorted(authors))

dimensions = (640, 480)
width, height = dimensions
authors = {"Ada", "Lin", "Tor"}
print(width, height)
print(sorted(authors))

# # WORKED EXAMPLE 4: Copies and shared references
post = {"title": "Original"}
alias = post
copy = post.copy()
alias["title"] = "Changed"
print(post["title"])
print(copy["title"])



