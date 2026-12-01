# Pseudocode

Hochlevelige Beschreibung eines Programmablaufs.
Wird häufig verwendet, um ein Programm, oder einen Programmabschnitt vorzustrukturieren.
Je nach Zweck und Entwickler kann er formaler geschieben werden, mit typischen Keywords (FOR, IF, DISPLAY), oder angelehnt an eine vertraute Programmiersprache (Python ist hier sehr beliebt), oder in knapper, natürlicher Sprache.
Das Level an Abstraktion hängt vom Fall ab. `summiere alle Zahlen in der Liste` oder, `sortiere` ist im einen Fall ausreichend, in einem anderen benötigen wir stattdessen mehr Details.

Leipzig -> Berlin

- fahre bis Autobahnauffahrt
- biege rechts ab auf A
- halte dich auf Abbiegespur
- ...

## Übungen

### 1. Calculate the Average of a Set of Numbers

You’re tasked with creating a program that calculates the average score for a class. The program should:

- Take a list of student scores as input.
- Add up all the scores.
- Divide the total by the number of scores.
- Output the average score.

1. Start
2. Input list of student scores
3. Initialize a variable 'total' to hold the sum of scores
4. Initialize a variable 'count' to hold the number of scores
5. Iterate over scores list and
   1. add each score to the total
   2. increment the count
6. divide the total by the count
7. Output 'total'
8. End

### 2. Determine If a Number Is Prime

Design a program that determines if a given number is a prime number. The program should:

- Take a single number as input.
- Do you know what’s the criterion for a number to be prime? 👀
- If it is, output “Prime”; otherwise, output “Not Prime.”

1. Start
2. Input an integer and store in variable 'n'
3. Check if n <= 1
   1. If so, return "Not Prime" and end
4. Check if n == 2
   1. If so, return "Prime" and end
5. Check if n is divisible by 2
   1. If so, return "Not Prime" and end
6. Set candidate = 3
7. While candidate x candidate <= n:
   1. If n is divisible by candidate:
      1. Return "Not Prime" and end
   2. Set candidate = candidate + 2
8. Return "Prime"
9. End

### 3. Simulate a Simple Vending Machine

Create a program to simulate a vending machine. The program should:

- Display a list of items with their prices.
- Take user input for item selection and the amount of money inserted.
- Check if the amount is sufficient.
- If it is, dispense the item and calculate the change.
- If not, inform the user that more money is required.
- Handle cases where the item is out of stock.

1. define user_selection and money
2. wait for user input and store in user_selection
3. find user_selection in list_items
4. if amount of selection is 0:
   1. inform user "Out of Stock"
   2. return money
5. while money < selection price:
   1. inform user "Insufficient amount of money"
6. if money >= selection price:
   1. define change = money - selection price
   2. release selection item
   3. release change
