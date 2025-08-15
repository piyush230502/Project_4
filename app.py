import os
from flask import Flask, request, render_template, jsonify, url_for
import pandas as pd
from db import fetch_content

app = Flask(__name__)

IMAGE_FOLDER = os.path.join('static', 'images')

# Fetch content from MySQL database (text recommendations)
def get_content():
    try:
        return fetch_content()
    except Exception as e:
        # Fallback to static data if DB fails
        return pd.DataFrame([
            {'id': 1, 'title': 'Python Basics', 'category': 'Programming'},
            {'id': 2, 'title': 'Flask Web Development', 'category': 'Programming'},
            {'id': 3, 'title': 'Data Science 101', 'category': 'Data Science'},
            {'id': 4, 'title': 'Machine Learning Intro', 'category': 'Data Science'},
            {'id': 5, 'title': 'Cooking for Beginners', 'category': 'Cooking'},
        ])

def get_images():
    # List all image files in the static/images folder
    image_files = []
    try:
        for fname in os.listdir(IMAGE_FOLDER):
            if fname.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
                image_files.append(url_for('static', filename=f'images/{fname}'))
    except Exception:
        pass
    return image_files

def get_video_links(query):
    # Return a Google search link for videos as a placeholder
    search_url = f'https://www.google.com/search?q={query}+site:youtube.com&tbm=vid'
    return [search_url]

def get_github_profiles(query):
    # Return a GitHub search link for repositories as a placeholder
    search_url = f'https://github.com/search?q={query.replace(" ", "+")}&type=repositories'
    return [search_url]

@app.route('/', methods=['GET', 'POST'])
def recommend():
    rec_type = request.form.get('rec_type', 'text')
    recommended = []
    if request.method == 'POST':
        if rec_type == 'text':
            data = get_content()
            pref = request.form.get('preference', '')
            recommended = data[data['category'].str.lower() == pref.lower()].to_dict('records')
        elif rec_type == 'image':
            recommended = get_images()
        elif rec_type == 'video':
            pref = request.form.get('preference', '')
            recommended = get_video_links(pref)
        elif rec_type == 'github':
            pref = request.form.get('preference', '')
            recommended = get_github_profiles(pref)
    return render_template('recommend.html', recommended=recommended, rec_type=rec_type)

# API endpoint for recommendations
@app.route('/api/recommend', methods=['POST'])
def api_recommend():
    req = request.json
    rec_type = req.get('rec_type', 'text')
    recommended = []
    if rec_type == 'text':
        data = get_content()
        pref = req.get('preference', '')
        recommended = data[data['category'].str.lower() == pref.lower()].to_dict('records')
    elif rec_type == 'image':
        recommended = get_images()
    elif rec_type == 'video':
        pref = req.get('preference', '')
        recommended = get_video_links(pref)
    elif rec_type == 'github':
        pref = req.get('preference', '')
        recommended = get_github_profiles(pref)
    return jsonify(recommended)

if __name__ == '__main__':
    app.run(debug=True)
