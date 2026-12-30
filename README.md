# NaveenKumar's Portfolio

A modern, responsive portfolio website built with HTML, CSS, and JavaScript. Features a clean dark theme design with smooth animations and YAML-based content management.

## 🌟 Features

- **Dark Theme**: Clean and modern dark theme design
- **Responsive Layout**: Adapts seamlessly to all screen sizes
- **YAML Content Management**: Easy-to-update content structure
- **Interactive Elements**: 
  - Smooth hover animations
  - Font size controls
  - Profile image effects
- **SEO Optimized**: Includes meta tags for better search engine visibility
- **Social Media Ready**: OpenGraph and Twitter Card support

## 🛠️ Technologies

- HTML5
- CSS3 (Custom properties, Flexbox)
- JavaScript (ES6+)
- js-yaml for YAML parsing
- Font Awesome icons 

## 🚀 Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/QAInsights/naveenkumar.xyz.git
   ```

2. Open `index.html` in your browser or use a local server:
   ```bash
   python -m http.server 8000
   ```

## 📝 Updating Content

Content is managed through YAML and JSON files in `data/`:

1. Edit `data/me.yaml` to update:
   - About
   - Experience
   - Education
   - Skills
   - Certifications
2. Edit `data/projects.yaml`, `data/connect.yaml`, `data/aistack.json`, or `data/head.json` for the other sections.
3. Render the static HTML fallback:
   ```bash
   pip install -r requirements.txt
   python3 scripts/build.py
   ```
4. Commit the updated data files and generated `index.html`.

Images can be added to the `images/` directory
