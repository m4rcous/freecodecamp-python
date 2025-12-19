# Notas
# NO es necesario usar palabras clave declarar

# Los nombres de las varaibles solo pueden empezar con letras o guion bajo _, nada de simbolos o numeros
# Se distinguen entre mayusculas y minusculas
# No se pueden usar palabras reservadas del lenguaje como nombres de variables

# La nomenclatura que más se usa es el uso de minusculas y guion bajo para separar palabras (snake_case)
# Tmambién usar una sola letra para el nombre
# Se prefiere usar nombres descriptivos para las variables

name = 'John Doe' # -> .obtiene el tipo str, consiste en una secuencia de caracteres .Los str se escriben dentro de comillas simples '' o dobles ""
age = 25

##############################################################################################################################################################

# Notas
# La función print() se usa para mostrar datos en la consola
# print() puede recibir varios valores o argumentos a la vez separandolos por comas

print('Hello World!') # -> imprime Hello World! (datos en general que coloques dentro del paréntesis) en la consola

print('My favorite color are', 'green', 'blue', 'red')
print('My age is', age)
print('My name is', name, 'and my age is', age)

##############################################################################################################################################################

# Notas
# Python es un lenguaje de tipado dinámico, lo que significa que no es necesario declarar el tipo de dato de una variable
# En Python, los errores de tipo pueden revelarse durante la ejecución del programa, no en tiempo de compilación
# En lenguajes compilados detectan errores de tipo antes de ejecutar el programa

# Los números complejos se manejan nativamente usando la letra j para representar la parte imaginaria

# En otros lenguajes mayormente se agrupan los tipo de datos en primitivos o de referencia
# En Python, no estrictamente. Todos los tipos de datos son objetos, incluso los tipos de datos primitivos .Algunos objetos son inmutables y otros mutables

# Los tipo de datos inmutables: 
# - No pueden ser modificados ni alterados una vez declarados
# - Pueden apuntar a otros valores nuevos (reasignación) pero no se puede cambiar el valor original
# - Ejemplos: int, float, complex, str, tuple, range, bool, frozenset, NoneType

# Los tipos de datos mutables:
# - Pueden ser modificados o alterados después de su creación
# - Permiten cambiar su contenido sin necesidad de crear un nuevo objeto
# - Ejemplos: list, dict, set, bytearray

# También podemos saber directamente el tipo de dato de una variable usando la función type()

# Otra forma de conocer el tipo de dato es usando la función isinstance(), que verifica si una variable es de un tipo específico y devuelve True o False

# Sabemos que Python tiene tipado dinámico pero se pueden añadir sugerencias de tipo (Type Hinting), es una buena práctica para mejorar la legibilidad del código y ayudar a las herramientas de análisis estático

# Tipos de datos más comunes en Python:
# Número entero sin decimales
my_integer_var = 10
print('Integer:', my_integer_var, '| Type:', type(my_integer_var)) # -> Integer: 10 | Type: <class 'int'>
print('Is integer?', isinstance(my_integer_var, int)) # -> Is integer? True

# Número con decimales
my_float_var = 3.14
print('Float:', my_float_var, '| Type:', type(my_float_var)) # -> Float: 3.14 | Type: <class 'float'>
print('Is float?', isinstance(my_float_var, float)) # -> Is float? True

# Número complejo
my_complex_var = 2 + 3j
print('Complex:', my_complex_var, '| Type:', type(my_complex_var)) # -> Complex: (2+3j)
print('Is complex?', isinstance(my_complex_var, complex)) # -> Is complex? True

# Cadena de texto
my_string_var = "Hello, Python!"
print('String:', my_string_var, '| Type:', type(my_string_var)) # -> String: Hello, Python!
print('Is string?', isinstance(my_string_var, str)) # -> Is string? True

# Valor booleano (True o False)
my_boolean_var = True
print('Boolean:', my_boolean_var, '| Type:', type(my_boolean_var)) # -> Boolean: True
print('Is boolean?', isinstance(my_boolean_var, bool)) # -> Is boolean? True

# Conjunto (colección desordenada de elementos únicos)
my_set_var = {1, 2, 3} # -> si el agrego un elemento repetido no lo añade
print('Set:', my_set_var, '| Type:', type(my_set_var)) # -> Set: {1, 2, 3}
print('Is set?', isinstance(my_set_var, set)) # -> Is set? True

# Diccionario (colección de pares clave-valor)
my_dict_var = {'name': 'Alice', 'age': 30}
print('Dictionary:', my_dict_var, '| Type:', type(my_dict_var)) # -> Dictionary: {'name': 'Alice', 'age': 30}
print('Is dictionary?', isinstance(my_dict_var, dict)) # -> Is dictionary? True

# Tupla (colección ordenada e inmutable de elementos)
my_tuple_var = (1, 2, 3)
print('Tuple:', my_tuple_var, '| Type:', type(my_tuple_var)) # -> Tuple: (1, 2, 3)
print('Is tuple?', isinstance(my_tuple_var, tuple)) # -> Is tuple? True

# Rango (secuencia inmutable de números)
my_range_var = range(5) # -> genera números del 0 al 4
print('Range:', my_range_var, '| Type:', type(my_range_var)) # -> Range: range(0, 5)
print('Is range?', isinstance(my_range_var, range)) # -> Is range? True

# Lista (colección ordenada y mutable de elementos)
my_list_var = [22, 'Hello World', 3.14, True] # -> puede contener elementos de diferentes tipos
print('List:', my_list_var, '| Type:', type(my_list_var)) # -> List: [22, 'Hello World', 3.14, True]
print('Is list?', isinstance(my_list_var, list)) # -> Is list? True

