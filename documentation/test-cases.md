# Casos de Prueba — Módulo de Autenticación

## Alcance
Validación funcional y negativa del inicio de sesión (`src/auth.py`).

## Tabla de casos de prueba

| ID | Escenario | Precondiciones | Datos de entrada | Resultado esperado | Estado |
| --- | --- | --- | --- | --- | --- |
| TC-AUTH-001 | Login exitoso con credenciales válidas | Usuario `franco` registrado | `username="franco"`, `password="demo123"` | Retorna `True` (acceso concedido) | PASSED |
| TC-AUTH-002 | Login fallido por contraseña incorrecta | Usuario `franco` registrado | `username="franco"`, `password="incorrecta"` | Retorna `False` (acceso denegado) | PASSED |
| TC-AUTH-003 | Login fallido por usuario inexistente | Usuario no registrado | `username="desconocido"`, `password="demo123"` | Retorna `False` (acceso denegado) | PASSED |
| TC-AUTH-004 | Login con campo usuario vacío | Ninguna | `username=""`, `password="demo123"` | Retorna `False` | Pendiente |
| TC-AUTH-005 | Login con campo contraseña vacío | Usuario `franco` registrado | `username="franco"`, `password=""` | Retorna `False` | Pendiente |
| TC-AUTH-006 | Sensibilidad a mayúsculas en usuario | Usuario `franco` registrado | `username="Franco"`, `password="demo123"` | Retorna `False` | Pendiente |
