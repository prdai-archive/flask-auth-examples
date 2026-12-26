from flask import *
from flask_restful import *
from pymongo import *

app = Flask(__name__)
app.debug = True
app.secret_key = "REMOVED"
cluster = MongoClient(
    "mongodb+srv://Ranuga:REMOVED@cluster0.cfjaz.mongodb.net/<dbname>?retryWrites=true&w=majority"
)
from server.routes import *
