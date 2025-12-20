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

print('Hello' not in my_str)  # -> False
print('Python' not in my_str)  # -> True

##############################################################################################################################################################
# Notas

# Métodos integrados de strings en Python
my_str = "  Hello, World!  "

# upper(): convierte todos los caracteres a mayúsculas
uppercase_my_str = my_str.upper()
print(uppercase_my_str)  # -> "  HELLO, WORLD!  "

# lower(): convierte todos los caracteres a minúsculas
lowercase_my_str = my_str.lower()
print(lowercase_my_str)  # -> "  hello, world!  "

# strip(): elimina los espacios en blanco al inicio y al final de la cadena
stripped_my_str = my_str.strip()
print(stripped_my_str)  # -> "Hello, World!"

# replace(old, new): reemplaza todas las apariciones de una subcadena por otra
replaced_my_str = my_str.replace("World", "Python")
print(replaced_my_str)  # -> "  Hello, Python!  "

my_other_str = "Hello, Thorffin!"
print(my_other_str)
if "Thorffin" in my_other_str:
    replaced_my_other_str = my_other_str.replace("Thorffin", "Askeladd")
    print(replaced_my_other_str)  # -> "Hello, Askeladd!"

# split(separator): divide la cadena en una lista de subcadenas usando el separador especificado. Si no se especifica ningún separador, se divide por espacios de manera default
split_words = my_str.split()
print(split_words)  # -> ['Hello,', 'World!']

split_words_by_comma = my_str.split(',')
print(split_words_by_comma)  # -> ['  Hello', ' World!  ']

# join(iterable): une una secuencia de cadenas en una sola cadena, usando la cadena original como separador
words_list = ['Hello', 'World', 'from', 'Python']
joined_my_str = ' '.join(words_list)
print(joined_my_str)  # -> "Hello World from Python"
joined_my_str_with_underscore = '_'.join(words_list)
print(joined_my_str_with_underscore)  # -> "Hello_World_from_Python"

# startswith(substring): verifica si la cadena comienza con la subcadena especificada
starts_with_hello = my_str.strip().startswith("Hello")
print(starts_with_hello)  # -> True
starts_with_world = my_str.strip().startswith("World")
print(starts_with_world)  # -> False

# endswith(substring): verifica si la cadena termina con la subcadena especificada
ends_with_exclamation = my_str.strip().endswith("!")
print(ends_with_exclamation)  # -> True
ends_with_period = my_str.strip().endswith(".")
print(ends_with_period)  # -> False

# find(substring): busca una subcadena dentro de la cadena y devuelve el índice de la primera aparición. Devuelve -1 si no se encuentra
world_index = my_str.find("World")
print(world_index)  # -> 8
not_found_index = my_str.find("Python")
print(not_found_index)  # -> -1

# count(substring): cuenta el número de veces que una subcadena aparece en la cadena
hello_count = my_str.count("Hello")
print(hello_count)  # -> 1
python_count = my_str.count(' ')
print(python_count)  # -> 5

# capitalize(): convierte el primer carácter a mayúscula y el resto a minúsculas
capitalized_my_str = my_str.strip().capitalize()
print(capitalized_my_str)  # -> "Hello, world!  "

# isupper(): verifica si todos los caracteres son mayúsculas
is_upper = my_str.isupper()
print(is_upper)  # -> False

upper_str = "HELLO"
is_upper = upper_str.isupper()
print(is_upper)  # -> True

# islower(): verifica si todos los caracteres son minúsculas
is_lower = my_str.islower()
print(is_lower)  # -> False

lower_str = "hello"
is_lower = lower_str.islower()
print(is_lower)  # -> True

practice_str = "  Python Programming  "
print(practice_str)  # ->  Python Programming 
is_python_upper = practice_str.strip().isupper()
print(is_python_upper)  # -> False

is_programming_lower = practice_str.strip().islower()
print(is_programming_lower)  # -> False

split_practice_str = practice_str.strip().split()
print(split_practice_str)  # -> ['Python', 'Programming']

print(split_practice_str[0])  # -> Python
print(split_practice_str[1])  # -> Programming

upper_python = split_practice_str[0].upper()
print(upper_python)  # -> PYTHON

lower_programming = split_practice_str[1].lower()
print(lower_programming)  # -> programming

split_practice_str[0] = upper_python
split_practice_str[1] = lower_programming

joined_practice_str = ' '.join(split_practice_str)
print(joined_practice_str)  # -> PYTHON programming

# title(): convierte el primer carácter de cada palabra a mayúscula y el resto a minúsculas
other_other_str = "hello world from python"
titled_other_other_str = other_other_str.title()
print(titled_other_other_str)  # -> "Hello World From Python"

