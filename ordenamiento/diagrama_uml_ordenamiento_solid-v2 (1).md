# Diagrama de Clases UML: Métodos de Ordenamiento (POO y Principios SOLID)

Este documento presenta el diseño arquitectónico para implementar algoritmos de ordenamiento (**Burbuja**, **Selección** e **Inserción**) aplicando los pilares de la **Programación Orientada a Objetos (POO)** y los **principios SOLID** mediante el patrón de diseño *Strategy*.

---

## Diagrama UML (Mermaid)

```mermaid
classDiagram
    direction TB

    %% Interfaz base (Abstracción e Inversión de Dependencias)
    class IStrategyOrdenamiento {
        <<interface>>
        +ordenar(datos: List~T~) List~T~
        +obtenerNombre() String
    }

    %% Clase Abstracta con lógica común (Herencia y DRY)
    class OrdenamientoBase {
        <<abstract>>
        #comparaciones: int
        #intercambios: int
        +ordenar(datos: List~T~)* List~T~
        +obtenerNombre()* String
        +obtenerMetricas() Map~String, int~
        #intercambiar(lista: List~T~, i: int, j: int) void
        #reiniciarContadores() void
    }

    %% Implementaciones concretas (Polimorfismo y Liskov)
    class OrdenamientoBurbuja {
        +ordenar(datos: List~T~) List~T~
        +obtenerNombre() String
    }

    class OrdenamientoSeleccion {
        +ordenar(datos: List~T~) List~T~
        +obtenerNombre() String
    }

    class OrdenamientoInsercion {
        +ordenar(datos: List~T~) List~T~
        +obtenerNombre() String
    }

    %% Clase Contexto (Desacoplamiento e Inyección de Dependencias)
    class ContextoOrdenamiento {
        -estrategia: IStrategyOrdenamiento
        +ContextoOrdenamiento(estrategia: IStrategyOrdenamiento)
        +establecerEstrategia(estrategia: IStrategyOrdenamiento) void
        +ejecutarOrdenamiento(datos: List~T~) List~T~
    }

    %% Clase Cliente / Validador (Responsabilidad Única)
    class ValidadorDatos {
        +esListaValida(datos: List~T~) boolean
    }

    %% Relaciones
    IStrategyOrdenamiento <|.. OrdenamientoBase : implementa
    OrdenamientoBase <|-- OrdenamientoBurbuja : extiende
    OrdenamientoBase <|-- OrdenamientoSeleccion : extiende
    OrdenamientoBase <|-- OrdenamientoInsercion : extiende

    ContextoOrdenamiento o-- IStrategyOrdenamiento : usa (Inyección)
    ContextoOrdenamiento ..> ValidadorDatos : utiliza
```

---

## Aplicación de la Programación Orientada a Objetos (POO)

1. **Abstracción:** La interfaz `IStrategyOrdenamiento` define el contrato esencial (`ordenar` y `obtenerNombre`) ocultando los detalles internos de cada algoritmo.
2. **Encapsulamiento:** Los atributos internos como `comparaciones`, `intercambios` (en `OrdenamientoBase`) y `estrategia` (en `ContextoOrdenamiento`) tienen visibilidad protegida (`#`) o privada (`-`), exponiendo solo métodos controlados.
3. **Herencia:** Las clases concretas (`OrdenamientoBurbuja`, `OrdenamientoSeleccion`, `OrdenamientoInsercion`) heredan de `OrdenamientoBase` para reutilizar utilidades como `intercambiar()` y el conteo de métricas.
4. **Polimorfismo:** `ContextoOrdenamiento` invoca `estrategia.ordenar(datos)` sin conocer qué algoritmo concreto se ejecutará en tiempo de ejecución.

---

## Aplicación de los Principios SOLID

* **S - Single Responsibility Principle (Responsabilidad Única):**
  * Cada clase algorítmica tiene una única razón para cambiar: su propia lógica de ordenamiento.
  * `ValidadorDatos` se encarga exclusivamente de verificar que la entrada sea válida antes de procesarla.
  * `ContextoOrdenamiento` solo gestiona la ejecución y el intercambio dinámico de estrategias.

* **O - Open/Closed Principle (Abierto/Cerrado):**
  * El sistema está **abierto a la extensión** (se pueden agregar nuevos métodos creando nuevas subclases de `OrdenamientoBase`) y **cerrado a la modificación** (no requiere alterar `ContextoOrdenamiento` ni los algoritmos existentes).

* **L - Liskov Substitution Principle (Sustitución de Liskov):**
  * Cualquier subclase (`OrdenamientoBurbuja`, `OrdenamientoSeleccion` o `OrdenamientoInsercion`) puede sustituir a `IStrategyOrdenamiento` sin alterar el comportamiento esperado por el cliente ni romper contratos.

* **I - Interface Segregation Principle (Segregación de Interfaces):**
  * `IStrategyOrdenamiento` es una interfaz cohesiva y mínima; obliga a implementar únicamente los métodos esenciales para ordenar y describir la estrategia, sin forzar dependencias innecesarias.

* **D - Dependency Inversion Principle (Inversión de Dependencias):**
  * Tanto el módulo de alto nivel (`ContextoOrdenamiento`) como los de bajo nivel (las clases concretas de ordenamiento) dependen de la abstracción `IStrategyOrdenamiento`, recibida mediante inyección de dependencias.
