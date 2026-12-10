from abc import ABC, abstractmethod
from sqlalchemy import create_engine, String, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session


class ConexionPostgreSQL:
    def __init__(self, url):
        self.engine = create_engine(url)

    def cerrar(self):
        self.engine.dispose()


class Base(DeclarativeBase):
    pass


class Usuario(Base):
    __tablename__ = "usuarios_prueba"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), unique=True)
    password: Mapped[str] = mapped_column(String(200))


class TablaUsuarios:
    def __init__(self, engine):
        self.engine = engine

    def recrear(self):
        Base.metadata.drop_all(self.engine)
        Base.metadata.create_all(self.engine)


class LectorUsuarios(ABC):
    @abstractmethod
    def listar(self):
        pass

    @abstractmethod
    def buscar_por_email(self, email):
        pass


class EscritorUsuarios(ABC):
    @abstractmethod
    def insertar(self, usuario):
        pass

    @abstractmethod
    def insertar_varios(self, usuarios):
        pass

    @abstractmethod
    def actualizar(self, email, nombre):
        pass

    @abstractmethod
    def eliminar(self, email):
        pass


class RepositorioUsuarios(LectorUsuarios, EscritorUsuarios):
    def __init__(self, session):
        self.session = session

    def insertar(self, usuario):
        self.session.add(usuario)
        self.session.commit()

    def insertar_varios(self, usuarios):
        self.session.add_all(usuarios)
        self.session.commit()

    def listar(self):
        return self.session.scalars(select(Usuario)).all()

    def buscar_por_email(self, email):
        consulta = select(Usuario).where(Usuario.email == email)
        return self.session.execute(consulta).scalar_one()

    def actualizar(self, email, nombre):
        usuario = self.buscar_por_email(email)
        usuario.nombre = nombre
        self.session.commit()

    def eliminar(self, email):
        usuario = self.buscar_por_email(email)
        self.session.delete(usuario)
        self.session.commit()

    
    def listar_con_execute(self):
        return self.session.execute(select(Usuario)).scalars().all()

    def listar_con_query(self):
        return self.session.query(Usuario).all()


class VistaUsuarios:
    def __init__(self, lector: LectorUsuarios):
        self.lector = lector

    def mostrar_todos(self):
        for usuario in self.lector.listar():
            print(usuario.id, usuario.nombre, usuario.email)

    def mostrar_nombre(self, email):
        usuario = self.lector.buscar_por_email(email)
        print(usuario.nombre)


class ServicioUsuarios:
    def __init__(self, escritor: EscritorUsuarios):
        self.escritor = escritor

    def insertar_datos_prueba(self):
        self.escritor.insertar_varios([
            Usuario(nombre="Juan Pérez", email="juan@example.com", password="1234"),
            Usuario(nombre="Ana Torres", email="ana@example.com", password="5678"),
            Usuario(nombre="Luis Gómez", email="luis@example.com", password="9012")
        ])

        self.escritor.insertar(
            Usuario(nombre="María López", email="maria@example.com", password="3456")
        )

    def actualizar_usuario(self, email, nombre):
        self.escritor.actualizar(email, nombre)

    def eliminar_usuario(self, email):
        self.escritor.eliminar(email)


if __name__ == "__main__":
    conexion = ConexionPostgreSQL(
        "postgresql+psycopg2://postgres:Lzqpvas7$1@localhost:5432/david"
    )

    try:
        tabla = TablaUsuarios(conexion.engine)
        tabla.recrear()
        print("Tabla usuarios_prueba creada")

        with Session(conexion.engine) as session:
            repositorio = RepositorioUsuarios(session)
            vista = VistaUsuarios(repositorio)
            servicio = ServicioUsuarios(repositorio)

            servicio.insertar_datos_prueba()
            print("3 usuarios insertados")
            print("1 usuario agregado")

            vista.mostrar_todos()
            print("_" * 40)

            for usuario in repositorio.listar_con_execute():
                print(usuario.id, usuario.nombre, usuario.email)

            print("_" * 40)
            vista.mostrar_nombre("luis@example.com")

            for usuario in repositorio.listar_con_query():
                print(usuario.nombre, usuario.email)

            servicio.actualizar_usuario(
                "luis@example.com", "Luis Gómez Actualizado"
            )
            servicio.eliminar_usuario("ana@example.com")
    finally:
        conexion.cerrar()
