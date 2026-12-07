from firebase_admin import db

ref = db.reference('server/saving-data/fireblog')
users_ref = ref.child('users')