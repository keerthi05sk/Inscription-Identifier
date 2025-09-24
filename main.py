from flask import Flask, render_template, redirect, request, session, url_for, abort, flash
import datetime
import os
from werkzeug.utils import secure_filename
from flask import send_from_directory, abort
import mysql.connector
import uuid
import datetime
import random
from random import seed
from random import randint
import cv2
import numpy as np
import threading
import os
import time
import shutil
import imagehash
import PIL.Image
from PIL import Image
from PIL import ImageTk
import urllib.request
import urllib.parse
from urllib.request import urlopen
import webbrowser
import argparse
import pyttsx3
import pandas as pd





app = Flask(__name__, static_url_path='/static')
app.secret_key = 'abcdef'

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    charset="utf8",
    use_pure=True,
    database="inscription"
)

@app.route('/',methods=['POST','GET'])
def index():

    return render_template('index.html')

@app.route('/view',methods=['POST','GET'])
def view():

    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM user")
    data = mycursor.fetchall()
    mycursor.close()

    return render_template('view.html',data=data)


@app.route('/admin',methods=['POST','GET'])
def admin():
    
    
    msg=""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        cursor = mydb.cursor()
        cursor.execute('SELECT * FROM admin WHERE username = %s AND password = %s', (username, password))
        account = cursor.fetchone()
        
        if account:
            session['username'] = username
            session['user_type'] = 'admin'
            msg="success"
        else:
            msg="fail"
        

    return render_template('admin.html',msg=msg)

@app.route('/login',methods=['POST','GET'])
def login():
    
    
    msg=""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        cursor = mydb.cursor()
        cursor.execute('SELECT * FROM user WHERE username = %s AND password = %s', (username, password))
        account = cursor.fetchone()
        
        if account:
            session['username'] = username
            session['user_type'] = 'user'
            msg="success"
        else:
            msg="fail"
    
        

    return render_template('login.html',msg=msg)


@app.route('/register',methods=['POST','GET'])
def register():
    
    
    msg=""
    st = ""
    mess = ""
    mobile = ""
    username=""
    password=""
    name=""
    if request.method=='POST':

        name=request.form['name']
        address=request.form['address']
        email=request.form['email']
        mobile=request.form['mobile']
        username=request.form['username']
        password=request.form['password']

        
        now = datetime.datetime.now()
        date_join=now.strftime("%Y-%m-%d")
        mycursor = mydb.cursor()

        mycursor.execute("SELECT count(*) FROM user where username=%s",(username, ))
        cnt = mycursor.fetchone()[0]
        if cnt==0:
            mycursor.execute("SELECT max(id)+1 FROM user")
            maxid = mycursor.fetchone()[0]
            if maxid is None:
                maxid=1
            sql = "INSERT INTO user(id, name, address, email, mobile, username, password, date_join) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
            val = (maxid, name, address, email, mobile, username, password, date_join)
            mycursor.execute(sql, val)
            mydb.commit()

            msg="success"
            st="1"
            mess = f"Reminder: Hi {name}, your username is {username} and password is {password}!"
            mycursor.close()
        else:
            msg="fail"

    return render_template('register.html', msg=msg, st=st, mess=mess, mobile=mobile, username=username, password=password, name=name)

@app.route('/process', methods=['GET', 'POST'])
def process():
    
    dimg=[]
    '''path_main = 'static/dataset'
    for fname in os.listdir(path_main):
        dimg.append(fname)
        print(fname)
        #resize
        img = cv2.imread('static/dataset/'+fname)
        rez = cv2.resize(img, (300, 300))
        cv2.imwrite("static/trained/cc/"+fname, rez)'''
        
        
    return render_template('process.html')

@app.route('/image_process', methods=['GET', 'POST'])
def img_process():
    

    return render_template('image_process.html')

@app.route('/pro1', methods=['GET', 'POST'])
def pro1():
    msg=""
    dimg=[]
    path_main = 'static/dataset'
    for fname in os.listdir(path_main):
        dimg.append(fname)
        


        '''img = cv2.imread('static/dataset/'+fname) 	
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        cv2.imwrite("static/trained/g_"+fname, gray)
        ##noice
        img = cv2.imread('static/trained/g_'+fname) 
        dst = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 15)
        fname2='ns_'+fname
        cv2.imwrite("static/trained/"+fname2, dst)'''

    return render_template('pro1.html',dimg=dimg)

