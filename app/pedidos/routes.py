from flask import Blueprint, render_template, request, redirect, url_for
from app.models import Pedido, Producto, Cliente
from app import db

bp_pedidos = Blueprint('pedidos', __name__)

# LISTAR
@bp_pedidos.route('/')
def index():
    pedidos = Pedido.query.all()
    return render_template('pedidos/index.html',pedidos=pedidos)

# CREAR
@bp_pedidos.route('/crear', methods=['GET', 'POST'])
def crear():
    productos = Producto.query.all()
    clientes = Cliente.query.all()
    if request.method == 'POST':
        nuevo = Pedido(
            fecha=request.form['fecha'],
            monto=request.form['monto'],
            producto_id=request.form['producto_id'],
            cliente_id=request.form['cliente_id']
        )
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for('pedidos.index'))
    return render_template('pedidos/crear.html',productos=productos,clientes=clientes)

# EDITAR
@bp_pedidos.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    pedido = Pedido.query.get_or_404(id)
    productos = Producto.query.all()
    clientes = Cliente.query.all()
    if request.method == 'POST':
        pedido.fecha = request.form['fecha']
        pedido.monto = request.form['monto']
        pedido.producto_id = request.form['producto_id']
        pedido.cliente_id = request.form['cliente_id']
        db.session.commit()
        return redirect(url_for('pedidos.index'))
    return render_template('pedidos/editar.html',pedido=pedido,productos=productos,clientes=clientes)

# ELIMINAR
@bp_pedidos.route('/eliminar/<int:id>')
def eliminar(id):
    pedido = Pedido.query.get_or_404(id)
    db.session.delete(pedido)
    db.session.commit()
    return redirect(url_for('pedidos.index'))