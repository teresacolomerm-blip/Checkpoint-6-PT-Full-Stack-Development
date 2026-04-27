# Documentación Completa de Conceptos Fundamentales de Desarrollo

## Objetivo

Este documento tiene como objetivo proporcionar una explicación clara, estructurada y comprensible de conceptos clave utilizados en el desarrollo de software, especialmente enfocados en Python y desarrollo de APIs.
Está dirigido a personas que están comenzando en el mundo de la programación, por lo que cada concepto incluye:

Definición clara y explicaciones detalladas
¿Para qué se utiliza y por qué es importante?
Ejemplos prácticos
Casos de uso reales
Errores comunes
Buenas prácticas

El propósito es que este material no solo sirva para aprender teoría, sino también para poder aplicar los conceptos en situaciones reales.

---

## Autor

Teresa

## Contenido

* Clases en Python    
* Método `__init__` 
* Verbos de API 
* MongoDB  
* API 
* Postman
* Polimorfismo
* Métodos dunder
* Decoradores  

---

# ¿Para qué usamos Clases en Python?

Una **clase** es una estructura que permite crear objetos organizando datos (atributos) y comportamientos (métodos) en un solo lugar. Podría decirse que es como un molde que define como serán los objetos.

Las clases son muy imporantes porque son la base de la programación orientada a objetos (POO), lo que permite crear aplicaciones más escalables y organizadas. La programación orientada a objetos (POO) es un paradigma de programación, es decir, una forma de estructurar y organizar el código, basada en el uso de objetos. Es decir, en lugar de pensar solo en funciones y pasos (como en la programación tradicional), en POO se piensa en “cosas” (objetos). Estos objetos tienen:
    Atributos → características (datos).
    Métodos → acciones (funciones que pueden hacer).

## ¿Para qué sirven?
Las clases se utilizan para: 
* Organizar el código de forma clara.
* Reutilizar lógica.
* Representar entidades del mundo real.
* Facilitar el mantenimiento del código 

## Sintaxis

```python
class NombreClase:
    def __init__(self, atributo):
        self.atributo = atributo

    def metodo(self):
        pass
```
## Ejemplo práctico

```python
class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

    def saludar(self):
        print(f"Hola, soy {self.nombre}")

persona1 = Persona("Ana")
persona1.saludar()
```

### Ejemplo de la vida real
Una clase podría compararse  con un molde de galletas, donde el molde sería la clase y las galletas los objetos. 

## Errores comunes:
* No usar self correctamente.
* Confundir clase con objeto.
* No definir correctamente los métodos.

## Representación visual

+------------------+
| Persona | (Nombre de la clase)
+------------------+
| nombre |
| edad |    (Atributos)
+------------------+
| saludar() |   (Métodos)
+------------------+

Ejemplo:

![Diagrama de clases](./images/clase.png)

---

# ¿Qué método se ejecuta automáticamente al crear una instancia?

El método que se ejecuta automáticamente al crear una instancia es:  __init__. Se trata de un método especial que se ejecuta automáticamente cuando se crea un objeto a partir de una clase.

Es decir, cada vez que haces algo como:
```python
persona = Persona("Ana")
```
Python llama internamente al método __init__ para configurar ese objeto recién creado. Es decir, cuando creas un objeto, este necesita tener unos valores iniciales (por ejemplo, nombre, edad, etc.). El método __init__ se encarga precisamente de eso: darle vida al objeto con sus primeros datos.Sin este método, el objeto existiría, pero estaría “vacío” o sin información útil.

Por lo tanto, este método es importante porque permite que cada objeto tenga sus propios valores independientes desde el momento en que se crea. 
Por ejemplo, puedes crear varias personas, y cada una tendrá su propio nombre.

## ¿Para qué sirve?
Se utiliza para inicializar los atributos del objeto, configurar/asignar el estado inicial, preparar el objeto para ser utilizado y configurar su estado desde el principio.

## Sintaxis

```python
def __init__(self, parametros):
    pass
```

## Ejemplo práctico

```python
class Coche:
    def __init__(self, marca):
        self.marca = marca

coche1 = Coche("Toyota")
coche2 = Coche("Mercedes")
print(coche1.marca)
```

### Ejemplo de la vida real
Cuando compras un móvil y lo configuras por primera vez: idioma, usuario, etc.