@app.route('/pro2', methods=['GET', 'POST'])
def pro2():
    msg=""
    dimg=[]
    path_main = 'static/css/gray'
    for fname in os.listdir(path_main):
        dimg.append(fname)
    


        '''img = cv2.imread('static/dataset/'+fname) 	
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        cv2.imwrite("static/trained/g_"+fname, gray)
        ##noice
        img = cv2.imread('static/trained/g_'+fname) 
        dst = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 15)
        fname2='ns_'+fname
        cv2.imwrite("static/trained/"+fname2, dst)'''

    return render_template('pro2.html',dimg=dimg)

@app.route('/pro3', methods=['GET', 'POST'])
def pro3():
    msg=""
    dimg=[]
    path_main = 'static/images/noise'
    for fname in os.listdir(path_main):
        dimg.append(fname)
        


        '''img = cv2.imread('static/dataset/'+fname) 	
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        cv2.imwrite("static/trained/g_"+fname, gray)
        ##noice
        img = cv2.imread('static/trained/g_'+fname) 
        dst = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 15)
        fname2='ns_'+fname
        cv2.imwrite("static/trained/"+fname2, dst)'''

    return render_template('pro3.html',dimg=dimg)

@app.route('/pro4', methods=['GET', 'POST'])
def pro4():
    msg=""
    dimg=[]
    path_main = 'static/js/bin'
    for fname in os.listdir(path_main):
        dimg.append(fname)
        


        '''img = cv2.imread('static/dataset/'+fname) 	
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        cv2.imwrite("static/trained/g_"+fname, gray)
        ##noice
        img = cv2.imread('static/trained/g_'+fname) 
        dst = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 15)
        fname2='ns_'+fname
        cv2.imwrite("static/trained/"+fname2, dst)'''

    return render_template('pro4.html',dimg=dimg)

@app.route('/pro5', methods=['GET', 'POST'])
def pro5():
    msg=""
    dimg=[]
    path_main = 'static/css/gray/feature'
    for fname in os.listdir(path_main):
        dimg.append(fname)
    


        '''img = cv2.imread('static/dataset/'+fname) 	
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        cv2.imwrite("static/trained/g_"+fname, gray)
        ##noice
        img = cv2.imread('static/trained/g_'+fname) 
        dst = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 15)
        fname2='ns_'+fname
        cv2.imwrite("static/trained/"+fname2, dst)'''

    return render_template('pro5.html',dimg=dimg)



