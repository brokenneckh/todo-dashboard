# Task Analytics Dashboard

A beautiful Django-based task management system with advanced analytics and data visualization.

![Django](https://img.shields.io/badge/Django-4.2-green)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Features

### 📊 Analytics Dashboard
- **5 Key Stat Cards**: Total Tasks, Completed, In Progress, Overdue, Completion Rate
- **4 Interactive Charts**: 
  - Priority Distribution (Doughnut Chart)
  - Status Overview (Bar Chart)
  - Task Creation Trend (Line Chart)
  - Priority Matrix (Radar Chart)
- **Detailed Data Table**: Comprehensive breakdown of all metrics
- **Real-time Statistics**: Dynamic updates based on your task data

### ✅ Task Management
- Create, Read, Update, Delete (CRUD) operations
- Interactive checkboxes for quick status updates
- Advanced filtering by Status, Priority, and Category
- Due date tracking with overdue alerts
- Category-based organization with color coding

### 🎨 Modern UI Design
- Clean white background with purple accent theme
- Responsive layout (zoomed at 85% for optimal viewing)
- Smooth animations and transitions
- Professional table layouts with black borders
- Glass-morphism effects

### 📈 Data Visualization
- Chart.js powered interactive charts
- 7-day trend analysis
- Priority and status breakdowns
- Category distribution
- Weekly activity tracking

## Tech Stack

- **Backend**: Django 4.2.28
- **Frontend**: HTML5, CSS3, JavaScript
- **Charts**: Chart.js 4.4.0
- **Database**: SQLite (default)
- **Python**: 3.13.5

## Installation

### Prerequisites
- Python 3.13+
- pip

### Setup

1. Clone the repository:
\\\ash
git clone https://github.com/brokenneckh/todo-dashboard.git
cd todo-dashboard
\\\

2. Install dependencies:
\\\ash
pip install django pillow matplotlib
\\\

3. Run migrations:
\\\ash
python manage.py makemigrations
python manage.py migrate
\\\

4. Create a superuser (optional):
\\\ash
python manage.py createsuperuser
\\\

5. Run the development server:
\\\ash
python manage.py runserver
\\\

6. Open your browser and navigate to:
\\\
http://localhost:8000
\\\

## Project Structure

\\\
todo_dashboard/
├── dashboard_project/      # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── todos/                  # Main app
│   ├── models.py          # Task and Category models
│   ├── views.py           # Dashboard and CRUD views
│   ├── urls.py            # URL routing
│   ├── admin.py           # Admin configuration
│   └── templates/         # HTML templates
│       ├── dashboard.html
│       ├── task_list.html
│       ├── task_form.html
│       └── task_confirm_delete.html
├── manage.py
└── db.sqlite3            # Database (created after migration)
\\\

## Usage

### Dashboard
Access the main analytics dashboard at the root URL to view:
- Overall statistics
- Weekly activity trends
- Priority and status breakdowns
- Recent tasks with quick actions

### Task Management
- **View All Tasks**: Navigate to \/tasks/\
- **Create Task**: Click "Create New Task" button
- **Edit Task**: Click "Edit" on any task card
- **Delete Task**: Click "Delete" and confirm
- **Filter Tasks**: Use dropdown filters for status, priority, or category

### Admin Panel
Access Django admin at \/admin/\ to:
- Manage categories
- Bulk edit tasks
- View detailed task information

## Models

### Task
- Title
- Description
- Category (ForeignKey)
- Priority (Urgent, High, Medium, Low)
- Status (Pending, In Progress, Completed, Cancelled)
- Due Date
- Created At
- Updated At
- Completed At

### Category
- Name
- Color (hex code)

## Customization

### Colors
Edit the CSS in templates to change the purple theme to your preference.

### Charts
Modify \dashboard.html\ to add/remove charts or change chart types.

### Database
Switch to PostgreSQL/MySQL by updating \settings.py\.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.

## Author

**brokenneckh**
- GitHub: [@brokenneckh](https://github.com/brokenneckh)

## Acknowledgments

- Django Framework
- Chart.js for beautiful visualizations
- One Piece inspiration for the theme

---

Made with ❤️ using Django
