# Cosmic Translator

A Python program that translates phrases between English and an "alien" language. It was our Grade 12 Computer Science Unit 2 project (April 2025), built by two students working together.

The alien language is a shift cipher: each letter moves forward through the alphabet by a number called the key, and moves back by the same key to turn into English again. Capital and lowercase letters keep their case, and spaces, numbers and punctuation stay as they are.

```
English:  Greetings from Earth, we come in peace.
Key:      7
Alien:    Nyllapunz myvt Lhyao, dl jvtl pu wlhjl.
```

## What it does

When you start the program, a text menu offers three choices:

- **L, Live Mode:** type a phrase and a key, then choose English to alien or alien to English. The translation prints straight away.
- **F, Read and Write to Files:** give the name of a text file of phrases, choose the direction, and give a name for the results file. Every phrase is translated and saved to the new file with its key.
- **X, Exit:** end the program.

A key can be any whole number from -32767 to 32768. The program checks the key, then reduces it to a shift between -25 and 25, so very large keys still work. A key outside that range is rejected with a message.

## How to run it

You need Python 3.10 or newer, because the menu uses Python's `match` statement. No extra packages are needed.

```
python3 TranslatorUI.py
```

To try File mode, enter `phrases.txt` as the file to open. It holds 15 sample phrases.

### The phrase file format

Each line is a phrase followed straight away by its key, written as a plus or minus sign and five digits. The last line of the file reads `EOF`, which tells the program to stop reading.

```
Greetings from Earth, we come in peace.+00007
We request a cultural exchange program.-01054
EOF
```

The sample file also includes a few lines whose keys are out of range on purpose, to test that the program rejects them.

## Files

| File | What it holds |
| --- | --- |
| `Translator.py` | The translation itself: checking whether a character is a letter, and shifting one letter from English to alien or back. |
| `TranslatorArchive.py` | Reading phrases from a text file and writing translated phrases to a new file. |
| `TranslatorUI.py` | The menu, Live Mode, File mode and key handling: pulling the key off the end of each line, turning it into a number, checking its range and reducing it. It also handles errors such as a missing file. |
| `phrases.txt` | Sample phrases with keys, used for File mode. |
| `Unit 2 Summative Testing Sheet.pdf` | The testing chart for the project: each input we tried, the output we expected, and whether it passed. |
| The `.zip` file | The original project files as we handed them in. |

## Who built what

I built this with a classmate as a two-person project.

- **Me (Jenisha Patel):** the translation logic in `Translator.py`, which checks for letters and shifts them between English and alien; the key checks in `TranslatorUI.py`, which turn the key into a number, check its range and reduce it; and Live Mode.
- **My project partner:** reading and writing the phrase files in `TranslatorArchive.py`, pulling the key off the end of each line, and File mode.
- **Together:** the menu in `TranslatorUI.py` and the function that translates a whole file and saves the results.