def CNN():
    urldata = pd.read_csv("static/dataset/dataseturl.csv")
    urldata.isnull().sum()
    from urllib.parse import urlparse
    import os.path

    urldata['url_length'] = urldata['url'].apply(lambda i: len(str(i)))
    
    urldata['hostname_length'] = urldata['url'].apply(lambda i: len(urlparse(i).netloc))
    
    urldata['path_length'] = urldata['url'].apply(lambda i: len(urlparse(i).path))
    
    def fd_length(url):
        urlpath= urlparse(url).path
        try:
            return len(urlpath.split('/')[1])
        except:
            return 0

    urldata['fd_length'] = urldata['url'].apply(lambda i: fd_length(i))
    

    urldata['count-'] = urldata['url'].apply(lambda i: i.count('-'))
    urldata['count@'] = urldata['url'].apply(lambda i: i.count('@'))
    urldata['count?'] = urldata['url'].apply(lambda i: i.count('?'))
    urldata['count%'] = urldata['url'].apply(lambda i: i.count('%'))
    urldata['count.'] = urldata['url'].apply(lambda i: i.count('.'))
    urldata['count='] = urldata['url'].apply(lambda i: i.count('='))
    urldata['count-http'] = urldata['url'].apply(lambda i : i.count('http'))
    urldata['count-https'] = urldata['url'].apply(lambda i : i.count('https'))
    urldata['count-www'] = urldata['url'].apply(lambda i: i.count('www'))
    def digit_count(url):
        digits = 0
        for i in url:
            if i.isnumeric():
                digits = digits + 1
        return digits
    urldata['count-digits']= urldata['url'].apply(lambda i: digit_count(i))
    def letter_count(url):
        letters = 0
        for i in url:
            if i.isalpha():
                letters = letters + 1
        return letters
    urldata['count-letters']= urldata['url'].apply(lambda i: letter_count(i))
    def no_of_dir(url):
        urldir = urlparse(url).path
        return urldir.count('/')
    urldata['count_dir'] = urldata['url'].apply(lambda i: no_of_dir(i))
    dat1=urldata.head(350)

    import re
    
    def having_ip_address(url):
        match = re.search(
            '(([01]?\\d\\d?|2[0-4]\\d|25[0-5])\\.([01]?\\d\\d?|2[0-4]\\d|25[0-5])\\.([01]?\\d\\d?|2[0-4]\\d|25[0-5])\\.'
            '([01]?\\d\\d?|2[0-4]\\d|25[0-5])\\/)|'  
            '((0x[0-9a-fA-F]{1,2})\\.(0x[0-9a-fA-F]{1,2})\\.(0x[0-9a-fA-F]{1,2})\\.(0x[0-9a-fA-F]{1,2})\\/)' 
            '(?:[a-fA-F0-9]{1,4}:){7}[a-fA-F0-9]{1,4}', url)  
        if match:
            
            return -1
        else:
            
            return 1
    urldata['use_of_ip'] = urldata['url'].apply(lambda i: having_ip_address(i))
    
    def shortening_service(url):
        match = re.search('bit\.ly|goo\.gl|shorte\.st|go2l\.ink|x\.co|ow\.ly|t\.co|tinyurl|tr\.im|is\.gd|cli\.gs|'
                          'yfrog\.com|migre\.me|ff\.im|tiny\.cc|url4\.eu|twit\.ac|su\.pr|twurl\.nl|snipurl\.com|'
                          'short\.to|BudURL\.com|ping\.fm|post\.ly|Just\.as|bkite\.com|snipr\.com|fic\.kr|loopt\.us|'
                          'doiop\.com|short\.ie|kl\.am|wp\.me|rubyurl\.com|om\.ly|to\.ly|bit\.do|t\.co|lnkd\.in|'
                          'db\.tt|qr\.ae|adf\.ly|goo\.gl|bitly\.com|cur\.lv|tinyurl\.com|ow\.ly|bit\.ly|ity\.im|'
                          'q\.gs|is\.gd|po\.st|bc\.vc|twitthis\.com|u\.to|j\.mp|buzurl\.com|cutt\.us|u\.bb|yourls\.org|'
                          'x\.co|prettylinkpro\.com|scrnch\.me|filoops\.info|vzturl\.com|qr\.net|1url\.com|tweez\.me|v\.gd|'
                          'tr\.im|link\.zip\.net',
                          url)
        if match:
            return -1
        else:
            return 1
    urldata['short_url'] = urldata['url'].apply(lambda i: shortening_service(i))
    urldata.head()

    

    print('Model accuracy score: {0:0.4f}'. format(accuracy_score(y_test, y_pred_test)))
    y_pred_train = logreg.predict(X_train)
    logreg100 = LogisticRegression(C=100, solver='liblinear', random_state=0)


    
    logreg100.fit(X_train, y_train)
    
    logreg001 = LogisticRegression(C=0.01, solver='liblinear', random_state=0)


    
    logreg001.fit(X_train, y_train)
    y_test.value_counts()
    null_accuracy = (22067/(22067+6372))

    print('Null accuracy score: {0:0.4f}'. format(null_accuracy))
    cm = confusion_matrix(y_test, y_pred_test)

    print('Confusion matrix\n\n', cm)

    print('\nTrue Positives(TP) = ', cm[0,0])

    print('\nTrue Negatives(TN) = ', cm[1,1])

    print('\nFalse Positives(FP) = ', cm[0,1])

    print('\nFalse Negatives(FN) = ', cm[1,0])
    cm_matrix = pd.DataFrame(data=cm, columns=['Actual Positive:1', 'Actual Negative:0'], 
                                     index=['Predict Positive:1', 'Predict Negative:0'])

    sns.heatmap(cm_matrix, annot=True, fmt='d', cmap='YlGnBu')
    print(classification_report(y_test, y_pred_test))
    classification_accuracy = (TP + TN) / float(TP + TN + FP + FN)
    classification_error = (FP + FN) / float(TP + TN + FP + FN)
    precision = TP / float(TP + FP)
    recall = TP / float(TP + FN)
    true_positive_rate = TP / float(TP + FN)
    false_positive_rate = FP / float(FP + TN)
    y_pred_prob = logreg.predict_proba(X_test)[0:10]
    for i in range(1,5):
        
        cm1=0
        
        y_pred1 = logreg.predict_proba(X_test)[:,1]
        
        y_pred1 = y_pred1.reshape(-1,1)
        
        y_pred2 = binarize(y_pred1, i/10)
        
        y_pred2 = np.where(y_pred2 == 1, 'Yes', 'No')
        
        cm1 = confusion_matrix(y_test, y_pred2)
            
        print ('With',i/10,'threshold the Confusion Matrix is ','\n\n',cm1,'\n\n',
               
                'with',cm1[0,0]+cm1[1,1],'correct predictions, ', '\n\n', 
               
                cm1[0,1],'Type I errors( False Positives), ','\n\n',
               
                cm1[1,0],'Type II errors( False Negatives), ','\n\n',
               
               'Accuracy score: ', (accuracy_score(y_test, y_pred2)), '\n\n',
               
               'Sensitivity: ',cm1[1,1]/(float(cm1[1,1]+cm1[1,0])), '\n\n',
               
               'Specificity: ',cm1[0,0]/(float(cm1[0,0]+cm1[0,1])),'\n\n',
              
                '====================================================', '\n\n')
        fpr, tpr, thresholds = roc_curve(y_test, y_pred1, pos_label = 'Yes')
        plt.figure(figsize=(6,4))
        plt.plot(fpr, tpr, linewidth=2)
        plt.plot([0,1], [0,1], 'k--' )

        X = datasets.iloc[:, [2,3]].values
        Y = datasets.iloc[:, 4].values

        

        from sklearn.model_selection import train_test_split
        X_Train, X_Test, Y_Train, Y_Test = train_test_split(X, Y, test_size = 0.25, random_state = 0)

    

        from sklearn.preprocessing import StandardScaler
        sc_X = StandardScaler()
        X_Train = sc_X.fit_transform(X_Train)
        X_Test = sc_X.transform(X_Test)

        

        from sklearn.linear_model import LogisticRegression
        classifier = LogisticRegression(random_state = 0)
        classifier.fit(X_Train, Y_Train)

    

        Y_Pred = classifier.predict(X_Test)

        

        from sklearn.metrics import confusion_matrix
        cm = confusion_matrix(Y_Test, Y_Pred)

        

        from matplotlib.colors import ListedColormap
        X_Set, Y_Set = X_Train, Y_Train
        X1, X2 = np.meshgrid(np.arange(start = X_Set[:,0].min() -1, stop = X_Set[:, 0].max() +1, step = 0.01),
                             np.arange(start = X_Set[:,1].min() -1, stop = X_Set[:, 1].max() +1, step = 0.01))

        plt.contourf(X1,X2, classifier.predict(np.array([X1.ravel(), X2.ravel()]).T).reshape(X1.shape),
                     alpha = 0.75, cmap = ListedColormap(('red', 'green')))




