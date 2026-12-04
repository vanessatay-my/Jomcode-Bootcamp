# # WORKED EXAMPLE 1 : Post field types
title = "Hello"
views = 12
published = True
image_path = None
print(type(title).__name__)
print(title)
print(type(views).__name__)
print(views)
print(type(published).__name__)
print(published)
print(type(image_path).__name__)

# # WORKED EXAMPLE 2: Size and precedence
size_bytes = 1_500_000
size_mb = size_bytes / 1_000_000
print(size_mb)
print (size_mb*4)
print(2 + 3 * 4)
print((2 + 3) * 4)
print(23 // 5, 23 % 5)
print(20 // 5, 20 % 5)

# # WORKED EXAMPLE 3: Clean and preview text
title = " My  Story "
clean_title = title.strip()
print(clean_title)
print(clean_title[:5])
print("Go"[:5])
print(f"{clean_title}: {len(clean_title)} characters")

title = " About Us "
clean_title = title.strip()
print(clean_title)
print(clean_title[:3])
print("Hey"[:5])
print(f"{clean_title}: {len(clean_title)} characters") 

# # WORKED EXAMPLE 4:  Known-valid input conversion
first = "12"
second = "8"
print(first + second)
total = int(first) + int(second)
print(total)
print(f"{total} posts published")

first = "20"
second = "5"
third = "5"
print(first + second + third)
total = int(first) + int(second) + int(third)
print(total)
print(f"{total} pictures viewed")

# # EXERCISE 1: Post-summary
title = " Our  Home  "
clean_title = title.strip()
print(clean_title[:5])

first = 12
second = 8
views = int(first) + int(second)
print(views)
print(f"{clean_title[:5]}: {views} views")

published = False
image_path = None
print(published)
print(type(published).__name__)
print(image_path)
print("Go"[:5])

# # EXERCISE 2: File size report
email = " Ada@Example.COM "
clean_email = email.strip().lower()
print(clean_email)

size_bytes = 2_500_000
size_mb =size_bytes / 1_000_000
print(size_mb)

title = " My  story "
clean_title = title.strip()
print(clean_title)

