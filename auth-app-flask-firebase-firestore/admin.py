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
doc_ref = db.collection("auth").stream()
for doc in doc_ref:
    print("\n User Auth Info \n")
    print(doc.to_dict())
    print("\n User Auth Info \n")
print('\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n')
print("*"*50)
print("*"*50)
print('\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n')
doc_ref_ = db.collection("info").stream()
for doc in doc_ref_:
    print("\n User Info \n")
    print(doc.to_dict())
    print("\n User Info \n")
