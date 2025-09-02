total_sum = 0
print("Partall fra 2 til 100:")

for tall in range(2, 101, 2):
    print(tall, end=" ")
    total_sum += tall

print("\nTotalsum:", total_sum)

total_sum = 0
tall = 2
print("\nPartall med while-løkke:")

while tall <= 100:
    print(tall, end=" ")
    total_sum += tall
    tall += 2

print("\nTotalsum:", total_sum)