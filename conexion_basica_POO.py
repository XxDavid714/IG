import psycopg2
from abc import ABC, abstractmethod
from contextlib import closing


class Conexion(ABC):
    @abstractmethod
    def conectar(self):
        pass
    @abstractmethod
    def desconectar(self):
        pass

class ConexionPostgreSQL(Conexion):
    def __init__(self, host, puerto, base_datos, usuario, password):
        self.host = host
        self.puerto = puerto
        self.base_datos = base_datos
        self.usuario = usuario
        self.password = password

    def conectar(self):
        return psycopg2.connect(
            host=self.host,
            port=self.puerto,
            dbname=self.base_datos,
            user=self.usuario,
            password=self.password
        )


class TablaUsuarios:
    def __init__(self, conexion):
        self.conexion = conexion

    def recrear(self):
        with self.conexion.cursor() as cursor:
            cursor.execute("DROP TABLE IF EXISTS usuarios2;")
            cursor.execute("""
                CREATE TABLE usuarios2 (
                    id SERIAL PRIMARY KEY,
                    nombre VARCHAR(100),
                    email VARCHAR(100) UNIQUE
                );
            """)


class RepositorioUsuarios:
    def __init__(self, conexion):
        self.conexion = conexion

    def insertar(self, nombre, email):
        with self.conexion.cursor() as cursor:
            cursor.execute(
                "INSERT INTO usuarios2 (nombre, email) VALUES (%s, %s);",
                (nombre, email)
            )


def ejecutar(conexion: Conexion):
    with closing(conexion.conectar()) as con:
        # Confirma ambas operaciones juntas o las revierte si hay un error.
        with con:
            tabla = TablaUsuarios(con)
            repositorio = RepositorioUsuarios(con)

            tabla.recrear()
            repositorio.insertar("Juan Pérez", "juan.perez@example.com")

    print("¡Tabla recreada y usuario insertado con éxito!")


if __name__ == "__main__":
    conexion = ConexionPostgreSQL(
        "localhost", 5432, "david", "postgres", "Lzqpvas7$1"
    )
    ejecutar(conexion)

