# 🌟 Content Recommendation System

A modern, multi-modal recommendation web app built with Flask! Instantly get personalized recommendations for text, images, videos, and GitHub repositories based on your interests. Perfect for learners, developers, and content explorers.

![UI Screenshot](static/images/demo_screenshot.png)

---

## 🚀 Features

- **Text Recommendations**: Get curated learning content from a MySQL database.
- **Image Recommendations**: Discover relevant images from a local gallery.
- **Video Recommendations**: Instantly search YouTube for videos in your field.
- **GitHub Profile Recommendations**: Find open-source code and projects for any topic.
- **Beautiful UI/UX**: Responsive, modern, and professional design.

---

## 🖥️ Demo

Try it locally:

```bash
python app.py
```
Visit [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

---

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Project_4
   ```
2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure MySQL**
   - Edit `db.py` with your MySQL credentials and ensure your `content` table is set up.
4. **Add Images**
   - Place your images in `static/images/` for image recommendations.

---

## 🌈 Screenshots

![Text Recommendation](static/images/demo_text.png)
![Image Recommendation](static/images/demo_image.png)
![Video Recommendation](static/images/demo_video.png)
![GitHub Recommendation](static/images/demo_github.png)

---

## 🛠️ Deployment

- Ready for Heroku, Railway, Render, Azure, and more!
- Includes a `Procfile` and `DEPLOYMENT.md` for easy deployment.

---

## ✨ Why You'll Love It

- **Multi-modal**: Not just text—get images, videos, and code too!
- **Customizable**: Plug in your own data, images, or extend with new sources.
- **Professional UI**: Impress users with a gorgeous, modern interface.
- **Open Source**: Fork, star, and contribute!

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

---

## 📄 License

MIT License. See `LICENSE` for details.

---

> Made with ❤️ using Flask, pandas, and a passion for great user experience.
