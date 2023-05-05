import flask
from handlers import copy
from db import posts, users, helpers, creatures
blueprint = flask.Blueprint("magicalcreatureguide", __name__)
@blueprint.route('/viewcreature', methods=['CREATURE'])
def view_creatures():
    db = helpers.load_db()
    username = flask.request.cookies.get('username')
    password = flask.request.cookies.get('password')
    user = users.get_user(db, username, password)
    if not user:
        flask.flash('You must be logged in to do that.', 'danger')
        return flask.redirect(flask.url_for('login.loginscreen'))
<<<<<<< handlers/magicalcreatureguide.py
    return flask.render_template("magicalcreatureguide.html", title=copy.title, subtile=copy.subtitle, user=user, username=username, creatures=creatures.get_creature(db))
    
=======
    return flask.render_template("magicalcreatureguide.html", title=copy.title, subtile=copy.subtitle, user=user, username=username, creatures=creatures.get_creature(db))
>>>>>>> handlers/magicalcreatureguide.py