################################################################################################################################################################
# Notas

# Números enteros (int) en Python
# Los números enteros son números enteros sin puntos decimales, ya sean positivos o negativos}

my_int_1 = 56
my_int_2 = -4

print(type(my_int_1)) # <class 'int'>
print(type(my_int_2)) # <class 'int'>

sum_ints = my_int_1 + my_int_2
print('Integer Addition:', sum_ints)

# Subtraction
diff_ints = my_int_1 - my_int_2
print('Integer Subtraction:', diff_ints)


# Multiplication
product_ints = my_int_1 * my_int_2
print('Integer Multiplication:', product_ints)

# Division
div_ints = my_int_1 / my_int_2
print('Integer Division:', div_ints)

# Floating-point numbers (float) in Python
# Los números de punto flotante son números que tienen una parte decimal
my_float_1 = -12.0
my_float_2 = 4.9

print(type(my_float_1)) # <class 'float'>
print(type(my_float_2)) # <class 'float'>

float_addition = my_float_1 + my_float_2
print('Float Addition:', float_addition)

float_subtraction = my_float_2 - my_float_1
print('Float Subtraction:', float_subtraction)

float_multiplication = my_float_2 * my_float_1
print('Float Multiplication:', float_multiplication)

float_division = my_float_2 / my_float_1
print('Float Division:', float_division)

my_int = 56
my_float = 5.4

sum_int_and_float = my_int + my_float

print(sum_int_and_float) # 61.4
print(type(sum_int_and_float)) # <class 'float'>

# Obtención del resto de una división usando el operador módulo %
my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

mod_ints = my_int_1 % my_int_2
mod_floats = my_float_2 % my_float_1

print('Integer Modulus:', mod_ints) # Integer Modulus: 8
print('Float Modulus:', mod_floats) # Float Modulus: 1.1999999999999993

my_other_int_1 = 10
my_other_int_2 = 3

print(my_other_int_1 % my_other_int_2) # 0

# División entera usando el operador //. Devuelve el resultado de la división redondeado hacia abajo al entero más cercano
floor_div_ints = my_int_1 // my_int_2
floor_div_floats = my_float_2 // my_float_1

print('Integer Floor Division:', floor_div_ints) # Integer Floor Division: 4
print('Float Floor Division:', floor_div_floats) # Float Floor Division: 2.0

print(my_other_int_1 // my_other_int_2) # 3

# Convertir entre tipos de datos numéricos
# Python nos permite convertir datos numéricos o cadenas en enteros o flotantes usando las funciones int() y float()

my_int_1 = 56
my_float_1 = float(my_int_1) # Conversión de int a float
print(my_float_1) # 56.0
print(type(my_float_1)) # <class 'float'>

my_float_2 = 4.9
my_int_2 = int(my_float_2) # Conversión de float a int (se pierde la parte decimal)
print(my_int_2) # 4
print(type(my_int_2)) # <class 'int'>

my_str_int = "100"
my_str_float = "12.34"

converted_int = int(my_str_int) # Conversión de str a int
converted_float = float(my_str_float) # Conversión de str a float   

print(converted_int) # 100
print(type(converted_int)) # <class 'int'>

print(converted_float) # 12.34
print(type(converted_float)) # <class 'float'>

# Redondeo de números flotantes usando la función round()
my_int_1 = 4.798
my_int_2 = 4.253

rounded_int_1 = round(my_int_1)
rounded_int_2 = round(my_int_2, 1)

print(rounded_int_1) # 5
print(rounded_int_2) # 4.3

# abs(): valor absoluto de un número
num = -15

absolute_value = abs(num)
print(absolute_value) # 15

# Representación binaria, octal y hexadecimal de números enteros
my_int = 56

binary_representation = bin(my_int)
print(binary_representation)  # 0b111000

octal_representation = oct(my_int)
print(octal_representation) # 0o70

hex_representation = hex(my_int)
print(hex_representation) # 0x38

# Potencia
result_1 = pow(2, 3)  # Equivalent to 2 ** 3
print(result_1)  # 8

result_2 = pow(2, 3, 5)  # (2 ** 3) % 5
print(result_2)  # 3

################################################################################################################################################################

# Notas
# Ya sabemos sobre asignación aumentada con +=, -=, *=, /=, etc.

################################################################################################################################################################

# Notas
# Ya sabemos sobre las funciones personales y las funciones integradas

name = input('Enter your name: ')  # -> input() solicita al usuario que ingrese datos desde la consola
print('Hello,', name)

################################################################################################################

# Notas

