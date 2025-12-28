from flask_wtf import FlaskForm
from wtforms import StringField,TextAreaField,SubmitField,EmailField,DateTimeField,IntegerField,FloatField,DateField
from wtforms.validators import DataRequired,Length

class PostForm(FlaskForm):
    categorie= TextAreaField("categorie",validators=[DataRequired()])
    description= StringField("content",validators=[DataRequired()])
    date_execution=DateField("date d'execution",validators=[DataRequired()])
    submit= SubmitField("enregistrer")





    