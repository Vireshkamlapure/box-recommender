## AI Tool Used

* Google Gemini
* 
---

# How I Used AI

I used AI as a learning assistant and mentor rather than asking it to generate the complete project in one response. The project was built incrementally by discussing the architecture first and then implementing one file at a time. I reviewed the generated code, typed it manually, tested every step locally, and made changes where necessary before moving to the next stage.

---

# Prompts Used

The major prompts I used during development included:

1. Analyze the assignment and explain the requirements before writing code.
2. Design the project architecture and database schema.
3. Review the proposed architecture and simplify it for a fresher-level Django assignment.
4. Provide commands to set up the Django project and virtual environment.
5. Generate `models.py` and explain each model.
6. Generate `admin.py` and explain the admin customizations.
7. Implement the box recommendation logic in `services.py`.
8. Create the API using `views.py` and configure URL routing.
9. Explain how to test the API using Django Shell and `curl`.
10. Generate beginner-friendly unit tests.
11. Review the completed project and suggest improvements.
12. Help prepare project documentation.

---

# Output Accepted

I accepted the following suggestions from AI:

* Overall Django project structure.
* Database models (`Product`, `Box`, `Order`, and `OrderItem`).
* Separating the box recommendation algorithm into `services.py`.
* Registering models in Django Admin.
* API implementation using plain Django views.
* URL routing.
* Unit test structure.
* Suggestions for project documentation.

---

# Output Modified

I modified several AI suggestions before using them:

* Simplified the project to keep it appropriate for a fresher-level assignment.
* Reduced unnecessary architectural complexity.
* Adjusted prompts to generate one file at a time instead of the entire project.
* Updated setup commands to work on macOS instead of Windows.
* Modified API testing commands from PowerShell (`Invoke-WebRequest`) to `curl`.
* Changed some names, comments, formatting, and explanations to improve readability.
* Verified and adjusted generated code based on actual execution results.

---

# Output Rejected

I chose not to use some AI suggestions because they were unnecessary for this assignment, including:

* Django REST Framework (plain Django views were sufficient).
* Overly complex project architecture.
* Advanced optimization discussions that were outside the scope of a fresher assignment.
* Additional abstractions that would increase project complexity without improving the assignment requirements.

---

# Mistakes Identified

While developing the project, I identified and corrected a few issues:

* Some AI responses became more advanced than required for a beginner Django assignment.
* Initial testing examples were written for Windows PowerShell and had to be adapted for macOS.
* A few implementation details were simplified after reviewing the assignment requirements to keep the solution clean and maintainable.

---

# Verification Steps

I verified the project throughout development instead of relying only on generated code.

Verification included:

* Successfully creating and applying Django migrations using `makemigrations` and `migrate`.
* Verifying model behavior using the Django Shell.
* Creating a superuser and testing models through the Django Admin interface.
* Adding sample Products and Boxes using Django Admin.
* Testing the box recommendation service directly from the Django Shell.
* Testing the API endpoint using `curl` on macOS.
* Running Django's built-in test suite with:

```bash
python manage.py test
```

The tests completed successfully without failures.

---

# Reflection

Using AI helped me understand Django concepts more quickly, but I verified every major feature by running the project locally before moving to the next step. Breaking the project into small implementation stages made it easier to understand how the models, services, views, URLs, and tests worked together.
