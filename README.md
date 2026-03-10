1. Клонировать репозиторий:
   - `git clone <URL_репозитория>`
   - `cd <название_папки_проекта>`

2. Создать и активировать виртуальное окружение:
   - `python3 -m venv venv`
   - `source venv/bin/activate`

3. Установить зависимости:
   - `pip install -r requirements.txt`

4. Создать базу данных MySQL и пользователя:
   - `sudo mysql`
     ```sql
     CREATE DATABASE webapp_db CHARACTER SET utf8mb4;
     CREATE USER 'webuser'@'localhost' IDENTIFIED BY 'webpass';
     GRANT ALL PRIVILEGES ON webapp_db.* TO 'webuser'@'localhost';
     FLUSH PRIVILEGES;
     EXIT;
     ```
     
5. Запустить сервер разработки:
   - `python app.py`
