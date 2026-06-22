def test_reserva_correcta():
    nombre = "Ivanna"
    correo = "ivannad737@gmail.com"

    assert nombre != ""
    assert "@" in correo


def test_nombre_vacio():
    nombre = ""

    assert nombre == ""


def test_correo_valido():
    correo = "ivannad737@gmail.com"

    assert "@" in correo