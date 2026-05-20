{{ form.submit(class_="btn btn-primary") }}


# Add Max Length to Email Field in RegisterForm
email = StringField('Email', validators=[InputRequired(), Email(), Length(max=50)])


# Add Field Description to Email Input
email = StringField('Email', description="Your school email address")