import random
random.seed = 928569  #change this
#so you wont directly know the private keys but they will stay the same between runs

bob_private_key = random.randint(0,2**128)
alice_private_key = random.randint(0,2**128)
