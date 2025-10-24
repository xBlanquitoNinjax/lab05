from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models.profesor_model import ProfesorModel

profesor_bp = Blueprint('profesor', __name__)
model = ProfesorModel()

@profesor_bp.route('/')
def home():
    return redirect(url_for('profesor.index'))

@profesor_bp.route('/profesores')
def index():
    profesores = model.get_all()
    return render_template('profesores/index.html', profesores=profesores)

@profesor_bp.route('/profesores/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        try:
            model.create(
                nombre=request.form['nombre'],
                apellido=request.form['apellido'],
                dni=request.form['dni'],
                email=request.form['email'],
                telefono=request.form['telefono'],
                especialidad=request.form['especialidad'],
                titulo_academico=request.form['titulo_academico']
            )
            flash('Profesor creado exitosamente!', 'success')
            return redirect(url_for('profesor.index'))
        except Exception as e:
            flash(f'Error al crear profesor: {str(e)}', 'error')
    
    return render_template('profesores/create.html')

@profesor_bp.route('/profesores/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    if request.method == 'POST':
        try:
            model.update(
                profesor_id=id,
                nombre=request.form['nombre'],
                apellido=request.form['apellido'],
                dni=request.form['dni'],
                email=request.form['email'],
                telefono=request.form['telefono'],
                especialidad=request.form['especialidad'],
                titulo_academico=request.form['titulo_academico']
            )
            flash('Profesor actualizado exitosamente!', 'success')
            return redirect(url_for('profesor.index'))
        except Exception as e:
            flash(f'Error al actualizar profesor: {str(e)}', 'error')
    
    profesor = model.get_by_id(id)
    if not profesor:
        flash('Profesor no encontrado', 'error')
        return redirect(url_for('profesor.index'))
    
    return render_template('profesores/edit.html', profesor=profesor)

@profesor_bp.route('/profesores/eliminar/<int:id>', methods=['GET', 'POST'])
def eliminar(id):
    profesor = model.get_by_id(id)
    
    if not profesor:
        flash('Profesor no encontrado', 'error')
        return redirect(url_for('profesor.index'))
    
    if request.method == 'POST':
        try:
            model.delete(id)
            flash('Profesor eliminado exitosamente!', 'success')
            return redirect(url_for('profesor.index'))
        except Exception as e:
            flash(f'Error al eliminar profesor: {str(e)}', 'error')
    
    return render_template('profesores/delete.html', profesor=profesor)