## Errores comunes
* Olvidar self.
* No definir los parámetros correctamente y/o no definir valores cuando son necesarios.
* Pensar que es obligatorio (no lo es, pero es muy útil). Es decir, pensar que __init__ crea el objeto (en realidad lo inicializa, el objeto ya ha sido creado antes).

## Representación visual - Flujo de creación de objetos

![Contructos en programació](./images/constructors1.png)

![Contructos en programació](./images/constructors2.png)

![Contructos en programació](./images/constructor3.png)

---

# ¿Cuáles son los tres verbos de API?

Los **verbos API** son acciones del protocolo HTTP que indican qué operación se quiere realizar sobre un recurso (por ejemplo, usuarios, productos, pedidos, etc.) en un servidor. 
En una API, no solo importa la dirección (URL), sino también el verbo HTTP, ya que este define la intención de la petición.

Un recurso es simplemente la información con la que trabajas en una API. Por ejemplo:
    /usuarios: lista de usuarios
    /productos: lista de productos

Los principales verbos API son:
* GET: Obtener datos.
* POST: Crear nuevos datos.
* PUT: Actualizar datos existentes.
Otro verbo API extra que también es muy utilizado es:
* DELETE: Eliminar datos.

## ¿Para qué sirven?

Los verbos de API se utilizan para permitir la comunicación entre el cliente y el servidor, pero no se trata solo de “comunicar”, sino de hacerlo con una intención clara.
Es decir, se utilizan para que el cliente pueda indicar exactamente qué acción quiere realizar con los datos que están en el servidor:
    Consultarlos
    Crearlos
    Modificarlos
    Eliminarlos
Esto hace que la comunicación sea estructurada, clara y estandarizada.

## ¿Por qué son importantes?
Estos verbos API son importantes porque permiten gestionar datos en aplicaciones web, hacen posible la comunicación entre diferentes sistemas, establecen un estándard que entienden todos los desarralladores y ayudan a organizar correctamente las operaciones de una aplicación. Es decir, permiten que las aplicaciones se comuniquen entre sí y gestionen información en servidores.

## Sintaxis

```python
GET /usuarios
POST /usuarios
PUT /usuarios/1
DELETE /usuarios/1
```

## Ejemplo

* GET: Obtener todos los usuarios
* POST: Crear un nuevo usuario
* PUT: Actualizar el usuario con id 1
* DELETE: Eliminar el usuario con id 1

GET https://api.ejemplo.com/usuarios/1

```JSON
{
  "id": 1,
  "nombre": "Ana"
}
```
La URL es el endpoint, el método (GET) indica la acción y la respuesta suele estar en JSON.

### Ejemplo de la vida real
Podría asemejarse a lo que sucede en un restaurante, donde ver le menú sería GET, hacer un pedido POST, cambiar o modificar el pedido PUT y cancelar el pedido DELETE o a una agend de contactos dónde GET sería ver los contactos, POST añadir un nuevo contacto, PUT editar un contacto y DELETE eliminar un contacto.

## Errores comunes 
* Usar mal los verbos: Confundir PUT con POST o no     diferenciar entre obtener y modificar datos.
* No respetar la estructura de rutas y las convenciones REST.
* Diseñar APIs sin coherencia en los verbos.

## Representación visual - Verbos HTTP

![HTTP methods](./images/HTTP.png)

![HTTP methods](./images/HTTP2.png)

---

# ¿MongoDB es SQL o NoSQL?

Una base de datos es, en general, un sistema para almacenar, organizar y consultar información. La diferencia entre SQL y NoSQL está en cómo estructuran y manejan esos datos.
Las bases de datos SQL (Structured Query Language) son las tradicionales y se basan en un modelo relacional, es decir, usan tablas con filas y columnas.
Características:
    Estructura fija: antes de guardar datos, defines el esquema (columnas, tipos, etc.).
    Relaciones: puedes conectar tablas entre sí (por ejemplo, usuarios y pedidos).
    Lenguaje SQL: se usa para consultar y manipular.datos (SELECT, INSERT, etc.).
    Alta consistencia: sigue reglas estrictas (ACID).

Las bases NoSQL son más flexibles y no usan tablas tradicionales.
Características:
    Sin esquema rígido: no necesitas definir una estructura fija.
    Datos en documentos (tipo JSON), clave-valor, grafos, etc.
    Escalabilidad horizontal: ideales para grandes volúmenes de datos.
    Flexibilidad: puedes guardar datos diferentes en cada registro.

