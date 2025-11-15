from vyper import compile_code
from web3 import Web3
from dotenv import load_dotenv
import os
import getpass
from encrypt_key import  KEYSTORE_PATH
from eth_account import Account
load_dotenv()
RPC_URL=os.getenv("RPC_URL")
MY_ADDRESS=os.getenv("MY_ADDRESS")
TENDERLY_RPC_URL=os.getenv("TENDERLY_RPC_URL")


def main():
    print("Let's scan the Vyper code and deploy")
    with open("favorites.vy","r") as favorites_file:
        favorites_code = favorites_file.read()
        compilation_details=compile_code(favorites_code,output_formats=["bytecode","abi"])
        print(compilation_details)

        w3 = Web3(Web3.HTTPProvider(RPC_URL))
        favorites_contract = w3.eth.contract(bytecode=compilation_details["bytecode"],abi=compilation_details["abi"])
        
        print("Building the transaction . . .\n")
        # transaction={
        #     - from 
        #     - to
        # }
        nonce = w3.eth.get_transaction_count(MY_ADDRESS)
        transaction = favorites_contract.constructor().build_transaction({
            "nonce":nonce,
            "from":MY_ADDRESS,
            "gasPrice": w3.eth.gas_price
        })
        private_key=decrypt_key()
        signed_transaction=w3.eth.account.sign_transaction(transaction,private_key=private_key)
        print(f"\nSigned Transaction: {signed_transaction}\n" )
        tx_hash=w3.eth.send_raw_transaction(signed_transaction.raw_transaction)
        print(f"\nThe Transaction Hash: {tx_hash}\n")
        tx_receipt=w3.eth.wait_for_transaction_receipt(tx_hash)
        print(f"\nThe Transaction Receipt: {tx_receipt}\n")
        print(f"\nDone! Contract Deployed at: {tx_receipt.contractAddress}\n")

#Decrypt Private Key from .keystore.json
def decrypt_key() -> str:
    with open(KEYSTORE_PATH,"r") as fp:
        encrypted_account= fp.read()
        password=getpass.getpass("Enter Password: ")
        key = Account.decrypt(encrypted_account,password)
        print("Decrypted Key!\n")
        return key



if __name__ == "__main__":
    main()