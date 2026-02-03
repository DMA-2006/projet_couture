from flask import render_template, redirect, url_for, session,request,flash
from app.models import Modele,Client,User,Commande,CommandeItem
from app.couturier import couturier
from app import db
from flask_login import current_user,login_required







@couturier.route("/dashboardcouturier")
def dashboardcouturier():

    couturier=current_user.couturier_profile
    total_commande=Commande.query.filter_by(couturier_id=couturier.id).count()
    total_montant = db.session.query(
    func.coalesce(func.sum(Commande.total_price), 0)
        ).filter(
            Commande.couturier_id == couturier.id
        ).scalar()
    total_acceptees = Commande.query.filter_by(
        couturier_id=couturier.id,
        status="acceptee"
    ).count()
    return render_template("Couturier/dashboard.html",  total_commande=total_commande, total_montant=total_montant, total_acceptees= total_acceptees)




@couturier.route("/commandes")
@login_required
def commande_couturier():

    couturier=current_user.couturier_profile
    if not couturier:
        flash("Accès réservé aux couturier", "danger")
        return redirect(url_for("auth.login"))
    page = request.args.get('page', 1, type=int)  # page actuelle
    per_page = 5  # commandes par page
    
    commandes = Commande.query.filter_by(couturier_id=couturier.id)\
                              .order_by(Commande.created_at.desc())\
                              .paginate(page=page, per_page=per_page)
    return render_template(
            "Couturier/commandes.html",
            commandes=commandes
      )

@couturier.route('/commande/<int:id>/accepter', methods=['POST'])
@login_required
def accepter_commande(id):

    couturier = current_user.couturier_profile
    commande = Commande.query.get_or_404(id)

    if not couturier or commande.couturier_id != couturier.id:
        flash("Accès refusé", "danger")
        return redirect(url_for("couturier.commande_couturier"))

    commande.status = "acceptee"
    db.session.commit()

    flash("Commande acceptée", "success")
    return redirect(url_for("couturier.commande_couturier"))


@couturier.route('/commande/<int:id>/refuser',methods=['POST'])
@login_required
def refuser_commande(id):
    couturier=current_user.couturier_profile
    commande = Commande.query.get_or_404(id)
    if not couturier or commande.couturier_id != couturier.id:
        flash("Accès refusé", "danger")
        return redirect(url_for("couturier.commande_couturier"))
    try:
        # Supprimer les items
        CommandeItem.query.filter_by(commande_id=commande.id).delete()
        # Supprimer la commande
        db.session.delete(commande)
        db.session.commit()
        flash("Commande refusée et supprimée ", "success")
    except Exception:
        db.session.rollback()
        flash("Erreur lors de la suppression ", "danger")
    

    db.session.commit()

    flash("Commande refusée")
    return redirect(url_for('couturier.commande_couturier'))



@couturier.route('/commande/<int:id>/terminer', methods=['POST'])
@login_required
def terminer_commande(id):

    couturier = current_user.couturier_profile
    commande = Commande.query.get_or_404(id)

    if not couturier or commande.couturier_id != couturier.id:
        flash("Accès refusé", "danger")
        return redirect(url_for("couturier.commande_couturier"))

    if commande.status != "acceptee":
        flash("Commande non éligible", "warning")
        return redirect(url_for("couturier.commande_couturier"))

    commande.status = "terminee"
    db.session.commit()

    flash("Commande marquée comme terminée", "success")
    return redirect(url_for("couturier.commande_couturier"))


@couturier.route("/Mon-catalogue", methods=['GET', 'POST'])
def mon_catalogue():
        
        if request.method == 'POST':
        # Récupérer les données du formulaire
            nom = request.form.get('nom')
            description = request.form.get('description')
            prix = request.form.get('prix')
            image_url = request.form.get('image_url')  # nom du fichier dans /static/images/
            couturier_id = request.form.get('couturier_id')  # facultatif

            # Créer l'objet Modele
            nouveau_modele = Modele(
                nom=nom,
                description=description,
                prix=int(prix),
                image_url=image_url,
                couturier_id=couturier_id if couturier_id else None
            )

            # Ajouter à la base
            db.session.add(nouveau_modele)
            db.session.commit()

           # Message de confirmation côté couturier
            flash("✅ Modèle ajouté avec succès ! Il est maintenant visible côté client.", "success")

            # ⚠️ ON NE REDIRIGE PAS
            return render_template('Couturier/mon_catalogue.html')

    # Si GET, afficher le formulaire
    
        return render_template('Couturier/mon_catalogue.html')



from sqlalchemy import func
from collections import OrderedDict
@couturier.route("/stats/prix-par-commande")
@login_required
def stats_prix_par_commande():
    couturier = current_user.couturier_profile

    if not couturier:
        return {}

    commandes = Commande.query.filter_by(
        couturier_id=couturier.id,
    ).order_by(Commande.created_at.asc()).all()

    data = {}
    for cmd in commandes:
        label = f"Commande{cmd.id}"
        data[label] = float(cmd.total_price)

    return data

