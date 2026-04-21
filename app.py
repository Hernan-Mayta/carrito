from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Lista en memoria (simula la base de datos)
carrito = []

# Página principal
@app.route('/')
def index():
    total = sum(float(p['precio']) for p in carrito)
    return render_template('index.html', carrito=carrito, total=total)

# Agregar producto
@app.route('/add', methods=['POST'])
def add():
    nombre = request.form['nombre']
    precio = request.form['precio']

    producto = {
        'nombre': nombre,
        'precio': precio
    }

    carrito.append(producto)
    return redirect('/')

# Eliminar producto
@app.route('/delete/<int:index>')
def delete(index):
    if 0 <= index < len(carrito):
        carrito.pop(index)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=5003)