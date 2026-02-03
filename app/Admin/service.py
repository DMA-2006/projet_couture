from sqlalchemy import Integer, func,cast
from datetime import datetime, timedelta
from app import db
from app.models import Paiement, User, UserOnlineLog
import locale









def couturier_online_per_day(days=7):
    start_date = datetime.utcnow() - timedelta(days=days)

    results = (
        db.session.query(
            func.date(UserOnlineLog.connected_at).label("day"),
            func.count(UserOnlineLog.id)
        )
        .filter(
            UserOnlineLog.role == "couturier",
            UserOnlineLog.connected_at >= start_date
        )
        .group_by(func.date(UserOnlineLog.connected_at))
        .order_by(func.date(UserOnlineLog.connected_at))
        .all()
    )
    locale.setlocale(locale.LC_TIME, "fr_FR.UTF-8")
    return {
        
        r.day.strftime("%A %d %B"): r[1]
        for r in results
    }

def all_client():
    all=(
        db.session.query(func.count(User.id)).filter(User.role=="client").scalar()
    )
    return all

def create_admin():
    from app import db
    from app.models import User
    from werkzeug.security import generate_password_hash

    admin = User.query.filter_by(role="admin").first()
    if admin:
        return admin

    admin = User(
        nom="Administrateur",
        email="admin@gmail.com",
        mdp=generate_password_hash("admin123"),
        role="admin",
        phone="00000000",          
        adress="non renseigné",
        latitude=0.0,
        longitude=0.0,
        is_online=True,
    )
    db.session.add(admin)
    db.session.commit()
    return admin


def all_user():
    return (User.query.order_by(User.created_at.desc()).all())
