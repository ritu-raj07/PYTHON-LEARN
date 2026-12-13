def main():
    hello()
    name=input('whats your name? ')
    hello(name)
    
def hello(to='world'):
    print('hello,',to)
    
main()