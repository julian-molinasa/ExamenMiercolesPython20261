import random
usuarios_sistema = []  # Aquí se guardan los usuarios registrados


# ─────────────────────────────────────────────
#  1. FUNCIONES DE REGISTRO Y LOGIN
# ─────────────────────────────────────────────

def registrar_usuario():
    """
    Permite crear un nuevo usuario con correo y contraseña.
    Guarda el usuario en la lista 'usuarios_sistema'.
    """
    print("\n╔══════════════════════════════╗")
    print("║        REGISTRO              ║")
    print("╚══════════════════════════════╝")

    correo = input("  Ingresa tu correo: ").strip()

    # Verificar que el correo no esté ya registrado
    for u in usuarios_sistema:
        if u["correo"] == correo:
            print("  ⚠️  Ese correo ya está registrado.")
            return

    password = input("  Ingresa tu contraseña: ").strip()

    # Crear el diccionario del nuevo usuario
    nuevo_usuario = {
        "correo": correo,
        "password": password
    }

    # append → agrega el diccionario al final de la lista
    usuarios_sistema.append(nuevo_usuario)
    print(f"\n  ✅ Usuario '{correo}' registrado exitosamente.")


def login():
    """
    Pide correo y contraseña con máximo 3 intentos.
    Retorna True si el login es exitoso, False si se agotan los intentos.
    """
    print("\n╔══════════════════════════════╗")
    print("║          LOGIN               ║")
    print("╚══════════════════════════════╝")

    MAX_INTENTOS = 3

    for intento in range(MAX_INTENTOS):
        intentos_restantes = MAX_INTENTOS - intento - 1  # Cuántos quedan después de este

        correo = input("  Correo: ").strip()
        password = input("  Contraseña: ").strip()

        # Buscar el usuario en la lista
        usuario_encontrado = None
        for u in usuarios_sistema:
            if u["correo"] == correo and u["password"] == password:
                usuario_encontrado = u
                break  # Sale del for cuando lo encuentra

        if usuario_encontrado:
            print("\n  ✅ Login exitoso. ¡Bienvenido!")
            return True
        else:
            if intentos_restantes > 0:
                print(f"\n  ❌ Credenciales incorrectas. Intentos restantes: {intentos_restantes}")
            else:
                print("\n  🔒 Cuenta bloqueada temporalmente.")
                return False

    return False


# ─────────────────────────────────────────────
#  2. GENERACIÓN DE DATOS - LISTA DE DICCIONARIOS
# ─────────────────────────────────────────────

# Datos de ejemplo para generar usuarios variados
NOMBRES = [
    "Carlos Pérez", "María López", "Juan García", "Ana Martínez",
    "Luis Rodríguez", "Laura Sánchez", "Pedro Gómez", "Sofía Díaz",
    "Miguel Torres", "Valentina Ruiz"
]

def generar_consumos():
    """
    Genera una lista de 30 consumos mensuales aleatorios en KWH.
    Usa append en un bucle para construir la lista.
    """
    consumos = []
    for _ in range(30):
        # Consumo aleatorio entre 50 y 600 KWH
        consumo = round(random.uniform(50, 600), 2)
        consumos.append(consumo)  # append → agrega cada consumo
    return consumos


def crear_usuarios_servicio():
    """
    Crea la lista principal con 10 usuarios del servicio.
    Cada usuario es un diccionario con toda su información.
    """
    usuarios_servicio = []

    estados = ["ACTIVO", "SUSPENDIDO"]

    for i in range(10):
        usuario = {
            "id": i + 1,
            "nombre": NOMBRES[i],
            "documento": str(10000000 + i * 123456),   # Documento simulado
            "estrato": random.randint(1, 6),            # Estrato del 1 al 6
            "consumoEnergetico": generar_consumos(),    # Lista de 30 consumos
            "estado": random.choice(estados)            # ACTIVO o SUSPENDIDO
        }
        usuarios_servicio.append(usuario)  # append → agrega cada usuario a la lista

    return usuarios_servicio


