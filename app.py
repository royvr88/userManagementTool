import dash
import os
import sys
import ssl

from database import *
from functions import *
from layout import mainLayout
from callbacks import register_callbacks
from ALGEMEEN.wachtwoorden import get_credentials

import dash_bootstrap_components as dbc

from flask import Flask, redirect, request
from flask_login import LoginManager, login_user, login_required, logout_user, UserMixin, current_user
from users import check_user_credentials
from flask import render_template

# --- Versiecheck ---
try:
    for target_version, updater in [
        (1.0, 'update10'),
        (1.1, 'update11'),
        (1.2, 'update12'),
        (1.3, 'update13'),
        (2.0, 'update20'),
        (2.1, 'update21'),
    ]:
        v = latestVersion()
        version = v[0]
        if version < target_version:
            print(f'Outdated versie. Update draaien naar {target_version}.')
            __import__('update').__dict__[updater]()
except Exception as e:
    print('Kon versie niet checken! Aborted..', e)
    exit()

# --- Flask/Dash Setup ---
server = Flask(__name__)
server.secret_key = get_credentials('flask_secret_key', 'main')['password']
app = dash.Dash(__name__, server=server,
                external_stylesheets=[dbc.themes.SLATE],
                external_scripts=['https://cdn.plot.ly/plotly-locale-nl-latest.js'])

app.config.suppress_callback_exceptions = True
app.layout = mainLayout
register_callbacks(app)

# --- Flask-Login Setup ---
login_manager = LoginManager()
login_manager.init_app(server)
login_manager.login_view = '/login'

class User(UserMixin):
    def __init__(self, id):
        self.id = id

@login_manager.user_loader
def load_user(user_id):
    return User(user_id)

# --- Routes ---
@server.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         username = request.form['username']
#         password = request.form['password']
#         creds = get_credentials('userManagementTool')

#         if check_user_credentials(username, password):
#             user = User(username)
#             login_user(user)
#             return redirect('/')
#         else:
#             return 'Invalid credentials. <a href="/login">Try again</a>'

#     return '''
#         <form action="" method="post">
#             <input type="text" name="username" placeholder="Username"/><br>
#             <input type="password" name="password" placeholder="Password"/><br>
#             <input type="submit" value="Login"/>
#         </form>
#     '''

def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        creds = get_credentials('userManagementTool')

        if check_user_credentials(username, password):
            user = User(username)
            login_user(user)
            return redirect('/')
        else:
            error_message = 'Invalid credentials. Please try again.'
            return render_template('login.html', error=error_message)

    return render_template('login.html')


@server.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/login')

@app.server.before_request
def restrict_dash_views():
    if request.path.startswith('/_dash') or request.path.startswith('/assets'):
        return
    if not current_user.is_authenticated and request.path != '/login':
        return redirect('/login')
ssl_passphrase = get_credentials('SSL passphrase')['password']

creds = get_credentials('userManagementTool')



try:
    if sys.argv[1].lower() in ['test','debug']:
        debug = True
    else:

        import dash_auth
        username = creds['username']
        password = creds['password']
        VALID_USERNAME_PASSWORD_PAIRS = {username: password}

        debug = False 
        # auth = dash_auth.BasicAuth(
        #     app,
        #     VALID_USERNAME_PASSWORD_PAIRS)
except:
    import dash_auth

    username = creds['username']
    password = creds['password']
    VALID_USERNAME_PASSWORD_PAIRS = {username: password}
    debug = False 
    # auth = dash_auth.BasicAuth(
    #     app,
    #     VALID_USERNAME_PASSWORD_PAIRS)
    
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain('robotserver.noordoostpolder.nl.crt', 'robotserver.noordoostpolder.nl.key', ssl_passphrase)

if debug:
    if __name__ == '__main__':
        app.run_server(debug=True,host='localhost', port=8050)
else:
    if __name__ == '__main__':
        app.run_server(debug=False,host='0.0.0.0', port=444, ssl_context=context)