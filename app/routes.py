from flask import Blueprint, render_template, Flask, request, redirect, url_for, flash 
from .decorators import login_required, role_required
from .models import db, Student
bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    students = Student.query.all()
    return render_template ('admin/index.html', students=students)

@bp.route("/dashboard")
@login_required
def dashboard():
    students = Student.query.all()
    return render_template('dashboard.html', students=students)

@bp.route("/admin")
@login_required
@role_required("admin")
def admin_area():
    students = Students.query.all()
    return render_template('admin/index.html', students=students)

#crud operation


@bp.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        course = request.form['course']
        new_student = Student(name=name, email=email, course=course)
        db.session.add(new_student)
        db.session.commit()
        flash('Student added successfully!')
        return redirect(url_for('main.index'))
    return render_template('admin/add.html')

# --- Update Route ---
@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    student = Student.query.get_or_404(id)
    if request.method == 'POST':
        student.name = request.form['name']
        student.email = request.form['email']
        student.course = request.form['course']
        db.session.commit()
        flash('Student updated successfully!')
        return redirect(url_for('main.index'))
    return render_template('admin/edit.html', student=student)

# --- Delete Route ---
@bp.route('/delete/<int:id>')
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    flash('Student deleted successfully!')
    return redirect(url_for('main.index'))

if __name__ == '__main__':
    app.run(debug=True)