from src.auth import authenticate

users = {"franco": "demo123"}


def test_login_correcto():
  resultado = authenticate("franco", "demo123", users)
  assert resultado == True


def test_password_incorrecta():
  resultado = authenticate("franco", "incorrecta", users)
  assert resultado == False


def test_usuario_inexistente():
  resultado = authenticate("desconocido", "demo123", users)
  assert resultado == False
