from flask import *

app = Flask(__name__)
app.debug = True
app.secret_key = "REMOVED"
from server.routes import *