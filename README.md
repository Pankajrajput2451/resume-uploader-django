# Resume Uploader (Django)

A Django-based web application that allows users to upload resumes and profile images,
view a list of candidates, and see detailed candidate profiles.

---

## 🚀 Features
- Resume and profile image upload
- Candidate list view
- Candidate detail page
- File & image handling using Django Media
- Django Class Based Views (CBV)
- Bootstrap responsive UI
- Success messages using Django messages framework

---

## 🛠 Tech Stack
- Python
- Django
- HTML
- CSS (Bootstrap)
- SQLite (development)

---

## 📂 Project Structure
resume_uploader/
│
├── myapp/
│ ├── models.py
│ ├── forms.py
│ ├── views.py
│ ├── urls.py
│ └── templates/
│ └── myapp/
│ ├── home.html
│ └── candidate_detail.html
│
├── resume_uploader/
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
│
├── manage.py
├── requirements.txt
└── README.md


---

## ⚙️ How to Run the Project

1. Clone the repository

git clone https://github.com/your-username/resume-uploader-django.git
cd resume-uploader-django

2. Create a virtual environment


python -m venv myenv

3. Activate the virtual environment

<!-- Windows: -->

myenv\Scripts\activate

<!-- Mac / Linux: -->

source myenv/bin/activate




4. Install required dependencies

pip install -r requirements.txt


5. Apply database migrations

python manage.py makemigrations
python manage.py migrate


6. (Optional) Create admin user

python manage.py createsuperuser


7. Run the development server

python manage.py runserver


8. Open the project in browser

http://127.0.0.1:8000/

