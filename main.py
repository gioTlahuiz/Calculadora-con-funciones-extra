import math
def main():
  print("Hello learners!")
  
user_input = input("Ingresa una lista de números separados por comas: ")

# Convertir el texto ingresado en una lista de números (float)
numbers_list = [float(num.strip()) for num in user_input.split(",")]

def addmultiplenumbers(numeros):
  total = 0
  for i in numeros:
    total += i
  print(total)
  
def multiplymultiplenumbers(numeros):
    resultado = math.prod(numeros)
    print(resultado)
    
def isiteven():
    user_input = input("Ingresa un numero: ")
    
    try:
        number = float(user_input)
        if number.is_integer:
          return int(number) % 2 == 0
        else:
          return False
    except ValueError:
        return False
    
def isitaninteger():
    user_input = input("Ingresa un valor: ")

    try:
        number = float(user_input)
        return number.is_integer()
    except ValueError:
        return False
  

if __name__=="__main__":
  main()
  result = addmultiplenumbers(numbers_list)
  result_2 = multiplymultiplenumbers(numbers_list)
  result_3 = isiteven()
  print(result_3)
  result_4 = isitaninteger()
  print(result_4)