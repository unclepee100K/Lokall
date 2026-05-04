from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, TextAreaField, FloatField, BooleanField
from wtforms.validators import DataRequired, Length, ValidationError, EqualTo, Optional
from lokal.models import User

CATEGORY_CHOICES = [
    ('Solar', 'Solar Energy'),
    ('Tech', 'Electronics & Tech'),
    ('Bales', 'Clothing Bales'),
    ('Agri', 'Farming & Agri'),
    ('Fashion', 'Fashion'),
    ('Furniture', 'Furniture'),
    ('Vehicles', 'Cars & Transport'),
    ('Other', 'Other')
]

CONDITION_CHOICES = [
    ('New', 'New'),
    ('Used - Excellent', 'Used - Excellent'),
    ('Used - Fair', 'Used - Fair')
]

CITY_CHOICES = [
    ('Harare', 'Harare'),
    ('Bulawayo', 'Bulawayo'),
    ('Mutare', 'Mutare'),
    ('Gweru', 'Gweru'),
    ('Kwekwe', 'Kwekwe'),
    ('Masvingo', 'Masvingo'),
    ('Marondera', 'Marondera'),
    ('Other', 'Other')
]

class RegistrationForm(FlaskForm):
    phone_number = StringField('Phone Number (e.g., 0777123456)', validators=[DataRequired(), Length(min=9, max=15)])
    display_name = StringField('Display Name', validators=[DataRequired(), Length(min=2, max=100)])
    location_city = SelectField('City', choices=CITY_CHOICES, validators=[DataRequired()])
    whatsapp_linked = BooleanField('Enable WhatsApp Contact', default=True)
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')
    
    def validate_phone_number(self, field):
        user = User.query.filter_by(phone_number=field.data).first()
        if user:
            raise ValidationError('Phone number already registered. Please login.')

class LoginForm(FlaskForm):
    phone_number = StringField('Phone Number', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')

class ProductForm(FlaskForm):
    title = StringField('Product Title', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('Description', validators=[DataRequired()])
    category = SelectField('Category', choices=CATEGORY_CHOICES, validators=[DataRequired()])
    price_usd = FloatField('Price (USD)', validators=[DataRequired()])
    price_zig = FloatField('Price (ZiG) - Optional', validators=[Optional()])
    condition = SelectField('Condition', choices=CONDITION_CHOICES, validators=[DataRequired()])
    image_url_main = StringField('Main Image URL (Cloudinary or similar)', validators=[Optional()])
    submit = SubmitField('Post Listing')

class ReviewForm(FlaskForm):
    rating = SelectField('Rating', choices=[(1, '1 star'), (2, '2 stars'), (3, '3 stars'), (4, '4 stars'), (5, '5 stars')], coerce=int)
    comment = TextAreaField('Comment (optional)')
    submit = SubmitField('Submit Review')