MongoDB es una base de datos NoSQL, que no usa tablas tradicionales, ya que almacena información en documentos tipo JSON siendo más flexible que SQL. Esto es importante porque permite trabajar con datos sin una estructura rígida.

## ¿Para que sirve?
MongoDB sirve principalmente para almacenar datos de forma flexible.

## Ejemplo

```python
{
  "nombre": "Laura",
  "edad": 28
}
```

### Ejemplo de la vida real
Es como guardar información y/o documentos en carpetas sin un formato fijo, es decir, flexibles en lugar de tablas rígidas.

## Errores comunes
* Pensar que funciona igual que SQL.
* No estructurar bien los documentos.
* Duplicar datos innecesariamente.

## Representación visual - Ejemplo documento NoSQL

![MongoDB document](./images/MongoDB.png)

---

# ¿Qué es una API?

Una **API (Application Programming Interface)** permite que dos sistemas/aplicaciones se comuniquen entre sí. Es clave en aplicaciones modernas.
Una API no es solo “una forma de comunicarse”, sino un contrato bien definido que establece cómo dos sistemas intercambian datos, qué pueden pedir y qué recibirán a cambio. Es como un “intermediario” que abstrae la complejidad interna de un sistema y expone solo lo necesario.

Podría compararse una aplicación como una “caja negra”.
Donde una API define:
    Entradas: qué puedes pedir (datos, acciones).
    Salidas: qué te devuelve (respuestas).
    Reglas: cómo hacer las peticiones correctamente.
Lo importante es que no necesitas saber cómo funciona internamente el sistema, solo cómo usar su API.

## ¿Para qué se utiliza?
* Compartir datos entre aplicaciones.
* Conectar frontend y backend.
* Integrar servicios externos.

## Ejemplo práctico
Una app del clima obtiene datos desde una API externa.

### Ejemplo vida real
Es como un camarero:Tú como cliente, pides (request-petición), la cocina procesa el pedido (servidor-procesamiento) y luego recibes la comida (response-respuesta). 

## Errores comunes
* No entender request vs response.
* No manejar errores de conexión.
* No validar datos.

## Representación visual - Comunicación cliente-servidor

![API diagram](./images/API.png)

---

# ¿Qué es Postman?

**Postman** es una herramienta para probar APIs. Es importante porque facilita el desarrollo y debugging (proceso de identificar, analizar y corregir errores (bugs) en un programa o sistema).
Es decir, Postman actúa como un cliente HTTP avanzado que te permite simular lo que haría una aplicación cuando consume una API, pero con mucho más control y visibilidad.

En lugar de escribir código para probar una API, puedes construir peticiones manualmente, enviarlas y ver exactamente qué responde el servidor.

## ¿Para qué sirve?
Permite enviar peticiones HTTP, ver respuestas del servidor y probar endpoints. 
Cuando desarrollas una API o integras una externa, necesitas responder preguntas como:
    ¿Este endpoint funciona correctamente?
    ¿Devuelve los datos esperados?
    ¿Qué pasa si envío datos incorrectos?
    ¿Cómo manejo errores?
Postman te permite hacer todo eso sin necesidad de frontend ni backend adicional.

## Ejemplo prácitco
	Hacer un GET a una API.
	Enviar un POST con datos. 

```JSON
POST /usuarios
{
  "nombre": "Ana",
  "edad": 25
}
```

### Ejemplo de la vida real
Es como un laboratorio de pruebas, donde pruebas cómo responde un servidor.

## Errores comunes
* Headers mal configurados.
* Enviar datos incorrectos o mal formateados.
* No revisar/ignorar códigos de estado.

## Representación visual - Interfaz de Postman

![Postman screenshot](./images/Postman.png)

---

# ¿Qué es el polimorfismo?

El **polimorfismo** permite que diferentes objetos respondan/usen el mismo método con comportamientos distintos, es decir, de diferentes maneras. Se utiliza para hacer el código más flexible. 
De hecho, polimorfismo signigica muchas formas, por eso, el polimorfismo es uno de los pilares de la programación orientada a objetos (POO), y va bastante más allá de “mismo método, distinto comportamiento”. En realidad, es una forma de tratar objetos diferentes bajo una misma interfaz, dejando que cada uno decida cómo responder. Por lo que puedes usar el mismo nombre de método o la misma interfaz, pero el comportamiento cambia según el objeto.

