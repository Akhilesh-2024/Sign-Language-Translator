from flask import Flask, render_template, request, Response
from text2sign.main2 import text_to_sign
from sign2text.camera_stream import generate_frames
from word_level_Sign_language.word_camera_stream import generate_word_frames

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/text2sign', methods=['GET', 'POST'])
def text2sign():
    if request.method == 'POST':
        text = request.form['text']
        result = text_to_sign(text)
        return render_template('text2sign.html', result=result)

    return render_template('text2sign.html')


@app.route('/sign2text')
def sign2text():
    return render_template('sign2text.html')


@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/wordsign')
def wordsign():
    return render_template('wordsign.html')


@app.route('/word_video_feed')
def word_video_feed():
    return Response(generate_word_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


if __name__ == '__main__':
    app.run(debug=True)