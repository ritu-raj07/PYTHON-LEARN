def main():
    x=int(input("what's x? "))
    print("x squared is", square(x))
    
    
def square(n):
  return  pow(n, 2)
    

def start():
    x=float(input('enter a number --> '))

    y=float(input('enter another number --> '))

    z=(x/y)

    print(round(z, 2))

    print(z)

    print(f'{z:,}')
  
    print(f'{z:.2f}')
    
main()