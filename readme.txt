Problem Description
The task is to sort packages using the following criteria:
1. Bulky Package: 
 A package is bulky if its volume (Width × Height × Length) is greater than or equal to 1,000,000 cm³, 
   or if any one of its dimensions (Width, Height, or Length) is greater than or equal to 150 cm.
   
2. Heavy Package:
    A package is heavy if its mass is greater than or equal to 20 kg.

Stacks for Dispatch:
- STANDARD: Packages that are neither bulky nor heavy.
- SPECIAL: Packages that are either bulky or heavy but cannot be handled automatically.
- REJECTED: Packages that are both bulky and heavy.

Function Implementation

I’ve implemented the function `sort()` to determine where the package should be dispatched. 
The function checks if the package is bulky or heavy, and returns the appropriate stack.

Output
    Prints a string that represents the stack where the package should go:
    "STANDARD", "SPECIAL", or "REJECTED".

NOTE:To feed the input to the machine,the output can be returned and fed to the machine program for it's action
