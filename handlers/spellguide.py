import flask
from handlers import copy
from db import posts, users, helpers, creatures
blueprint = flask.Blueprint("spellguide", __name__)
@blueprint.route('/viewspell', methods=['SPELL'])
def view_spells():
    db = helpers.load_db()
    username = flask.request.cookies.get('username')
    password = flask.request.cookies.get('password')
    user = users.get_user(db, username, password)
    if not user:
        flask.flash('You must be logged in to do that.', 'danger')
        return flask.redirect(flask.url_for('login.loginscreen'))
    return flask.render_template("spellguide.html", title=copy.title, subtile=copy.subtitle, user=user, username=username, creatures=creatures.get_creature(db))