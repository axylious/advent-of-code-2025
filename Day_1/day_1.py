# Advent of Code Day 1: Finding pw to get in
import re

dial = 50
pw = 0
seq = []

with open('Day_1/input_1.txt', 'r') as f:
  for x in f:
    seq.append(x)

def check(x, cnt):
  if x == 0:
    print('Dial hit 0! PW updated: ' + str(cnt+1))
    return cnt + 1
  else: 
    return cnt

# cleaning text and translating sequence
for i in range(len(seq)):
  num = re.sub('\n', '', seq[i])

  if num.startswith('R'):
    ord_num = int(num[1:])
  if num.startswith('L'):
    ord_num = -int(num[1:])
  
  seq[i] = ord_num

for x in seq:
  dial = (dial + x) % 100
  pw = check(dial, pw)
  

print(pw)