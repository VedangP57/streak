// This program parses a hard-coded CSV text and prints each column's total.
const csvText = `1,2,3
4,5,6
7,8,9`;

const lines = csvText.split('\n');
const columnTotals = new Array(lines[0].split(',').length).fill(0);

lines.forEach(line => {
  const values = line.split(',');
  values.forEach((value, index) => {
    columnTotals[index] += parseFloat(value);
  });
});

columnTotals.forEach((total, index) => {
  console.log(`Column ${index + 1}: ${total}`);
});
