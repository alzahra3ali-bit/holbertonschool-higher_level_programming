#!/usr/bin/node
const size = parseInt(process.argv[2], 10);

if (Number.isNaN(size)) {
  console.log('Missing size');
} else if (size > 0) {
  let i = 0;
  const row = 'X'.repeat(size);

  while (i < size) {
    console.log(row);
    i++;
  }
}