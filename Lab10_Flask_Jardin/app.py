# Sort Students Alphabetically Before Displaying
students = Student.query.order_by(Student.full_name).all()

# Add 404 Error Handler to app.py
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


# Prevent Duplicate Email Registration
existing_user = User.query.filter_by(email=form.email.data).first()
if existing_user:
    flash("Email already registered.")
    return redirect(url_for('register'))


# Print Form Validation Result
if form.validate_on_submit():
    print("Form submitted!")
else:
    print("Validation failed.")