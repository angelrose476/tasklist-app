# TaskList
Register, log in and manage your own tasks.
Vue 3 + Pinia + Axios -> Django REST Framework -> PostgreSQL
## Folders
backend/ Django + Django REST Framework
frontend/ Vue 3 + Vite + Pinia + Axios
## Run the backend
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env (then write your database password in .env)
python manage.py migrate
python manage.py runserver
## Run the frontend
cd frontend
npm install
npm run dev
## Git rules
1. Never push to main. Work on your own branch and open a Pull Request.
2. Before you start: git switch main, git pull origin main, git switch YOUR-BRANCH, git merge main
3. Never commit .env, venv, node_modules, passwords or tokens.
