import secret
def send_key(user:str, key:int):
    print(f"'{user}' is sending key '{key}'")

def recieve_key(user:str, key:int) -> int:
    print(f"'{user}' recived key '{key}'")
    return key


bob_private_key = secret.bob_private_key
alice_private_key = secret.alice_private_key

public_key = 23
g = 5 #idk what g stands for
send_key("GLOBAL",public_key)
send_key("GLOBAL",g)

A = pow(g,
        alice_private_key,
        public_key)

send_key("alice",A)

B = pow(g,
        bob_private_key,
        public_key)
send_key("Bob",B)
public_key_alice = recieve_key("Bob", A)
bob_secret = pow(public_key_alice,
                 bob_private_key,
                 public_key)

public_key_bob = recieve_key("Alice",B)
alice_secret = pow(public_key_bob,
                   alice_private_key,
                   public_key)

print("\n== Final state ==")
print("Bob secret key:", bob_secret)
print("Alice secret key:", alice_secret)

if bob_secret == alice_secret:
    print("""Success!
Bob and Alice have the same shared secret key
without showing the original private key""")