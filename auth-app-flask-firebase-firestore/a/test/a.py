import firebase_admin
from firebase_admin import credentials, firestore
import requests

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


class Sign_In:
    def __init__(self, user_name_or_email, password):
        self.user_name_or_email = user_name_or_email
        self.password = password

    def check_user_name_and_password(self):
        doc_ref = db.collection("auth").where("password", "==", self.password).stream()
        passwords = []
        for doc_ref_ in doc_ref:
            passwords.append(doc_ref_.to_dict())
        doc_ref = (
            db.collection("auth")
            .where("username", "==", self.user_name_or_email)
            .stream()
        )
        user_names = []
        for doc_ref_ in doc_ref:
            user_names.append(doc_ref_.to_dict())
        print(user_names)
        print(passwords)
        if passwords != [] and user_names != []:
            return True
        return False

    def check_email_and_password(self):
        doc_ref = db.collection("auth").where("password", "==", self.password).stream()
        passwords = []
        for doc_ref_ in doc_ref:
            passwords.append(doc_ref_.to_dict())
        doc_ref = (
            db.collection("auth").where("email", "==", self.user_name_or_email).stream()
        )
        emails = []
        for doc_ref_ in doc_ref:
            emails.append(doc_ref_.to_dict())
        print(emails)
        print(passwords)
        if passwords != [] and emails != []:
            return True
        return False

    def check(self):
        si = Sign_In(user_name_or_email=self.user_name_or_email, password=self.password)
        results = [si.check_email_and_password(), si.check_user_name_and_password()]
        if results[0] is True or results[1] is True:
            # send_mail(
            #     to_email=self.user_name_or_email,
            #     subject="Loged In",
            #     body="Loged In",
            # )
            return [True, ["loged in successfully ! "]]
        return [False, ["Please Check you user name or email and your password ! "]]


si = Sign_In(user_name_or_email="go2ranuga@gmail.com", password="LOL")
result = si.check()
print(result)
