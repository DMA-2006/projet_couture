from flask import  current_app, render_template, request, redirect, url_for, Blueprint,flash
from .forms import PostForm
from . import db
from datetime import datetime
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
import os
import uuid

bp = Blueprint("main", __name__)
# ALLOWED_EXTENSIONS={"png","jpg","jpeg","gif","pdf"}

@bp.route('/')
def index():
    return render_template("index.html")

@bp.route("/Client/dashboardclient")
@login_required
def dashboardclient():
    return render_template("Client/dashboard.html", user=current_user)

@bp.route("/Couturier/dashboardcouturier")
@login_required
def dashboardcouturier():
    return render_template("Couturier/dashboard.html", user=current_user)

































# def allowed_file(filename):
#     return "." in filename and filename.rsplit(".",1)[1].lower()in ALLOWED_EXTENSIONS

# @bp.route("/upload", methods=['GET','POST'])
# def upload_file():
#     if request.method=='POST':
#         if "file" not in request.files:
#             flash("Aucun fichier envoyer")
#             return redirect(request.url)
#         file= request.files["file"]

#         if file.filename=="":
#             flash("Aucun fichier sélectionné")
#             return redirect(request.url)
    
#         if file and allowed_file(file.filename):
#             ext= file.filename.rsplit(".",1)[1].lower()
#             new_filename=f"{uuid.uuid4()}.{ext}"

#             save_path = os.path.join(
#             current_app.config["UPLOAD_FOLDER"],
#             new_filename
#             )

#             file.save(save_path)
#             flash("Upload réussi")
#             return redirect(url_for("main.upload_file"))
        
#         flash("type de fichier non autorisé")
#     return render_template("upload.html")
# @bp.route('/')
# def home():
#     return render_template("index.html")
    
# @bp.route('/dashboard')
# @login_required
# def dashboard():
    return render_template('dashboard.html', user=current_user)

# # READ : liste des posts
# @bp.route("/")
# def index():
#     posts = Post.query.order_by(Post.date_creation.desc()).all()
#     return render_template("index.html", posts=posts) # index.html <=> main.index


# # Détails d'un post
# @bp.route("/post/<int:post_id>/detail")
# def detail(post_id):
#     post = Post.query.get_or_404(post_id)
#     return render_template("detail.html", post=post)


# # CREATE post
# @bp.route("/post/create", methods=["GET", "POST"])
# def create():
#     form= PostForm()
#     if form.validate_on_submit():
#         post=Post(
#             categorie=form.categorie.data,
#             description=form.description.data,
#             date_creation=datetime.utcnow(),
#             date_execution=form.date_execution.data
#             )
        
#         db.session.add(post)
#         db.session.commit()
#         return redirect(url_for("main.detail",post_id=post.id))


   
#     return render_template("create.html",form=form)


# # EDIT / UPDATE
# @bp.route("/post/<int:post_id>/edit", methods=["GET", "POST"])
# def edit(post_id):
#     post = Post.query.get_or_404(post_id)
#     form = PostForm(obj=post) # ← Pré-remplit avec les attributs du post
#     if form.validate_on_submit():
#         form.populate_obj(post) # ← Met à jour l'objet
#         db.session.commit()

#         return redirect(url_for('main.detail',post_id=post.id))
#     return render_template('edit.html', form=form, post=post)


# # DELETE
# @bp.route("/post/<int:post_id>/delete", methods=["POST"])
# def delete(post_id):
#     post = Post.query.get_or_404(post_id)
#     db.session.delete(post)
#     db.session.commit()
#     return redirect(url_for("main.index"))



# @bp.route('/upload',methods=['GET','POST'])
# def upload_file():
#     ...

