from flask import Blueprint,render_template,redirect,url_for,flash,request
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import login_user, logout_user,login_required,current_user
from .models import User, UserOnlineLog,Client,Couturier

from datetime import datetime
from . import db

auth= Blueprint('auth',__name__)

@auth.route('/register', methods=['GET','POST'])
def register():
    if request.method=='POST':
        nom=request.form.get("nom")
        email=request.form.get("email")
        phone=request.form.get("phone")
        mdp=request.form.get("mdp")
        role=request.form.get("role")
        adress= request.form.get("adresse")
        longitude= request.form.get("longitude")
        latitude= request.form.get("latitude")
        # nomuser=request.form.get("nomuser")
        # email= request.form.get("email")
        # mdp=request.form.get("mdp")

        user=User.query.filter_by(email=email).first()

        if user:
            flash("email deja utilisé","danger")
            return redirect(url_for('auth.register'))
        
        new_user=User(nom=nom, email=email,phone=phone,role=role,adress=adress, 
                     )
        new_user.set_password(mdp)

        db.session.add(new_user)
        db.session.commit()
        if role == "client":
            profile = Client(user_id=new_user.id)
        elif role == "couturier":
            profile = Couturier(user_id=new_user.id,
                                bio="Non renseigné",
                            experience_years=0,
                             speciality="Non définie"
                                )

        db.session.add(profile)
        db.session.commit()
        flash("Compte creé","succès")
        return redirect(url_for('auth.login'))
    return render_template('auth/register.html')

@auth.route('/login',methods=['GET','POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    if request.method=='POST':
        email=request.form.get('email')
        mdp=request.form.get('mdp')
        user= User.query.filter_by(email=email).first()
        if not user or not user.check_password(mdp):
            flash("email ou mot de passe incorect","danger")
            return redirect(url_for('auth.login'))
        login_user(user)
        user.is_online = True
        user.last_seen=datetime.utcnow()
        db.session.add(
            UserOnlineLog(user_id=current_user.id, role=current_user.role)
        )
        
        db.session.commit()
        if user.role == 'couturier':
            flash("connexion Reussite","succès")
            return redirect(url_for('couturier.dashboardcouturier'))
        else:
            if user.role == "admin":
                return redirect(url_for("admin.dashboard"))
            
            return redirect(url_for('client.client_home'))
        
    return render_template('auth/login.html')

@auth.route('/logout')
@login_required
def logout():
    current_user.is_online = False
    current_user.last_seen = datetime.utcnow()
    db.session.commit()
    logout_user()
    flash("Vous avez été déconnecté","info")
    return redirect(url_for('main.index'))