from flask import Flask,request,jsonify
import pandas as pd
from os import stat_result
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
from config.database import db_connect
from models.negative import negative
from models.positive import positive


app=Flask(__name__)
db_connect()

data=pd.read_csv("email.csv.csv")

data["Category"]=data["Category"].map({"ham":1,"spam":0})
data.dropna(subset=['Category'], inplace=True)
vectorizer=CountVectorizer()
x=vectorizer.fit_transform(data["Message"])
y=data["Category"]

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.3,random_state=30)
model=LogisticRegression()
model.fit(x_train,y_train)

joblib.dump(model,'email.pkl')
joblib.dump(model,'vector.pkl')

y_predict=model.predict(x_test)
result=accuracy_score(y_test,y_predict)

# @app.route('/',methods=["GET"])

# def vinni():
#     return "this is email project"

@app.route('/predict',methods=["POST"])
def predict():
    data=request.get_json()
    model=joblib.load('email.pkl')
    vector=joblib.load('vector.pkl')
    email_vector=vectorizer.transform([data["email_detection"]])
    print(email_vector)
    predict=model.predict(email_vector)[0]
    print(predict)

    if predict == 1:
        positive(email=data["email_detection"]).save()
        return jsonify ({"email":"positive"})
    else:
        negative(email=data["email_detection"]).save()
        return jsonify({"email":"negative"})
  

        final_output=vinni("Your meeting is confirmed for 3 PM tomorrow.")
        return "data collected successfully"
    

@app.route('/positive',methods=["GET"])
def positive_email():
    total_positive_emails=[]
    data=positive.objects()
    for i in data:
        total_positive_emails.append(i["email"])
    return jsonify ({"email":"positive email collected","data":total_positive_emails})


@app.route('/negative',methods=["GET"])
def negative_email():
    total_negative_emails=[]
    data=negative.objects()
    for i in data:
        print(i["email"])
        total_negative_emails.append(i["email"])
    return jsonify ({"email":"negative email collected","data":total_negative_emails})


app.run (debug=True,host='localhost')