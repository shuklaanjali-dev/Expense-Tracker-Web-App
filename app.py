from flask import Flask, render_template, redirect, request
import json
from datetime import datetime

app=Flask(__name__)

FILE= 'expense.json'

def read_exp():
    with open(FILE, 'r') as f:
        data= json.load(f)
        return data
    #print(read_exp())

def write_expense(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)
    
@app.route('/', methods=['GET','POST'])
def add_expense():
    if request.method=='POST':
        title=request.form['title']
        amount=float(request.form['amount'])
        category=request.form['category']
        date= datetime.now().strftime("%d-%m-%Y")

        data= read_exp()
        data.append({
            "id": 10000000000 + len(data) + 1,
            "title": title,
            "amount": amount,
            "category": category,
            "date": date
        })
        print(type(data))
        write_expense(data)
        

        return redirect('/')
    return render_template ("expense_add.html")

@app.route('/expenses')
def view_expense():
    data= read_exp()
    total= sum(item['amount'] for item in data)
    return render_template('expense.html', expenses=data, total=total) 


@app.route('/delete/<int:id>')
def delete(id):
    print("I AM PRINTING ID", id)
    data= read_exp()
    print("I AM PRINTING DATA", data)
    final_data=[]
    for x in data:
        if x.get("id") != id:
            final_data.append(x)
    write_expense(final_data)
    return redirect('/expenses')


if __name__=="__main__":
    app.run(debug=True)



        