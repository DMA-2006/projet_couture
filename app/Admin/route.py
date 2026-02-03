from flask import render_template, jsonify,flash,redirect,url_for,request
from flask_login import login_required
from datetime import datetime, timedelta
from app.Admin import admin
from app.utils.decorators import admin_required
from app.Admin.service import (
    couturier_online_per_day,  # Renommer l'import
    all_user,
    all_client
)
from app import db  # Importez db si nécessaire
from sqlalchemy import func
from app.models import UserOnlineLog,Commande,Couturier  # Importez le modèle

@admin.route("/dashboard")
@login_required
@admin_required
def dashboard():
 
    
    # Utilisez la fonction locale (ou importée selon votre besoin)
    total_couturier_en_ligne = couturier_online_per_day()
    total_client = all_client()
    
    return render_template(
        "Admin/dashboard.html",
        total_couturier_en_ligne=total_couturier_en_ligne,
        total_client=total_client,
    )

@admin.route("/api/couturier-online")
@login_required
@admin_required
def couturier_online_chart():
    # Appeler la fonction locale
    return jsonify(couturier_online_per_day(7))

@admin.route("/user")
@login_required
# L’utilisateur DOIT être connecté
@admin_required
# L’utilisateur DOIT être admin
def user():
     user_all =  all_user()
     return render_template(
          "Admin/user.html",
         users=user_all
    )
@admin.route("/commande")
@login_required
# L’utilisateur DOIT être connecté
@admin_required
# L’utilisateur DOIT être admin
def commandes_en_attente():
    commandes = Commande.query.filter_by(status="en_attente").all()
    couturiers = Couturier.query.all()
    return render_template(
        "Admin/commande.html",
        commandes=commandes,
        couturiers=couturiers
    )



@admin.route("/commandes/<int:commande_id>/assigner", methods=["POST"])
@login_required
@admin_required
def assigner_couturier(commande_id):
    commande = Commande.query.get_or_404(commande_id)
    couturier_id = request.form.get("couturier_id")
    couturier = Couturier.query.get(couturier_id)
    if not couturier:
        flash("Couturier invalide", "danger")
        return redirect(url_for("admin.commandes_en_attente"))
    commande.couturier_id = couturier.id
    commande.status = "en_cours"
    db.session.commit()
    flash("Couturier assigné avec succès", "success")
    return redirect(url_for("admin.commandes_en_attente"))
