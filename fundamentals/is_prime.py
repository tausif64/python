
def is_prime(num):
    for i in range(2, num//2):
        if(num % i == 0):
            return 0


prime = is_prime(5)
if(prime):
    print("not prime")
else: 
    print("Prime")