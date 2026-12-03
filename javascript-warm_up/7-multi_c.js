#!/usr/bin/node
const number = parseInt(process.argv[2], 10);

if (Number.isNaN(number)) {
  console.log('Missing number of occurrences');
} else if (number >= 0) {
  let i = 0;
  const output = [];

  while (i < number) {
    output.push('C is fun');
    i++;
  }

  if (number > 0) {
    console.log(output.join('\n'));
  }
}