#!/usr/bin/node
const languages = ['C is fun', 'Python is cool', 'JavaScript is amazing'];
let i = 0;
const output = [];

while (i < languages.length) {
  output.push(languages[i]);
  i++;
}

console.log(output.join('\n'));