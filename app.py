from flask import Flask,request,render_template
app=Flask(__name__)
@app.route('/')
def index():
    return render_template('form.html') 
@app.route('/submit',methods=['POST'])
def submit():
    usname=request.form['uname']
    rno=request.form['rno']
    email=request.form['email']
    year=request.form['year']
    return render_template('result.html',name=usname,roll=rno,mail=email,yr=year)
if __name__=='__main__':
    app.run(port=5000,debug=True)