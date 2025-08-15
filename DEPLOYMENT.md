# Deployment Steps for Flask Recommendation System

1. **Install dependencies**
   
   ```sh
   pip install -r requirements.txt
   ```

2. **Set up environment variables (if needed)**
   - For MySQL, set your DB credentials in `db.py` or use environment variables for production.

3. **Prepare static and templates folders**
   - Ensure your `static/images/` folder contains images for image recommendations.
   - The `templates/` folder should contain `recommend.html`.

4. **Create a Procfile**
   - Already provided as `Procfile` with:
     ```
     web: python app.py
     ```

5. **Run locally**
   ```sh
   python app.py
   ```
   Visit `http://127.0.0.1:5000/` in your browser.

6. **Deploy to Heroku (example)**
   - Install [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)
   - Login: `heroku login`
   - Create app: `heroku create your-app-name`
   - Push code:
     ```sh
     git init
     git add .
     git commit -m "Initial commit"
     heroku git:remote -a your-app-name
     git push heroku master
     ```
   - Scale dynos:
     ```sh
     heroku ps:scale web=1
     ```
   - Open app:
     ```sh
     heroku open
     ```

7. **For other platforms (e.g., Railway, Render, Azure, etc.)**
   - Follow their Python/Flask deployment guides.
   - Use the `Procfile` as your entrypoint if supported.

8. **Production tips**
   - Use a production WSGI server (e.g., Gunicorn) for better performance.
   - Set `debug=False` in `app.py` for production.
   - Secure your database credentials and use environment variables.

---

For any issues, check your platform's logs (e.g., `heroku logs --tail`).
