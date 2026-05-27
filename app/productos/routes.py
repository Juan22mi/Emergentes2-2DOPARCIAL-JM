from flask import Blueprint, render_template, request, redirect, url_for
from app.models import Producto
from app import db

bp_productos = Blueprint('productos', __name__)

# LISTAR
@bp_productos.route('/')
def index():
    productos = Producto.query.all()
    return render_template('productos/index.html',productos=productos)

# CREAR
@bp_productos.route('/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        nuevo = Producto(
            nombre=request.form['nombre'],
            precio=request.form['precio'],
            stock=request.form['stock']
        )
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for('productos.index'))
    return render_template('productos/crear.html')

# EDITAR
@bp_productos.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    producto = Producto.query.get_or_404(id)
    if request.method == 'POST':
        producto.nombre = request.form['nombre']
        producto.precio = request.form['precio']
        producto.stock = request.form['stock']
        db.session.commit()
        return redirect(url_for('productos.index'))
    return render_template('productos/editar.html',producto=producto)

# ELIMINAR
@bp_productos.route('/eliminar/<int:id>')
def eliminar(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    return redirect(url_for('productos.index'))