## ¿Por qué es importante?
El polimorfismo es importante porque al hacer el código más flexible, permite reutilizar funciones y mejora la escalabilidad. Es decir, mejora la reutilización y la escalabilidad.

## Ejemplo práctico

```python
class Perro:
    def sonido(self):
        print("Ladra")

class Gato:
    def sonido(self):
        print("Maúlla")

def hacer_sonar(animal):
    animal.sonido()

hacer_sonar(Perro())
hacer_sonar(Gato())
```

### Ejemplo en la vida real
Un botón que hace cosas distintas según la App (en diferentes apps). En una app puede guardar datos y en otra envíar un formulario.

## Errores comunes
* Pensar que todos los métodos hacen lo mismo.
* No mantener coherencia en nombres.

---

# ¿Qué es un método dunder?

Los **métodos dunder** (double underscore) son métodos especiales en Python que empiezan y terminan con __.

Ejemplo: __init__, __str__

## ¿Para qué sirven?
Los métodos dunde sirven para definir comportamientos internos y son importantes porque permiten personalizar objetoc, es decir, personalizar cómo funcionan los objetos.

## Ejemplo práctico

```python
class Persona:
    def __str__(self):
        return "Soy una persona"

p = Persona()
print(p)
```
### Ejemplo de la vida real
Podría compararse con definir cómo te presentas.

## Errores comunes
* Usarlos sin entender su propósito.
* Sobrescribirlos incorrectamente.

## Representación visual - Polimorfismo en POO

![Polimorfismo](./images/Polymorphism.png)

![Polimorfismo](./images/Polimorfismo1.png)

---

# ¿Qué es un decorador en Python?

Un **decorador** en Python es una función que modifica otra función sin cambiar su código original. Los decoradores son importantes porque evitan duplicación de código. Un decorador es un concepto potente que va más allá de “modificar funciones”. En realidad, es una aplicación directa de una idea clave del lenguaje: Las funciones en Python son objetos de primera clase (pueden pasarse como argumentos, devolverse, modificarse, etc.).

Es decir, 
Un decorador es una función que recibe otra función como argumento, la envuelve (wrap) con funcionalidad extra y devuelve una nueva función modificada, todo esto sin tocar el código original de la función decorada.

## ¿Para qué sirve?
* Añadir funcionalidades extra.
* Reutilizar lógica.
* Evitar duplicación de código. 

## Sintaxis

```python
def decorador(func):
    def wrapper():
        func()
    return wrapper
```

## Ejemplo práctico

```python
def mi_decorador(func):
    def wrapper():
        print("Antes")
        func()
        print("Después")
    return wrapper

@mi_decorador
def saludar():
    print("Hola")

saludar()
```

### Ejemplo en la vida real
Sería como envolver un regalo donde la función es igual al regalo y el decorador sería el envoltorio. 

## Errores comunes
* Olvidar retornar la función wrapper.
* No usar correctamente @decorador.
* Perder los argumentos de la función original.

## Representación visual - Funcionamiento de decoradores

![Decorator pattern](./images/Decorator.png)

![Decorator pattern](./images/decorator1.png)

# Conclusión

A lo largo de esta documentación se han abordado conceptos fundamentales que constituyen la base del desarrollo de software. Comprender elementos como las clases, los objetos y la programación orientada a objetos permite estructurar el código de una manera más organizada, reutilizable y fácil de mantener. Estos conceptos no solo ayudan a escribir mejor código, sino que también permiten modelar situaciones del mundo real dentro de una aplicación.

Por otro lado, el uso de APIs y sus verbos HTTP introduce una parte esencial del desarrollo actual: la comunicación entre sistemas. Entender cómo funcionan las peticiones, las respuestas y las herramientas como Postman facilita el trabajo con servicios externos y el desarrollo de aplicaciones conectadas. Además, tecnologías como MongoDB muestran nuevas formas de gestionar datos de manera flexible, adaptándose a las necesidades de cada proyecto.
Asimismo, conceptos como el polimorfismo, los métodos dunder y los decoradores permiten escribir código más avanzado, limpio y eficiente.

En conjunto, todos estos conocimientos forman una base sólida para cualquier persona que esté comenzando en el mundo de la programación.


