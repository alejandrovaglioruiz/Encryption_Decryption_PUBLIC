# Key-Based Binary Encryption & Decryption

## Overview

An independently developed encryption and decryption program written in Python. The project implements a custom key-based binary transformation algorithm that converts plaintext into binary, applies a series of key-dependent transformations, and reconstructs the original message using the same encryption key.

The project consists of two separate programs:
- **Encryptor:** Converts plaintext into binary and applies the encryption transformation.
- **Decryptor:** Reverses the transformation to recover the original plaintext.

## Methodology

The algorithm operates directly on binary representations of text.

1. **Binary Conversion:** Each character is converted into an 8-bit binary representation.
2. **Key Generation:** The user supplies a 112-bit binary key, organised into 14 groups of 8 bits.
3. **Key-Based Transformation:** Four parity values are calculated from each key group. These values determine how individual message bits are transformed.
4. **Decryption:** The decryptor applies the corresponding inverse transformations using the original key, recovering the binary representation of the plaintext.
5. **Message Reconstruction:** The recovered binary sequence is divided into 8-bit segments and converted back into characters.

The same key must be supplied during encryption and decryption.

## Technologies

- Python
- Binary representation and manipulation
- Modular arithmetic
- Key-dependent bitwise transformations
- ASCII character encoding

## Project Structure

- `encryptor.py` – Converts plaintext into binary and applies the encryption algorithm.
- `decryptor.py` – Reverses the binary transformations and reconstructs the original message.

## Usage

Run either program independently:

```bash
python encryptor.py
```

Enter the plaintext and provide a 112-bit binary key consisting of 0s and 1s, separated by spaces.

To recover the original message:

```bash
python decryptor.py
```

Provide the encrypted binary sequence and the same key used during encryption.

## Objective

The project explores binary data manipulation, key-dependent transformations and the implementation of reversible algorithms using Python. It provided an opportunity to independently design and implement a complete encryption/decryption workflow.

**Note:** This is an independently developed experimental algorithm for educational purposes. It has not been designed or tested as a secure alternative to established cryptographic standards and should not be used to protect sensitive information.

## Disclaimer

For privacy reasons not all files have been uploaded to the repository
