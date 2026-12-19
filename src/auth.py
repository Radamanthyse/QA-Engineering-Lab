def authenticate(username, password, users):
  if username not in users:
    return False
  if users[username] != password:
    return False
  return True