# ─────────────────────────────────────────────
#  3. FUNCIONES DE GESTIÓN DE USUARIOS
# ─────────────────────────────────────────────

def calcular_consumo_promedio(usuario):
    """
    Calcula el consumo promedio mensual de un usuario.
    Recibe un diccionario de usuario y retorna el promedio.
    """
    consumos = usuario["consumoEnergetico"]
    total = sum(consumos)
    promedio = total / len(consumos)
    return round(promedio, 2)


def mostrar_usuarios(usuarios_servicio):
    """
    Muestra todos los usuarios en formato tabla.
    """
    print("\n╔══════════════════════════════════════════════════════════════╗")
    print("║                  LISTA DE USUARIOS DEL SERVICIO              ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print(f"  {'ID':<4} {'Nombre':<22} {'Doc':<12} {'Estrato':<8} {'Promedio KWH':<14} {'Estado'}")
    print("  " + "─" * 70)

    for u in usuarios_servicio:
        promedio = calcular_consumo_promedio(u)
        print(f"  {u['id']:<4} {u['nombre']:<22} {u['documento']:<12} {u['estrato']:<8} {promedio:<14} {u['estado']}")


def ordenar_por_consumo(usuarios_servicio):
    """
    Ordena la lista de usuarios por consumo promedio de menor a mayor.
    Usa sort() con una función lambda como key.
    """
    # sort() → ordena la lista EN SITIO (modifica la original)
    # key=lambda → le dice a sort() por qué campo comparar
    usuarios_servicio.sort(key=lambda u: calcular_consumo_promedio(u))

    print("\n  ✅ Usuarios ordenados por consumo promedio (menor a mayor).")
    mostrar_usuarios(usuarios_servicio)


def agregar_usuario_servicio(usuarios_servicio):
    """
    Agrega un nuevo usuario al servicio.
    Demuestra el uso de append e insert.
    """
    print("\n  ── Nuevo usuario del servicio ──")
    nombre = input("  Nombre completo: ").strip()
    documento = input("  Documento: ").strip()
    estrato = int(input("  Estrato (1-6): ").strip())

    nuevo_id = usuarios_servicio[-1]["id"] + 1 if usuarios_servicio else 1

    nuevo = {
        "id": nuevo_id,
        "nombre": nombre,
        "documento": documento,
        "estrato": estrato,
        "consumoEnergetico": generar_consumos(),
        "estado": "ACTIVO"
    }

    # append → agrega al final
    usuarios_servicio.append(nuevo)
    print(f"\n  ✅ Usuario '{nombre}' agregado con ID {nuevo_id}.")


def suspender_usuario(usuarios_servicio):
    """
    Cambia el estado de un usuario a SUSPENDIDO buscándolo por documento.
    """
    doc = input("\n  Ingresa el documento del usuario a suspender: ").strip()

    for u in usuarios_servicio:
        if u["documento"] == doc:
            u["estado"] = "SUSPENDIDO"
            print(f"  ✅ Usuario '{u['nombre']}' suspendido.")
            return

    print("  ⚠️  Usuario no encontrado.")


def eliminar_usuario(usuarios_servicio):
    """
    Elimina un usuario de la lista usando remove() o pop().
    """
    doc = input("\n  Ingresa el documento del usuario a eliminar: ").strip()

    for i, u in enumerate(usuarios_servicio):
        if u["documento"] == doc:
            nombre = u["nombre"]
            # pop(i) → elimina el elemento en el índice i y lo retorna
            usuarios_servicio.pop(i)
            print(f"  ✅ Usuario '{nombre}' eliminado.")
            return

    print("  ⚠️  Usuario no encontrado.")


def mostrar_consumos_usuario(usuarios_servicio):
    """
    Muestra los 30 consumos de un usuario específico.
    """
    doc = input("\n  Documento del usuario: ").strip()

    for u in usuarios_servicio:
        if u["documento"] == doc:
            consumos = u["consumoEnergetico"]
            print(f"\n  Consumos de {u['nombre']} (KWH por día):")

            for i, c in enumerate(consumos, 1):
                print(f"    Día {i:>2}: {c} KWH")

            print(f"\n  📊 Promedio: {calcular_consumo_promedio(u)} KWH")
            print(f"  📈 Máximo:   {max(consumos)} KWH")
            print(f"  📉 Mínimo:   {min(consumos)} KWH")
            return

    print("  ⚠️  Usuario no encontrado.")


# ─────────────────────────────────────────────
#  4. MENÚS
# ─────────────────────────────────────────────

def menu_usuarios(usuarios_servicio):
    """
    Submenú para gestionar los usuarios del servicio.
    """
    while True:
        print("\n╔══════════════════════════════════╗")
        print("║     GESTIÓN DE USUARIOS          ║")
        print("╠══════════════════════════════════╣")
        print("║  1. Ver todos los usuarios       ║")
        print("║  2. Ordenar por consumo          ║")
        print("║  3. Agregar usuario              ║")
        print("║  4. Suspender usuario            ║")
        print("║  5. Eliminar usuario             ║")
        print("║  6. Ver consumos de un usuario   ║")
        print("║  7. Volver al menú principal     ║")
        print("╚══════════════════════════════════╝")

        opcion = input("  Selecciona una opción: ").strip()

        if opcion == "1":
            mostrar_usuarios(usuarios_servicio)
        elif opcion == "2":
            ordenar_por_consumo(usuarios_servicio)
        elif opcion == "3":
            agregar_usuario_servicio(usuarios_servicio)
        elif opcion == "4":
            suspender_usuario(usuarios_servicio)
        elif opcion == "5":
            eliminar_usuario(usuarios_servicio)
        elif opcion == "6":
            mostrar_consumos_usuario(usuarios_servicio)
        elif opcion == "7":
            break
        else:
            print("  ⚠️  Opción inválida.")


def menu_principal(usuarios_servicio):
    """
    Menú principal que se muestra después del login exitoso.
    """
    while True:
        print("\n╔══════════════════════════════════╗")
        print("║       MENÚ PRINCIPAL             ║")
        print("╠══════════════════════════════════╣")
        print("║  1. Gestionar usuarios           ║")
        print("║  2. Salir                        ║")
        print("╚══════════════════════════════════╝")

        opcion = input("  Selecciona una opción: ").strip()

        if opcion == "1":
            menu_usuarios(usuarios_servicio)
        elif opcion == "2":
            print("\n  👋 Hasta luego.\n")
            break
        else:
            print("  ⚠️  Opción inválida.")


# ─────────────────────────────────────────────
#  5. PUNTO DE ENTRADA DEL PROGRAMA
# ─────────────────────────────────────────────

def main():
    """
    Función principal: controla el flujo completo del programa.
    """
    print("\n🔆 SISTEMA DE GESTIÓN - EMPRESA DE SERVICIOS PÚBLICOS 🔆")

    # Generar los 10 usuarios del servicio al iniciar
    usuarios_servicio = crear_usuarios_servicio()

    while True:
        print("\n╔══════════════════════════════════╗")
        print("║         ACCESO AL SISTEMA        ║")
        print("╠══════════════════════════════════╣")
        print("║  1. Registrarse                  ║")
        print("║  2. Iniciar sesión               ║")
        print("║  3. Salir                        ║")
        print("╚══════════════════════════════════╝")

        opcion = input("  Selecciona una opción: ").strip()

        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            if login():
                menu_principal(usuarios_servicio)
        elif opcion == "3":
            print("\n  👋 Hasta luego.\n")
            break
        else:
            print("  ⚠️  Opción inválida.")


# Ejecutar el programa
if __name__ == "__main__":
    main()
