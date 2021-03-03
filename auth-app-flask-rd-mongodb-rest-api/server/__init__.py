from flask import *
from flask_restful import *
from pymongo import *

app = Flask(__name__)
app.debug = True
app.secret_key = "REMOVED"
api = Api(app)
cluster = MongoClient(
    "mongodb+srv://Ranuga:REMOVED@cluster0.u7gva.mongodb.net/<dbname>?retryWrites=true&w=majority"
)
from server.rest_api import *
from server.routes import *