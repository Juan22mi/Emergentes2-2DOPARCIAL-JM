from flask import Blueprint, render_template, request, redirect, url_for
from app.models import Cliente
from app import db

bp_clientes = Blueprint('clientes', __name__)

# LISTAR
@bp_clientes.route('/')
def index():
    clientes = Cliente.query.all()
    return render_template('clientes/index.html',clientes=clientes)

# CREAR
@bp_clientes.route('/crear', methods=['GET', 'POST'])
def crear():

    if request.method == 'POST':
        nuevo = Cliente(nombre=request.form['nombre'],telefono=request.form['telefono'])
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for('clientes.index'))
    return render_template('clientes/crear.html')

# EDITAR
@bp_clientes.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    cliente = Cliente.query.get_or_404(id)
    if request.method == 'POST':
        cliente.nombre = request.form['nombre']
        cliente.telefono = request.form['telefono']
        db.session.commit()
        return redirect(url_for('clientes.index'))
    return render_template('clientes/editar.html',cliente=cliente)

# ELIMINAR
@bp_clientes.route('/eliminar/<int:id>')
def eliminar(id):
    cliente = Cliente.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()
    return redirect(url_for('clientes.index'))