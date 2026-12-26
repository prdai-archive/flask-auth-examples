import firebase_admin
from firebase_admin import credentials, firestore

config = {
    "type": "service_account",
    "project_id": "auth-app-firebase-firesore-rd",
    "private_key_id": "REMOVED",
    "private_key": "REMOVED\n",
    "client_email": "firebase-adminsdk-jw5t0@auth-app-firebase-firesore-rd.iam.gserviceaccount.com",
    "client_id": "100506291617455837166",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/firebase-adminsdk-jw5t0%40auth-app-firebase-firesore-rd.iam.gserviceaccount.com",
}
cred = credentials.Certificate(config)
firebase_admin.initialize_app(cred)
db = firestore.client()
doc_ref = db.collection("auth").document('gdfgdf')
doc_ref.set(
    {"user_name": "REMOVED", "password": "REMOVED", "email": "go2ranuga@gmail.com"}
)
doc_ref = db.collection("auth").document('gfgfdgdfgfd')
doc_ref.set(
    {"user_name": "RanugaD", "password": "RanugaD", "email": "go2ranuga@gmail.com"}
)
doc_ref = db.collection("auth")
docs = doc_ref.stream()
for doc in docs:
    print(doc.id)
    print(doc.to_dict())
doc_ref = db.collection("fsefgesr").where("name", "==", "gdsgrfdyhedrhyerdtdf").stream()
for doc_ref_ in doc_ref:
    print(doc_ref_.to_dict())

doc_ref = db.collection("fsefgesr").document("fsdfsdfsd")
doc_ref.set({"name": "gdsgrfdyhedrhyerdtdf", "gdfgdfgf": "hufgthujfthftghfdhfh"})
doc_ref = db.collection("fsefgesr").where("name", "==", "gdsgrfdyhedrhyerdtdf").stream()
# for doc_ref_ in doc_ref:
#    print(doc_ref_.to_dict())