@app.route('/pro6', methods=['GET', 'POST'])
def pro6():
    msg=""
    dimg=[]
    path_main = 'static/classify'
    for fname in os.listdir(path_main):
        dimg.append(fname)
        


        '''img = cv2.imread('static/dataset/'+fname) 	
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        cv2.imwrite("static/trained/g_"+fname, gray)
        ##noice
        img = cv2.imread('static/trained/g_'+fname) 
        dst = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 15)
        fname2='ns_'+fname
        cv2.imwrite("static/trained/"+fname2, dst)'''

    return render_template('pro6.html',dimg=dimg)


@app.route('/test', methods=['POST','GET'])
def test():

    result=""
    msg=""
    dimg=[]
    inscription=""
    data1=""
    image_filename=""
    
    patient_details=""
    
    df = pd.read_csv('static/test/year.csv')
    
    if request.method=='POST':       
        image = request.files['image']
        image_filename = image.filename  

        cursor = mydb.cursor(buffered=True)
        cursor.execute("SELECT img2 FROM train_data where img1=%s",(image_filename,))
        dimg = cursor.fetchall()
        
        cursor.execute("SELECT * FROM train_data where img2=%s",(image_filename,))
        data1 = cursor.fetchone()
        
        inscription=data1[3]
        

        patient_details = df[df['ID'] == image_filename].to_dict(orient='records')


    return render_template('test.html',dimg=dimg, inscription=inscription, image_filename=image_filename, patient_details=patient_details)







@app.route('/logout')
def logout():
    session.clear()
    print("Logged out successfully", 'success')
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.secret_key = os.urandom(12)
    app.run(debug=True, host='0.0.0.0', port=5000)




