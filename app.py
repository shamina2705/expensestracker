from flask import Flask,render_template,request,redirect,url_for
import datetime
app=Flask(__name__)
recent_exp=[
    {'id':1,'description':'clothes','amount':3000,'date':'25-05-2025'},
    {'id':2,'description':'travel','amount':5000,'date':'27-05-2025'},
    {'id':3,'description':'fees','amount':6000,'date':'25-03-2025'}
]
@app.route('/')
def indexpage():
    total=0
    for d in recent_exp:
        total+=float(d['amount'])
    
    return render_template('expenses.html',expenses=recent_exp,total_amt=total)

@app.route('/add_exp',methods=['POST'])
def addexpensespage():
    id=len(recent_exp)+1
    des=request.form.get('description')
    amt=request.form.get('amount')
    dt=request.form.get('dob')
    print(des,amt,dt)
    if not dt:
        dt=datetime.date.today().strftime('%d-%m-%Y')
    if des and amt:
        recent_exp.append(
            {
                'id':id,
                'description':des,
                'amount':amt,
                'date':dt

            }
        )    
       
    return redirect(url_for('indexpage'))
@app.route('/delete/<int:e_id>') 
def deletepage(e_id):
    global recent_exp
    recent_exp=[e for e in recent_exp if e['id']!=e_id]
    return redirect (url_for('indexpage'))


 



if __name__=="__main__":
    app.run (debug=True)   

