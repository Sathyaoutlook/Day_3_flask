from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route('/gallery')
def gallery():
    image_dir = os.path.join(app.static_folder, 'images/gallery')
    image_files = os.listdir(image_dir)
    image_urls = [f'images/gallery/{img}' for img in image_files if img.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]
    return render_template('gallery.html', images=image_urls)

if __name__ == '__main__':
    app.run(debug=True)
