from flask import Blueprint,render_template,session,request,redirect
from models.user_model import search_users
from models.user_model import delete_user,update_profile,update_password
from models.videos_model import get_videos
from models.user_model import get_user_by_username
from models.connection_model import send_request
from models.connection_model import get_received_requests
from models.connection_model import accept_request, reject_request
from models.chat_model import get_chat_users
from models.connection_model import get_requested_mentors,get_request_status
from models.connection_model import get_requested_mentors


user_bp = Blueprint('user',__name__)

@user_bp.route('/dashboard')

def dashboard():

    username = session.get('user')

    return render_template(
        "dashboard.html",
        username=username
    )


@user_bp.route('/search',methods=['POST'])
def search():

    skill=request.form.get('skill','').strip()

    if not skill:
        return render_template("dashboard.html",users=[])
    
    users=search_users(skill)

    current_user=session['user']

    users=[u for u in users if u['username']!=current_user]

    if users:
        return render_template(
        "dashboard.html",
        users=users,
        username=session['user'])

    else:

        videos=get_videos(skill)

        return render_template(
        "dashboard.html",
        videos=videos
        )

@user_bp.route('/profile')
def profile():

    username = session.get('user')

    if not username:
        return redirect('/login')

    user = get_user_by_username(username)

    requests = get_received_requests(username)

    chats = get_chat_users(username)

    mentors = get_requested_mentors(username)

    return render_template(
        "profile.html",
        user=user,
        requests=requests,
        chats=chats,
        mentors=mentors
    )

@user_bp.route('/edit_profile',methods=['POST'])

def edit_profile():

    email = request.form['email']
    phone = request.form['phone']
    education = request.form['education']
    skill = request.form['skill']
    user = session['user']
    update_profile(user,email,phone,education,skill)

    return redirect('/profile')

@user_bp.route('/change_password',methods=['POST'])

def change_password():

    update_password(session['user'],request.form['new'])

    return redirect('/profile')

@user_bp.route('/delete_account')

def delete_account():

    delete_user(session['user'])

    session.clear()

    return redirect('/')

@user_bp.route('/mentor/<username>')
def mentor_page(username):

    user = get_user_by_username(username)
    status=get_request_status(session.get('user'),username)

    return render_template(
        "mentor.html",
        user=user,
        status=status
    )

from models.connection_model import send_request

@user_bp.route('/send_request/<mentor>/<req_type>')
def send_request_route(mentor,req_type):

    send_request(session['user'],mentor,req_type)

    return redirect('/mentor/'+mentor)



@user_bp.route('/accept_request/<int:id>')
def accept(id):

    accept_request(id)


    return redirect('/profile')

@user_bp.route('/reject_request/<int:id>')
def reject(id):

    reject_request(id)

    return redirect('/profile')