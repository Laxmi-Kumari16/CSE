// Prompt the user to enter a number
let userInput = prompt("Enter a number to check if it's even:");

// Convert the user's input string to an integer
// The second argument '10' specifies the radix (base for parsing integer)
let number = parseInt(userInput, 10);

// Check if the parsed input is a valid number
if (isNaN(number)) {
  console.log("Invalid input. Please enter a valid number.");
} else {
  // Use the modulo operator to check if the number is even
  // An even number will have a remainder of 0 when divided by 2
  if (number % 2 === 0) {
    console.log(`${number} is an even number.`);
  } else {
    console.log(`${number} is an odd number.`);
  }
}