# Advent of Code Day 2: Cleaning up IDs

inv_sum = 0

f = open('Day_2/input_2.txt')
split_file = [x for x in f.read().split(',')]
f.close()

## Part 1 Solution
for range in split_file:
  [min,max] = range.split('-')
  cur = int(min)

  while cur <= int(max):  
    if len(str(cur)) % 2 == 0:
      hl = int(len(str(cur))/2)
      if str(cur)[:hl] == str(cur)[hl:]:
        inv_sum += cur
      cur += 1
    else:
      cur += 1

print(inv_sum)