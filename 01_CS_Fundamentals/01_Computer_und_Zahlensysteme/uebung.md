# Übung Zahlensysteme

## Decimal to Binary:

Convert 25 (decimal) to binary.
25 // 2 = 12 R 1
12 // 2 = 6 R 0
6 // 2 = 3 R 0
3 // 2 = 1 R 1
1 // 2 = 0 R 1

--> 11001

Convert 100 (decimal) to binary.
--> 1100100

Convert 47 (decimal) to binary.
47 // 2 = 23 R 1
23 // 2 = 11 R 1
11 // 2 = 5 R 1
5 // 2 = 2 R 1
2 // 2 = 1 R 0
1 // 2 = 0 R 1

--> 10_1111

## Binary to Decimal:

Convert 101101 (binary) to decimal.
32 16 8 4 2 1
1 0 1 1 0 1

32 + 8 + 4 + 1 = 45

Convert 1110001 (binary) to decimal.

(1 _ 2\*\*0) + (0 _ 2**1) + (0 \* 2**2) + (0 _ 2\*\*3) + (1 _ 2**4) + (1 \* 2**5) + ( 1\* 2\*\*6) = 113

0x2 + 1 = 1
1x2 + 1 = 3
3x2 + 1 = 7
7x2 + 0 = 14
14x2 + 0 = 28
28x2 + 0 = 56
56x2 + 1 = 113

Convert 10010 (binary) to decimal.
--> 18

## Decimal to Hexadecimal:

Convert 255 (decimal) to hexadecimal.
255 // 16 = 15 R 15 -> F
15 // 15 = 0 R 15 -> F
-> FF

Convert 64 (decimal) to hexadecimal.
64 // 16 = 4 R 0
4 // 16 = 0 R 4

--> Ox40

Convert 202 (decimal) to hexadecimal.

202 // 16 = 12 R 10 -> A
12 // 16 = 0 R 12 -> C

-> OxCA

## Hexadecimal to Decimal:

Convert A3 (hex) to decimal.
0*16 + 10 = 10
10*16 + 3 = 163

Convert 1F (hex) to decimal.
1*16\*\*1 + 15*16\*\*0 = 31
-> Ob0001_1111

Convert C9 (hex) to decimal.
-> 201

## Binary to Hexadecimal (and vice versa):

Convert 1101_1110 (binary) to hexadecimal. -> OxDE
Convert 7B (hex) to binary. -> 0b0111_1011
Convert 1001_0110 (binary) to hexadecimal. -> 0x96
