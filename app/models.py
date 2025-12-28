from  app import db 
from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash



class User(UserMixin, db.Model):
    __tablename__ = "users" 
    id= db.Column(db.Integer, primary_key=True)
    role= db.Column(db.String(100),nullable=False ,default="client")
    nom= db.Column(db.String(150),nullable=False)
    email= db.Column(db.String(200),nullable=False, unique=True)
    mdp=db.Column(db.String(255),nullable=False)
    phone=db.Column(db.String(20) , nullable=False, )
    adress= db.Column(db.String(200),nullable=True, default="non renseigné")
    latitude=db.Column(db.Float,nullable=True, default=0.0)
    longitude=db.Column(db.Float,nullable=True, default=0.0)
    created_at= db.Column(db.DateTime,default=datetime.utcnow,nullable=False)


    def set_password(self,password):
        self.mdp= generate_password_hash(password)
    
    def check_password(self,password):
        return check_password_hash(self.mdp,password)
    
    couturier_profile = db.relationship("Couturier", backref="users", uselist=False)
    client_profile = db.relationship("Client", backref="users", uselist=False)

class Couturier(db.Model):
   
    id= db.Column(db.Integer, primary_key=True)
    user_id=db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False )
    bio=db.Column(db.Text, nullable=False)
    experience_years= db.Column(db.Integer, nullable=False)
    speciality= db.Column(db.String(200), nullable=False)
    rating_avg= db.Column(db.Float, nullable=True)
    total_reviews= db.Column(db.Integer, nullable=True)

    services = db.relationship("Service", backref="couturier")
    portfolio_items = db.relationship("Portfolio", backref="couturier")
    analytics = db.relationship("AnalyticsCache", backref="couturier", uselist=False)

class Client(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    commande = db.relationship("Commande", backref="client")
    measures = db.relationship("Measures", backref="client")


class Commande(db.Model) :
    id= db.Column(db.Integer, primary_key=True)
    client_id=db.Column(db.Integer, db.ForeignKey('client.id'), nullable=False)
    couturier_id=db.Column(db.Integer, db.ForeignKey('couturier.id'), nullable=False)
    service_id=db.Column(db.Integer, db.ForeignKey('service.id'), nullable=False)
    status=db.Column(db.String(200), nullable=False)
    total_price=db.Column(db.Float, nullable=False)
    instructions= db.Column(db.Text, nullable=False)
    created_at=db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at= db.Column(db.DateTime, default=datetime.utcnow,onupdate=datetime.utcnow, nullable=False)


    service = db.relationship("Service",backref="commande")
    reviews = db.relationship("Reviews", backref="commande", uselist=False)
    measures = db.relationship("Measures", backref="commande")

class Measures(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    client_id=db.Column(db.Integer, db.ForeignKey('client.id'), nullable=False)
    message_id=db.Column(db.Integer, db.ForeignKey('message.id'), nullable=False)
    data_json=db.Column(db.JSON, nullable=False)
    message_id=db.Column(db.Integer, db.ForeignKey('message.id'), nullable=False)
    commande_id = db.Column(db.Integer,db.ForeignKey("commande.id"),nullable=False )


class Message(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    sender_id= db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    receiver_id=db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    content= db.Column(db.Text, nullable=False)
    is_read= db.Column(db.Boolean, default=False)
    created_at= db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

class Paiement(db.Model):
    id = db.Column(db.Integer, primary_key=True )
    commande_id = db.Column( db.Integer, db.ForeignKey("commande.id"), nullable=False, unique=True )
    montant = db.Column(db.Float, nullable=False)
    mode = db.Column( db.String(100),nullable=False)
    statut = db.Column( db.String(100), nullable=False, default="en_attente")
    date_paiement = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    commande = db.relationship("Commande",backref=db.backref("paiement", uselist=False))

class Portfolio(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    couturier_id=db.Column(db.Integer, db.ForeignKey('couturier.id'), nullable=False)
    image_url=db.Column(db.String(200),nullable=False)
    description=db.Column(db.Text,nullable=False)
    created_at= db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class Service(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    couturier_id=db.Column(db.Integer, db.ForeignKey('couturier.id'), nullable=False)
    nom= db.Column(db.String(100), nullable=False)
    description= db.Column(db.Text, nullable=False)
    price= db.Column(db.Float,nullable=False)
    duration= db.Column(db.Integer, nullable=False)

class AnalyticsCache(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    couturier_id=db.Column(db.Integer, db.ForeignKey('couturier.id'), nullable=False)
    total_revenue=db.Column(db.Float, nullable=False)
    monthly_data= db.Column(db.JSON, nullable=False)
    updated_at= db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow ,nullable=False)


class Reviews(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    message_id=db.Column(db.Integer, db.ForeignKey('message.id'), nullable=False)
    rating=db.Column(db.Integer, nullable=False)
    comment= db.Column(db.Text, nullable=False)
    created_at= db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    commande_id = db.Column(db.Integer,db.ForeignKey("commande.id"),nullable=False )