# Tipo None (representa la ausencia de valor)
my_none_var = None
print('None:', my_none_var, '| Type:', type(my_none_var)) # -> None: None
print('Is NoneType?', isinstance(my_none_var, type(None))) # -> Is NoneType? True

# Ejemplo de reasignación de variable y modificación directa sin exito
greeting = "hello"
print('Original greeting:', greeting) # -> Original greeting: hello
greeting = "hi" # -> reasignación de variable
print('Reassigned greeting:', greeting) # -> Reassigned greeting: hi
#greeting[0] = 'H' # -> intenta modificar directamente el valor original (no se puede hacer con str)
#print('Modified greeting:', greeting) # -> Modified greeting: hi (el valor original no se ha cambiado)

# Ejemplo de modificación directa en una lista (mutable)
numbers = [1, 2, 3]
print('Original numbers:', numbers) # -> Original numbers: [1, 2, 3]
numbers[0] = 10 # -> modifica directamente el primer elemento de la lista
print('Modified numbers:', numbers) # -> Modified numbers: [10, 2, 3]

# Uso de sugerencias de tipo (Type Hinting)
username: str = "Jhon Doe"
user_age: int = 28

def greet_user(name: str, age: int) -> str:
    return f"Hello, {name}! You are {age} years old."

print(greet_user(username, user_age)) # -> Hello, Jhon Doe! You are 28 years old.

##############################################################################################################################################################
# Notas

# Distintas formas de usar strings en Python
my_str_1 = 'Hello'
my_str_2 = "World"

my_str_3 = """
Multiline
string
"""

my_str_4 = '''
Another
multiline
string
'''

# Si nuestro string contiene comillas simples o dobles, tenemos dos opciones:
# Usar el otro tipo de comillas para definir el string
msg = "It's a beautiful day!" # -> usa comillas dobles para definir el string que contiene comillas simples
quote = 'He said, "Hello!"' # -> usa comillas simples para definir

# Utilizar la barra invertida \ para escapar las comillas dentro del string
msg = 'It\'s a beautiful day!'
quote = "He said, \"Hello!\""

my_str_1 = 'Hello'
my_str_2 = "World"

str_plus_str= my_str_1 + ' ' + my_str_2  # -> concatenación usando el operador +
print(str_plus_str)

name = 'John Doe'
age = 26

#name_and_age = name + age # -> Esto generará un error de tipo TypeError, ya que no se puede concatenar str con int directamente
name_and_age = name + ' ' + str(age) # -> conversión explícita de int a str para evitar el error
print(name_and_age)

# También se puede usar el operador de asignación compuesto += para concatenar strings
name = 'John Doe'
age = 26

name_and_age = name
name_and_age += str(age)  # -> concatenación usando el operador += con conversión explícita
print(name_and_age)

# Python cuenta con cadenas f-string (formatted string literals) que permiten incrustar expresiones dentro de cadenas literales, usando llaves {}

name_and_age = f'My name is {name} and my age is {age}'  # -> f-string para formatear la cadena
print(name_and_age)

a = 10
b = 20

print(f'The sum of {a} and {b} is {a + b}')  # -> The sum of 10 and 20 is 30

# Tambien podemos obtener la logitud de la cadadena usando la función len()
my_string = "Hello, World!"
print(len(my_string))  # -> 13

# Hablemos de la indexación de strings en Python
# - Cada carácter en una cadena tiene una posición o índice asociado
# - Los índices comienzan en 0 para el primer carácter
# - Para acceder a un carácter específico, se usa la sintaxis string[index]

my_str = "Hello World!"
print(my_str[0])  # -> H (primer carácter)
print(my_str[4])  # -> o (quinto carácter)

# También se puede usar índices negativos para acceder a los caracteres desde el final de la cadena
print(my_str[-1]) # -> ! (último carácter)
print(my_str[-2]) # -> d (penúltimo carácter)

# Sabiendo indexación, podemos profundizar en la segmentación o slicing de strings
# - Permite extraer una subcadena de una cadena más grande
# - La sintaxis básica es string[start:stop]
# - start es el índice inicial (inclusive)
# - stop es el índice final (exclusive)

my_str = "Hello World!"
print(my_str[0:5])  # -> Hello (caracteres desde el índice 0 hasta el 4)
print(my_str[6:11]) # -> World (caracteres desde el índice 6 hasta el 10)

# También se puede omitir el índice start o stop, Python usará por defecto 0 (start) o el final de la cadena (stop)
print(my_str[:5])   # -> Hello (desde el inicio hasta el índice 4)
print(my_str[6:])   # -> World! (desde el índice 6 hasta el final)

# También se puede omitir ambos índices para obtener una copia completa de la cadena
print(my_str[:])    # -> Hello World! (copia completa de la cadena)

# Se puede usar un tercer parámetro step para definir el paso o salto entre caracteres
print(my_str[::2])  # -> HloWrd (cada segundo carácter)
print(my_str[1::3])
print(my_str[::len(my_str) - 1])  # -> H! (primer y último carácter)
print(my_str[::-1]) # -> !dlroW olleH (cadena invertida)
print(my_str[:5:-1]) # -> !dlroW (subcadena invertida desde el final hasta el índice 6)

# También se pueden verificar si una subcadena está presente en una cadena usando los operadores in y not in
my_str = 'Hello World!'
print('Hello' in my_str)  # -> True
print('World' in my_str)  # -> True
print('Python' in my_str)  # -> False