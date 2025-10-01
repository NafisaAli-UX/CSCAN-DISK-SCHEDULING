
requests = list(map(int, input("Enter requests separated by space: ").split()))
head = int(input("Enter initial head position: "))
direction = input("Enter direction (left/right): ").lower()


requests.sort()
left = [r for r in requests if r < head]
right = [r for r in requests if r >= head]

seek_sequence = []
total_seek = 0
current = head

if direction == "left":

    for r in reversed(left):
        total_seek += abs(current - r)
        current = r
        seek_sequence.append(r)

    if right:
        total_seek += abs(current - right[-1])
        current = right[-1]

    for r in reversed(right[:-1]):
        total_seek += abs(current - r)
        current = r
        seek_sequence.append(r)
else:

    for r in right:
        total_seek += abs(current - r)
        current = r
        seek_sequence.append(r)

    if left:
        total_seek += abs(current - left[0])
        current = left[0]

    for r in left[1:]:
        total_seek += abs(current - r)
        current = r
        seek_sequence.append(r)


print("Seek sequence:", [head] + seek_sequence)
print("Total seek operations:", total_seek)
