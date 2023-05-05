import time
import tinydb

def add_post(db, user, text):
    posts = db.table('posts')
    posts.insert({'user': user['username'], 'text': text, 'time': time.time()})

def get_posts(db, user):
    posts = db.table('posts')
    Post = tinydb.Query()
    return posts.search(Post.user==user['username'])
def add_like(db, user, like):
    likes = db.table('likes')
    likes.insert({'user':user['username'], 'likes':like})
    # add if statement to feed so that like > unlike after clicked
    
def get_likes(db, user):
    likes = db.table('likes')
    Like = tinydb.Query()
    return likes.search(Like.user==user['username'])

def delete_post(db, user, post):
    posts = db.table('posts')
    for i in posts:
        for j in i:
            if j == post:
                return posts.remove(j)