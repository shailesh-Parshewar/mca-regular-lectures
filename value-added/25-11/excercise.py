# arr = [100,101,102,100,103,102,102]
 
# freq = [0] * 4

# for i in arr:
#     freq[i - 100] +=1

# print(freq)

# for i in range(len(freq)):
#     print(f" {i + 100} occurs {freq[i]} times")



# arr = [-4,-2,1,0,-2,1,3,-4]

# freq = [0] * 8

# for i in arr:
#     freq[i + 4] +=1

# for i in range(len(freq)):
#     print(f" {str(i -4).rjust(2)} occurs {freq[i]} times")

def uniqueOccurrences( arr: list[int]) -> bool:
        freq = dict()

        for i in arr:
            if i in freq:
                freq[i] +=1
            else:
                freq[i] = 1

        freq_freq = dict()

        for i in freq.values():
             if i in freq_freq:
                  return False
             else:
                  freq_freq[i] = 1
        print(freq_freq)
        return True

print(uniqueOccurrences([1,2]))

