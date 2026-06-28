from flask import Flask
import time
app = Flask(__name__)

@app.route('/dxs')
def index_dsx():
    time.sleep(3)
    return 'Hello dxs!'

@app.route('/dxy')
def index_dxy():
    time.sleep(3)
    return 'hello dxy!'

@app.route('/date')
def index_date():
    time.sleep(3)
    return 'dxs date dxy!'

if __name__ == "__main__":
    app.run(threaded=True)