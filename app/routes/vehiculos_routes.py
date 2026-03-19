from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models.vehiculo import Vehiculo
from app import db

vehiculos_bp = Blueprint('vehiculos', __name__)

@vehiculos_bp.route('/', methods=['GET'])
def listar():
    # Obtener parámetros de filtro de la URL (si existen)
    marca = request.args.get('marca')
    estado = request.args.get('estado')
    
    query = Vehiculo.query
    
    # Lógica de filtrado
    if marca:
        query = query.filter(Vehiculo.marca.ilike(f'%{marca}%'))
    if estado:
        query = query.filter_by(estado=estado)
        
    vehiculos = query.all()
    return render_template('vehiculos/listar.html', vehiculos=vehiculos)

@vehiculos_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        nuevo_vehiculo = Vehiculo(
            marca=request.form['marca'],
            modelo=request.form['modelo'],
            precio=float(request.form['precio']),
            cilindraje=request.form['cilindraje'],
            estado=request.form.get('estado', 'disponible')
        )
        db.session.add(nuevo_vehiculo)
        db.session.commit()
        return redirect(url_for('vehiculos.listar'))
        
    return render_template('vehiculos/crear.html')

@vehiculos_bp.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    vehiculo = Vehiculo.query.get_or_404(id)
    db.session.delete(vehiculo)
    db.session.commit()
    return redirect(url_for('vehiculos.listar'))