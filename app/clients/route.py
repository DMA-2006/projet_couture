from flask import render_template, redirect, url_for, session,request,flash
from app.models import Modele,Client,User,Commande,CommandeItem,Couturier
from app.clients import client
from app import db
from flask_login import current_user,login_required
from sqlalchemy import func

@client.route('/client/dashboardClient')
def client_home():
    page=request.args.get("page",1,type=int)
    modeles = Modele.query.order_by(Modele.id.desc()).paginate(
        page=page,
        per_page=6,
        error_out=False
    )
    
    return render_template('Client/dashboard.html', 
                           modeles=modeles.items,
                           pagination=modeles
                           )

@client.route("/client/add-to-cart/<int:modele_id>")
def add_to_cart(modele_id):
    cart = session.get('cart', [])

    # éviter les doublons
    if modele_id not in cart:
        cart.append(modele_id)

    session['cart'] = cart

    flash("Modèle ajouté au panier ✅", "success")
    return redirect(url_for('client.client_home'))

@client.route("/client/remove-from-cart/<int:modele_id>")
def remove_from_cart(modele_id):
    cart = session.get('cart', [])

    if modele_id in cart:
        cart.remove(modele_id)

    session['cart'] = cart
    flash("Modèle retiré du panier ❌", "info")

    return redirect(url_for('client.client_cart'))


@client.route('/client/cart/')
def client_cart():
    cart = session.get('cart', [])
    modeles = Modele.query.filter(Modele.id.in_(cart)).all()
    total = sum(m.prix for m in modeles)

    return render_template(
        "Client/client_cart.html",
        modeles=modeles,
        total=total
    )


@client.route('/client/orders')
@login_required
def client_orders():
    client_profile = Client.query.filter_by(user_id=current_user.id).first()

    if not client_profile:
        flash("Profil client introuvable", "danger")
        return redirect(url_for('client.client_home'))

    commandes = Commande.query.filter_by(
        client_id=client_profile.id
    ).order_by(Commande.created_at.desc()).all()

    return render_template(
        'Client/client_orders.html',
        commandes=commandes
    )




def get_available_couturier():
    return (
        User.query
        .filter_by(role="couturier")
        .outerjoin(Commande, Commande.couturier_id == User.id)
        .group_by(User.id)
        .order_by(func.count(Commande.id))
        .first()
    )
@client.route('/confirm-order', methods=['POST'])
@login_required
def confirm_order():
    cart = session.get('cart', [])

    if not cart:
        flash("Votre panier est vide 🛒", "warning")
        return redirect(url_for('client.client_cart'))

    # 🔹 récupérer le client (TABLE client)
    client_profile = Client.query.filter_by(user_id=current_user.id).first()
    if not client_profile:
        flash("Profil client introuvable", "danger")
        return redirect(url_for('client.client_home'))

    # 🔹 calcul total
    modeles = Modele.query.filter(Modele.id.in_(cart)).all()
    total_price = sum(m.prix for m in modeles)

    # 🔹 assignation automatique couturier
    couturier = get_available_couturier()
    couturier_id = Couturier.query.filter_by(user_id=current_user.id).first()

    # 🔹 création commande
    commande = Commande(
        client_id=client_profile.id,   # ✅ client.id
        user_id=current_user.id,        # ✅ users.id
        couturier_id=None,
        service_id=None,                # assigné plus tard
        status="en_attente",
        total_price=total_price,
        instructions=None
    )

    db.session.add(commande)
    db.session.flush()  # 🔥 pour récupérer commande.id

    # 🔹 créer les items
    for modele in modeles:
        item = CommandeItem(
            commande_id=commande.id,
            modele_id=modele.id,
            prix=modele.prix,
            quantite=1
        )
        db.session.add(item)

    db.session.commit()

    session.pop('cart', None)

    flash("Commande Valideé avec succès ✅", "success")
    return redirect(url_for('client.client_orders'))

@client.route("/commande/<int:commande_id>/supprimer", methods=["POST"])
@login_required
def delete_order(commande_id):
    commande = Commande.query.get_or_404(commande_id)

    # 🔐 sécurité : la commande appartient au client connecté
    if commande.user_id != current_user.id:
        flash("Accès refusé ❌", "danger")
        return redirect(url_for("client.client_orders"))

    # ⛔ statut bloquant
    if commande.status != "en_attente":
        flash("Impossible de supprimer une commande déjà traitée ❌", "warning")
        return redirect(url_for("client.client_orders"))

    try:
        # 🔥 supprimer d'abord les items
        CommandeItem.query.filter_by(commande_id=commande.id).delete()

        # 🔥 supprimer la commande
        db.session.delete(commande)
        db.session.commit()

        flash("Commande supprimée avec succès 🗑️", "success")

    except Exception as e:
        db.session.rollback()
        flash("Erreur lors de la suppression ❌", "danger")

    return redirect(url_for("client.client_orders"))
