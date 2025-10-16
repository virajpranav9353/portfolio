#!/usr/bin/env python3
"""
Interactive Menu — File Encryption & Decryption (Educational Version)
---------------------------------------------------------------------
- Password->KDF: PBKDF2-HMAC(SHA256), salt per file
- Stream cipher: XOR with HMAC-SHA256-based keystream (for learning only)
- Simple JSON header stores salt/nonce/iters/original name

If you want production-grade, use file_crypto_pro.py (AES-GCM + scrypt).
"""
from __future__ import annotations
import json, hashlib, hmac, secrets, time
from pathlib import Path
from getpass import getpass

MAGIC = b"FENC1\n"
BLOCK = 32
PBKDF2_ITERS = 200_000

def kdf(password: str, salt: bytes, iters: int = PBKDF2_ITERS) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iters, dklen=32)

def keystream(key: bytes, nonce: bytes):
    counter = 0
    while True:
        msg = nonce + counter.to_bytes(8, "big")
        yield hmac.new(key, msg, "sha256").digest()
        counter += 1

def xor_bytes(data: bytes, stream):
    out = bytearray()
    buf = b""
    for i in range(0, len(data), BLOCK):
        need = min(BLOCK, len(data) - i)
        if len(buf) < need:
            buf = next(stream)
        out.extend(bytes([data[i+j] ^ buf[j] for j in range(need)]))
        buf = buf[need:]
    return bytes(out)

def encrypt_file(in_path: Path, out_path: Path, password: str):
    salt = secrets.token_bytes(16)
    nonce = secrets.token_bytes(16)
    key = kdf(password, salt)
    ks = keystream(key, nonce)
    data = in_path.read_bytes()
    ct = xor_bytes(data, ks)
    header = {"salt": salt.hex(), "nonce": nonce.hex(), "iters": PBKDF2_ITERS, "orig_name": in_path.name}
    with out_path.open("wb") as f:
        f.write(MAGIC)
        f.write(json.dumps(header).encode("utf-8") + b"\n")
        f.write(ct)

def decrypt_file(in_path: Path, out_path: Path, password: str):
    with in_path.open("rb") as f:
        magic = f.read(len(MAGIC))
        if magic != MAGIC:
            raise ValueError("Not a valid .enc file (bad magic).")
        header_line = f.readline()
        header = json.loads(header_line.decode("utf-8"))
        salt = bytes.fromhex(header["salt"])
        nonce = bytes.fromhex(header["nonce"])
        iters = int(header["iters"])
        key = kdf(password, salt, iters)
        ks = keystream(key, nonce)
        ct = f.read()
        pt = xor_bytes(ct, ks)
    out_path.write_bytes(pt)

def prompt_path(prompt: str) -> Path:
    p = input(prompt).strip('" ').strip()
    return Path(p)

def main_menu():
    while True:
        print("\n=== File Encryptor (Menu) ===")
        print("1) Encrypt a file")
        print("2) Decrypt a file")
        print("3) Exit")
        choice = input("Select [1-3]: ").strip()
        try:
            if choice == "1":
                src = prompt_path("Enter path to input file: ")
                if not src.exists() or not src.is_file():
                    print("[!] File not found."); continue
                default_out = src.with_suffix(src.suffix + ".enc")
                out_str = input(f"Output path [{default_out}]: ").strip()
                dst = Path(out_str) if out_str else default_out
                pw = getpass("Password: ")
                encrypt_file(src, dst, pw)
                print(f"[+] Encrypted -> {dst}")
            elif choice == "2":
                src = prompt_path("Enter path to .enc file: ")
                if not src.exists() or not src.is_file():
                    print("[!] File not found."); continue
                suggested = Path(src.name[:-4]) if src.name.endswith(".enc") else src.with_suffix(".dec")
                out_str = input(f"Output path [{suggested}]: ").strip()
                dst = Path(out_str) if out_str else suggested
                pw = getpass("Password: ")
                decrypt_file(src, dst, pw)
                print(f"[+] Decrypted -> {dst}")
            elif choice == "3":
                print("Bye."); break
            else:
                print("[!] Invalid option.")
        except Exception as e:
            print(f"[x] Error: {e}")
        input("Press Enter to continue...")

if __name__ == "__main__":
    main_menu()