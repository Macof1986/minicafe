import sqlite3
DB = "minicafe.db"
    #Creo el metodo  tablas y dentro realizo la creación e incerción
def crear_tablas():
    conexion = sqlite3.connect(DB)
    cursor = conexion.cursor()

    # Creación de tabla paquetes
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS paquetes (
        id_paquete INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        descripcion TEXT,
        precio REAL NOT NULL)
    """)
    # Creación de tabla ventas
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ventas (
        id_venta INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT,
        id_paquete INTEGER,
        FOREIGN KEY (id_paquete) REFERENCES paquetes(id_paquete)
    )
    """)
    conexion.commit()
    conexion.close()

    #Creo un metodo para ingresar datos en la tabla paquetes
def ingresar_paquetes():
    conexion = sqlite3.connect(DB)
    cursor = conexion.cursor()

    # Validación antes de insertar datos
    cursor.execute("SELECT COUNT(*) FROM paquetes")
    cantidad = cursor.fetchone()[0]

    if cantidad == 0:
        paquetes = [
            (1,'Desayunito','Huevos, tostadas, café y jugo',50),
            (2, 'Almuercito', 'Pollo a la plancha, arroz y bebida', 80),
            (3, 'Ensaladita', 'Ensalada de pollo, sopa, y bebida', 60),
            (4, 'Comidita', 'Sándwich de pollo, papas fritas y bebida', 70),
            (5, 'Postrecito', 'Postre del dia y malteada', 80)
        ]
        cursor.executemany("""
            INSERT INTO paquetes (id_paquete, nombre, descripcion, precio)
            VALUES (?, ?, ?, ?)
        """, paquetes)
    conexion.commit()
    conexion.close()

#Creo un metodo para ingresar datos en la tabla ventas
def ingresar_ventas():
    conexion = sqlite3.connect(DB)
    cursor = conexion.cursor()

    # Validación antes de insertar datos
    cursor.execute("SELECT COUNT(*) FROM ventas")
    cantidad = cursor.fetchone()[0]

    if cantidad == 0:
        ventas = [
            ('2020-01-15 13:00:00', 3),
            ('2020-01-15 14:00:00', 1),
            ('2020-01-15 15:00:00', 3),
            ('2020-01-15 16:00:00', 4),
            ('2020-01-15 18:00:00', 5)
        ]

        cursor.executemany("""
            INSERT INTO ventas (fecha, id_paquete)
            VALUES (?, ?)
        """, ventas)
    conexion.commit()
    conexion.close()

# Se crea la funcion reporte diario y dentro la logica necesaria
def reporte_diario():
    conexion = sqlite3.connect(DB)
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT p.nombre, v.fecha, p.precio
        FROM ventas v
        JOIN paquetes p ON v.id_paquete = p.id_paquete
    """)

    datos = cursor.fetchall()
    total = 0

    print("\n===== REPORTE DIARIO =====\n")

    for nombre, fecha, precio in datos:
        print(f"{nombre:<15} {fecha}")
        total += precio

    print("\n--------------------------")
    print(f"TOTAL: {total:.2f}")

    conexion.close()

