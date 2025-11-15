Here you go — a clean, polished, professional **README.md** you can drop straight into your repo.
It’s styled, uses emojis tastefully, and clearly presents your Vyper contract + Python tooling.

---

# ⭐ Favorites Smart Contract — Vyper + Python Tooling

A minimal, beginner-friendly end-to-end example of writing, encrypting, and deploying a **Vyper smart contract** using **Python**, **Web3.py**, and **secure private-key encryption**.

This repo includes:

* 🐍 A Python deployment script
* 🔐 Secure private-key encryption/decryption utilities
* 🧮 A Vyper smart contract storing people + favorite numbers
* ⚙️ Environment-variable based RPC configuration

---

## 📁 Project Structure

```
.
├── favorites.vy          # Vyper smart contract
├── encrypt_key.py        # Encrypt your private key into .keystore.json
├── deploy_favorites.py   # Compile + deploy the Vyper contract
├── .keystore.json        # (generated) encrypted key file
└── .env                  # RPC URL, address, and configs
```

---

## 🧠 Smart Contract — `favorites.vy`

A simple Vyper contract that:

* Stores a global `favorite_number`
* Maintains a list of up to **5 people**, each with:

  * A `name`
  * Their `favorite_number`
* Exposes:

  * `store()` – update the global number
  * `retrieve()` – view the stored number
  * `add_person()` – push a new person into the array

### Key Features

* 📦 Static arrays
* 🧾 HashMap mapping `name → number`
* 🔍 Public getters
* 🏁 Initializes with number **7**

---

## 🔐 Secure Private Key Encryption — `encrypt_key.py`

This tool:

1. Prompts you **securely** for your private key
2. Prompts for a **password**
3. Creates an encrypted keystore file: `.keystore.json`

Run it:

```bash
python3 encrypt_key.py
```

After entering your details, your encrypted key gets saved automatically.
No raw keys are ever written.

---

## 🚀 Deployment Script — `deploy_favorites.py`

This script:

1. Loads RPC / wallet vars via `.env`
2. Compiles the Vyper contract using `compile_code`
3. Builds + signs the deployment transaction
4. Decrypts your private key on demand
5. Sends the raw transaction to the chain
6. Prints:

   * 📦 ABI
   * 🔒 Signed transaction
   * 🧾 Transaction hash
   * 📍 Deployed contract address

Run it:

```bash
python3 deploy_favorites.py
```

Make sure `.env` is configured.

---

## ⚙️ Environment Setup

Create your `.env`:

```ini
RPC_URL=YOUR_RPC_ENDPOINT
MY_ADDRESS=0xYourEOA
TENDERLY_RPC_URL=OPTIONAL
```

---

## 📌 Requirements

* Python 3.10+
* Vyper (`uv add vyper`)
* Web3.py
* python-dotenv
* eth-account

Install all:

```bash
uv add vyper web3 python-dotenv eth-account
```

---

## 🛡️ Security Notes

* Never commit your `.keystore.json` or `.env`
* Never store raw private keys
* Use strong passwords for encryption
* Test on testnets first (Sepolia, Holesky, Tenderly forks)

---

## 🧪 Testing the Contract (optional)

Once deployed, you can interact via:

```python
contract = w3.eth.contract(address=DEPLOYED_ADDRESS, abi=ABI)
contract.functions.store(123).transact(...)
contract.functions.retrieve().call()
```

---

## 💬 Contributing

PRs and improvements are welcome! This template aims to help new developers learn:

* Vyper
* Web3.py deployment
* Secure key handling

---

## 🏁 License

MIT License — free to use, modify, and learn from.

---


