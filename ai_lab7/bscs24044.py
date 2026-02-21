import heapq
def add_patient(queue, priority, name):
    heapq.heappush(queue, (priority, name))
    print("patient added")
def treat_patient(queue):
    if queue:
        priority, name = heapq.heappop(queue)
        return (priority, name)
    else:
        return None

def show_queue(queue):
    if not queue:
        print("No patients in the queue.")
        return
    print("Current patients (priority, name):")
    for patient in sorted(queue):
        print(patient)

queue = []
add_patient(queue, 2, "IMAN")
add_patient(queue, 1, "RIHAM")
add_patient(queue, 3, "MOMINA")
show_queue(queue)
print("Treating:", treat_patient(queue))
show_queue(queue)