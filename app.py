from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    name = ""
    bio = ""
    image = "https://i.pravatar.cc/200"

    if request.method == 'POST':
        name = request.form.get('name')
        bio = request.form.get('bio')

        user_image = request.form.get('image')

        if user_image:
            image = user_image

    return render_template(
        'index.html',
        name=name,
        bio=bio,
        image=image
    )

if __name__ == '__main__':
    app.run(debug=True)