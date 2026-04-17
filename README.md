# BitX Programming Language

BitX is a custom scripting language for XLinux.

---

## Requirements

- Python 3
- Linux system (tested on XLinux / Ubuntu / Debian)

---

## Installation

### 1. Clone the repository

git clone https://github.com/gurekam1151-jpg/bitx-v1.git

cd bitx-v1

### 2. make an temporary bin folder * 

mkdir -p ~/bin
cp bitx bitx.py program.bx ~/bin/
chmod +x ~/bin/bitx

### 3. Add to $PATH
echo 'export PATH=$PATH:$HOME/bin' >> ~/.bashrc
# or:
echo 'export PATH=$PATH:$HOME/bin' >> ~/.zshrc

### 4. Reload
source ~/.bashrc
# or:
source ~/.zshrc

### * RISKY BUT OPTIONAL (only do this if you properly understand sudo):
# skip 2. and add to /usr/bin
sudo cp bitx /usr/local/bin/
sudo cp bitx.py /usr/local/bin/
sudo chmod +x bitx /usr/local/bin/

## Example program
bitx run program.bx
