// This program checks an array of words for palindromes and logs the results.

const words = ["radar", "hello", "level", "world", "madam"];

words.forEach(word => {
  const reversed = word.split('').reverse().join('');
  console.log(`${word} is a palindrome: ${word === reversed}`);
});
