from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
couriers = []

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/add', methods=['GET', 'POST'])
def add_courier():
    if request.method == 'POST':
        shipment_type = request.form['shipment_type']
        rate = 50
        if shipment_type == 'Express':
            rate = 70
        elif shipment_type == 'Same Day':
            rate = 100

        data = {
            'sender': request.form['sender'],
            'receiver': request.form['receiver'],
            'weight': float(request.form['weight']),
            'destination': request.form['destination'],
            'shipment_type': shipment_type,
            'bill': float(request.form['weight']) * rate
        }
        couriers.append(data)
        return redirect(url_for('view_couriers'))
    return render_template('add_courier.html')

@app.route('/view')
def view_couriers():
    return render_template('view_couriers.html', couriers=couriers)

@app.route('/bill')
def generate_bill():
    return render_template('bill.html', couriers=couriers)

if __name__ == '__main__':
    app.run(debug=True)
