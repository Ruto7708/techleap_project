# techleap_proje
🧩 TechLeap Apprenticeship – Django Project & Technical Assessment

Name: Pius Ruto
Date: 15th October 2025

This repository contains my Django project submission and detailed responses to the TechLeap Apprenticeship Assessment.
The Django app fetches user profile data from an API and displays it neatly using templates.

SECTION 1: Logic & Problem Solving (10 marks)
Question 1:

Write a function that returns the second-largest number in a given list of integers.

def second_largest(nums):
    unique_nums = list(set(nums))  # remove duplicates
    unique_nums.sort(reverse=True)
    return unique_nums[1] if len(unique_nums) >= 2 else None

# Example
print(second_largest([5, 1, 9, 3, 9, 7]))  # Output: 7


Explanation:

Convert the list to a set to remove duplicates.

Sort in descending order.

Return the element at index 1 (the second largest).

Handles duplicates safely (e.g., [9, 9, 7] returns 7).

Question 2:

Explain how you would optimize a page that loads too slowly. Mention at least three causes and how you’d fix each.

Cause	Fix / Optimization
1. Large unoptimized images	Compress images using tools like TinyPNG or WebP format; lazy-load below-the-fold images.
2. Too many HTTP requests	Combine/minify CSS & JS files, use caching/CDNs to reduce load time.
3. Inefficient backend queries	Use database indexing, pagination, and query optimization (e.g., Django select_related or prefetch_related).
4. No caching	Implement browser caching and server-side caching (e.g., Redis, Django cache framework).
SECTION 2: Web/Software Development (15 marks)
Question 3 (Front-End):

You are creating a simple profile page that fetches user data from an API (https://jsonplaceholder.typicode.com/users/1).

✅ Fetching and displaying user name & email (using plain JavaScript):
<!DOCTYPE html>
<html>
<head>
  <title>User Profile</title>
</head>
<body>
  <h2>User Profile</h2>
  <div id="profile">Loading...</div>

  <script>
    async function fetchProfile() {
      const container = document.getElementById("profile");
      try {
        const res = await fetch("https://jsonplaceholder.typicode.com/users/1");
        if (!res.ok) throw new Error("Failed to fetch");
        const user = await res.json();
        container.innerHTML = `
          <p><strong>Name:</strong> ${user.name}</p>
          <p><strong>Email:</strong> ${user.email}</p>
        `;
      } catch (err) {
        container.innerHTML = `<p style="color:red;">Error: ${err.message}</p>`;
      }
    }
    fetchProfile();
  </script>
</body>
</html>


Explanation:

fetch() retrieves JSON data asynchronously.

A loading message appears first.

If the API fails, an error message is shown.

Question 4 (Back-End / Logic):

A small store wants to calculate total sales from this dataset:

data = [
  {"item": "Pen", "price": 20, "quantity": 3},
  {"item": "Book", "price": 200, "quantity": 2},
  {"item": "Bag", "price": 800, "quantity": 1}
]

def total_revenue(items):
    return sum(i["price"] * i["quantity"] for i in items)

print("Total Revenue:", total_revenue(data))


Output:

Total Revenue: 1260


Explanation:
We multiply price × quantity for each product and sum the results using a generator expression for efficiency.

SECTION 3: Debugging & Reasoning (10 marks)
Question 5:

Given this code:

numbers = [1, 2, 3, 4, 5]
for i in range(len(numbers)):
    if i % 2 == 0:
        numbers.remove(i)
print(numbers)


What’s wrong with it?

The code removes the index value, not the actual number.

Modifying a list while iterating causes skipped elements and unpredictable results.

What will it output?

[2, 3, 5]


(Because indices shift during removal.)

Correct version (removing even numbers):

numbers = [1, 2, 3, 4, 5]
numbers = [n for n in numbers if n % 2 != 0]
print(numbers)  # Output: [1, 3, 5]

SECTION 4: Version Control & Collaboration (5 marks)
Question 6:

Explain how you would use Git to collaborate on a team project.

Workflow Example:

git clone https://github.com/team/project.git
git checkout -b feature-branch
# Make changes, commit, push, then open a Pull Request (PR)
git add .
git commit -m "Add new feature"
git push origin feature-branch


Common Git Command:
git pull — to fetch and merge the latest updates from teammates.

Problem Faced & Solution:

Problem: Merge conflicts after multiple team members pushed to the same file.

Solution: Use git pull --rebase and resolve conflicts manually before pushing again.
